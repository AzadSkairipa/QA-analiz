"""yoxla.py testləri: python -m unittest discover tests"""
import contextlib
import importlib.util
import io
import os
import re
import subprocess
import sys
import tempfile
import threading
import unittest
import zipfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = importlib.util.spec_from_file_location("yoxla", os.path.join(ROOT, "qa-analiz", "scripts", "yoxla.py"))
yoxla = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(yoxla)
SEEN = []


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        SEEN.append((self.server.server_port, self.path, self.headers.get("Authorization")))
        path, status, headers, body = self.path, 404, {}, b"yox"
        if path in ("/t%C9%99lim.pdf", "/?q=%C9%99", "/ok", "/"):
            status, body = 200, b"ok"
        elif path == "/yonlen":
            status, headers = 302, {"Location": "/təlim.pdf".encode().decode("latin-1")}
        elif path == "/kenar":
            status, headers = 302, {"Location": f"http://127.0.0.1:{OTHER.server_port}/ok"}
        elif path == "/dovr":
            status, headers = 302, {"Location": "/dovr"}
        elif path == "/olu":
            status, headers = 301, {"Location": "/yoxdur"}
        elif path == "/sizma":
            status, body = 200, b"Traceback (most recent call last):"
        elif path.startswith("/kod/"):
            status = int(path[5:])
        elif path == "/kes":
            self.connection.close()
            return
        self.send_response(status)
        for name, value in headers.items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def serve():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


MAIN, OTHER = serve(), serve()
BASE = f"http://127.0.0.1:{MAIN.server_port}"


def tearDownModule():
    for server in (MAIN, OTHER):
        server.shutdown()
        server.server_close()


def run(function, *args):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        result = function(*args)
    return result, output.getvalue()


class Files(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = folder.name

    def write(self, name, text):
        path = os.path.join(self.folder, name)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path

    def links(self, *lines, token=""):
        SEEN.clear()
        return run(yoxla.check_links, self.write("u.txt", "\n".join(lines)), token, 0)


class Links(Files):
    def test_azerbaijani_letters(self):
        for url in ("/təlim.pdf", "/t%C9%99lim.pdf", "/?q=ə"):
            problems, text = self.links(BASE + url)
            self.assertEqual(problems, 0, text)
            self.assertTrue(text.startswith("OK "), text)

    def test_idna_host(self):
        self.assertEqual(yoxla.ascii_url("https://şəhər.az/ə"), "https://" + "şəhər.az".encode("idna").decode() + "/%C9%99")

    def test_redirect_is_not_a_problem(self):
        problems, text = self.links(BASE + "/yonlen")
        self.assertEqual(problems, 0, text)
        self.assertIn("YÖNLƏNİR", text)

    def test_redirect_to_dead_page_and_loop(self):
        self.assertEqual(self.links(BASE + "/olu")[0], 1)
        self.assertEqual(self.links(BASE + "/dovr")[0], 1)

    def test_blocked_is_manual(self):
        for path in ("/kod/999", "/kod/403", "/kod/429", "/kes"):
            problems, text = self.links(BASE + path)
            self.assertEqual(problems, 0, text)
            self.assertIn("ƏL İLƏ YOXLA", text)

    def test_real_problems(self):
        for url in (BASE + "/yoxdur", BASE + "/kod/500", BASE + "/sizma", "http://qa-yoxdur.invalid/"):
            self.assertEqual(self.links(url)[0], 1, url)

    def test_expected_code_is_strict(self):
        self.assertEqual(self.links(BASE + "/yonlen 200")[0], 1)
        self.assertEqual(self.links(BASE + "/yonlen 200|302")[0], 0)
        self.assertEqual(self.links(BASE + "/kod/403 200")[0], 1)
        self.assertEqual(self.links(BASE + "/kod/401 401")[0], 0)

    def test_token_stays_on_its_site(self):
        with mock.patch.dict(os.environ, {"QA_TEST_TOKEN": "gizli"}):
            _, text = self.links(BASE + "/kenar", token="QA_TEST_TOKEN")
        self.assertEqual([seen[2] for seen in SEEN], ["Bearer gizli", None])
        self.assertNotIn("gizli", text)

    def test_space_in_url_is_reported(self):
        with self.assertRaises(SystemExit):
            self.links(BASE + "/a b.pdf")


class Reports(Files):
    def test_statuses_are_readable_in_report(self):
        header = "id,pr,icaze,test,addim,gozlenilen,status,subut,problem_id\n"
        rows = "".join(f"TC-GIR-0{i},P1,baxis,T,A,G,{status},s|b,BUG-01\n" for i, status in enumerate(
            ("kecdi", "Keçmədi", "QİSMƏN", "yoxlanmayib", "n/a"), 1))
        output = os.path.join(self.folder, "c.md")
        problems, text = run(yoxla.check_coverage, self.write("i.csv", header + rows), output)
        self.assertEqual(problems, 0, text)
        with open(output, encoding="utf-8") as handle:
            table = handle.read()
        for label in ("Keçdi", "Keçmədi", "Qismən", "Yoxlanmayıb", "Aid deyil", "s\\|b"):
            self.assertIn(label, table)
        self.assertNotIn("kecmedi", table)

    def test_history(self):
        head = "| ID | Yer | Problem |\n|---|---|---|\n"
        old = self.write("o.md", head + "| BUG-01 | /a | Qeydiyyat linki ünvanı itirir |\n| BUG-02 | /b | Şəkil sınıqdır |\n")
        new = self.write("y.md", head + "| BUG-01 | /c | Cəm səhv hesablanır |\n| BUG-02 | /a | Qeydiyyat linki qayıdış ünvanını itirir |\n")
        problems, text = run(yoxla.check_history, old, new)
        self.assertEqual(problems, 2, text)
        self.assertIn("BUG-01 -> BUG-02", text)

    def test_numbers(self):
        for text, value in {"1 240": 1240, "1.240": 1240, "12,5": 12.5, "45%": 45, "1,234.56": 1234.56}.items():
            self.assertEqual(yoxla.number(text), value)

    def test_catalogue_is_clean(self):
        self.assertEqual(run(yoxla.check_cases, yoxla.CASES)[0], 0)


class CommandLine(Files):
    """Skriptlər adi Windows konsolunda, UTF-8 rejimi olmadan."""

    def call(self, script, *args):
        env = {key: value for key, value in os.environ.items() if key not in ("PYTHONUTF8", "PYTHONIOENCODING")}
        env["PYTHONIOENCODING"] = "cp1252"
        done = subprocess.run([sys.executable, os.path.join(ROOT, "qa-analiz", "scripts", script), *args],
                              capture_output=True, env=env, timeout=30)
        text = (done.stdout + done.stderr).decode("utf-8")
        self.assertNotIn("Traceback", text)
        return done.returncode, text

    def document(self, text):
        output = os.path.join(self.folder, "hesabatı-ə.docx")
        code, message = self.call("md_to_docx.py", self.write("h.md", text), output)
        self.assertEqual(code, 0, message)
        with zipfile.ZipFile(output) as archive:
            return archive.read("word/document.xml").decode(), archive.read("word/_rels/document.xml.rels").decode()

    def test_markdown_marks_do_not_leak(self):
        body, links = self.document("> Sitat *vacib*\n\n[Sayt](https://example.com/a_(b)?x=1&y=2) və **[qalın](https://example.com)** "
                                    "2*3*4 ~~köhnə~~ \\*ulduz\\* `a*b*c`\n\n##### Beş\n- [ ] iş\n- [x] hazır\n")
        for mark in ("&gt; ", "](", "~~", "#####", "[ ]", "[x]", "*vacib*", "\\*"):
            self.assertNotIn(mark, body)
        for text in ("2*3*4", "*ulduz*", "a*b*c", "\u2610 iş", "\u2611 hazır", 'w:val="Quote"', "<w:i/>", "<w:strike/>"):
            self.assertIn(text, body)
        self.assertIn('Target="https://example.com/a_(b)?x=1&amp;y=2"', links)
        self.assertEqual(body.count("<w:hyperlink"), links.count("/hyperlink"))

    def test_tables_stay_together(self):
        body, _ = self.document("Giriş cümləsi:\n\n| ID | Say |\n|---|---|\n| BUG-01 | 12 480 |\n\n- bənd\n\n| a | b |\n|---|---|\n| 1 | 2 |\n")
        self.assertEqual(body.count("<w:keepNext/>"), 2 + 4)  # iki giriş sətri, dörd başlıq xanası
        self.assertIn('<w:pStyle w:val="ListParagraph"/><w:keepNext/><w:numPr>', body)
        self.assertIn("12\u00a0480", body)

    def test_images(self):
        png = (b"\x89PNG\r\n\x1a\n" + b"\0\0\0\rIHDR" + (3000).to_bytes(4, "big") + (1500).to_bytes(4, "big") + b"\x08\x02\0\0\0" + b"\0" * 20)
        with open(os.path.join(self.folder, "ekran 1.png"), "wb") as handle:
            handle.write(png)
        body, links = self.document("# A\n\n![Səhv *mesaj*](ekran 1.png)\n\nMətn\n")
        self.assertIn('Target="media/image1.png"', links)
        width, height = map(int, re.search(r'<wp:extent cx="(\d+)" cy="(\d+)"', body).groups())
        self.assertLessEqual(width, (11906 - 2160) * 635)
        self.assertAlmostEqual(width / height, 2, places=2)
        self.assertNotIn("![", body)
        code, text = self.call("md_to_docx.py", self.write("x.md", "![a](yoxdur.png)"), os.path.join(self.folder, "x.docx"))
        self.assertEqual(code, 1)
        self.assertIn("şəkil tapılmadı", text)

    def test_csv_with_lost_letters(self):
        for data, expected in (("ad\nAytən\n".encode("utf-8-sig"), 0), ("ad\nAytən\n".encode("cp1254", "replace"), 1), ("ad\nAyt?n\n".encode(), 1),
                               (b"url\nhttps://a.az/b?c=d\n", 0)):
            path = os.path.join(self.folder, "c.csv")
            with open(path, "wb") as handle:
                handle.write(data)
            code, text = self.call("yoxla.py", "fayl", path)
            self.assertEqual(code, expected, text)

    def test_table_can_be_written_again(self):
        plan, table = self.write("i.csv", "id,pr,status,subut,problem_id\nTC-A-01,P0,kecmedi,s,M-01\n"), os.path.join(self.folder, "t.md")
        for _ in range(2):
            code, text = self.call("yoxla.py", "ehate", plan, "--cedvel", table)
            self.assertEqual(code, 0, text)
            self.assertNotIn("Problem sayı", text)
        self.assertEqual(self.call("yoxla.py", "ehate", plan, "--cedvel", self.write("basqa.md", "# Başqa"))[0], 1)

    def test_matrix(self):
        path = self.write("m.md", "| ID | Tələb | Addım | Gözlənilən nəticə | Priority |\n|---|---|---|---|---|\n"
                                  "| TC-01 | T-01, 03 | a | b | P0 |\n| TC-02 | T-03 – T-04 | a | Dəqiqləşdirilməlidir (S-02) | P1 |\n")
        code, text = self.call("yoxla.py", "matris", path, "--telebler", "T-01..T-05")
        self.assertEqual(code, 1)
        for line in ("| T-01 | TC-01 |", "| T-03 | TC-01, TC-02 |", "| T-04 | TC-02 |", "| T-02 | Əhatə olunmayıb", "| T-05 | Əhatə olunmayıb",
                     "| S-02 | TC-02 |", "Test case: 2, P0: 1, P1: 1. Cavab gözləyən: 1."):
            self.assertIn(line, text)
        self.assertEqual(self.call("yoxla.py", "matris", path, "--telebler", "T-01, T-03")[0], 0)

    def test_junit_counts_groups(self):
        path = os.path.join(ROOT, "qa-analiz", "evals", "ci-release-qerari", "files", "junit.xml")
        code, text = self.call("yoxla.py", "junit", path)
        self.assertEqual(code, 1)
        self.assertIn("yıxıldı 5", text)
        self.assertIn("Yıxılma qrupu: 3", text)
        self.assertNotIn("Problem sayı", text)

    def test_missing_files_give_a_message(self):
        missing = os.path.join(self.folder, "yox", "ə.csv")
        for args in (["ehate", missing], ["say", missing], ["link", missing], ["lint", missing], ["junit", missing],
                     ["cem", missing, "--sutun", "a"], ["davam", missing, missing], ["siyahi", "-o", missing]):
            code, text = self.call("yoxla.py", *args)
            self.assertEqual(code, 1, args)
            self.assertIn("Xəta", text)
        self.assertEqual(self.call("md_to_docx.py", missing, missing + ".docx")[0], 1)

    def test_module_names_are_forgiving(self):
        for number, name in enumerate(("gir", "GİR", " Gir ")):
            code, text = self.call("yoxla.py", "siyahi", "--modul", name, "--pr", "p0", "-o", os.path.join(self.folder, f"{number}.csv"))
            self.assertEqual(code, 0, text)

    def test_excel_files(self):
        plan = os.path.join(self.folder, "e.csv")
        self.assertEqual(self.call("yoxla.py", "siyahi", "--modul", "GIR", "--excel", "-o", plan)[0], 0)
        self.assertIn("status boşdur", self.call("yoxla.py", "ehate", plan)[1])
        row = "id\tpr\tstatus\tsubut\tproblem_id\nTC-GIR-01\tP0\tKeçdi\tşəkil\t\n"
        for name, encoding, expected in (("u.csv", "utf-16", 0), ("a.csv", "cp1254", 1)):
            path = os.path.join(self.folder, name)
            with open(path, "w", encoding=encoding) as handle:
                handle.write(row if encoding == "utf-16" else row.replace("ə", "e"))
            code, text = self.call("yoxla.py", "ehate", path)
            self.assertEqual(code, expected, text)

    def test_lint_reads_word(self):
        self.document("| ID | Addım | Gözlənilən nəticə |\n|---|---|---|\n| TC-1 | a | Düzgün işləyir |\n")
        code, text = self.call("yoxla.py", "lint", os.path.join(self.folder, "hesabatı-ə.docx"))
        self.assertEqual(code, 1)
        self.assertIn("yoxlanıla bilmir", text)


if __name__ == "__main__":
    unittest.main()
