#!/usr/bin/env python3
"""QA köməkçisi: icra siyahısı, əhatə, göstəricilərin uyğunluğu və faylların real formatı."""
import argparse
import csv
import difflib
import hashlib
import http.client
import io
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ElementTree
import zipfile
from collections import defaultdict
from urllib.parse import quote, urljoin, urlsplit, urlunsplit

LIMITS = {1000, 5000, 10000, 50000, 100000}
CASES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "yoxlama-kataloqu.md")
SAME_TYPE = {("csv", "mətn/csv"), ("txt", "mətn/csv"), ("md", "mətn/csv"), ("jpeg", "jpg"),
             ("doc", "köhnə office"), ("xls", "köhnə office"), ("ppt", "köhnə office")}
LABELS = {"kecdi": "Keçdi", "kecmedi": "Keçmədi", "qismen": "Qismən", "yoxlanmayib": "Yoxlanmayıb", "aid deyil": "Aid deyil"}
STATUSES = ("kecdi", "kecmedi", "qismen", "yoxlanmayib", "aid deyil")
ALIASES = {"pass": "kecdi", "passed": "kecdi", "fail": "kecmedi", "failed": "kecmedi",
           "partial": "qismen", "not tested": "yoxlanmayib", "blocked": "yoxlanmayib", "n/a": "aid deyil"}
FIELDS = ["id", "pr", "icaze", "test", "addim", "gozlenilen", "status", "subut", "problem_id"]


def read_text(path):
    """UTF-8 və ya Excel-in "Unicode mətn" faylı. Başqa kodlaşdırmada ə itdiyi üçün təxmin edilmir."""
    with open(path, "rb") as handle:
        data = handle.read()
    if data.startswith(b"PK"):
        sys.exit(f"Xəta: {path} mətn deyil. Excel faylını 'CSV UTF-8' kimi saxla")
    try:
        return data.decode("utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig")
    except UnicodeDecodeError:
        sys.exit(f"Xəta: {path} UTF-8 deyil. Excel-də 'CSV UTF-8 (Comma delimited)' kimi yenidən saxla")


def read_csv(path):
    text = read_text(path)
    header = text.splitlines()[0] if text.strip() else ""
    return csv.DictReader(io.StringIO(text, newline=""), delimiter=max(",;\t", key=header.count))


def fold(text):
    return text.strip().replace("\u0130", "I").replace("\u0131", "i").upper()


def split_list(text):
    return {part.strip() for part in text.split(",") if part.strip()} if text else set()


def make_checklist(output, modules, priorities, excel):
    with open(CASES, encoding="utf-8") as handle:
        rows = [[cell.strip() for cell in line.strip().strip("|").split("|")]
                for line in handle if line.startswith("| TC-")]
    known = {row[0].split("-")[1] for row in rows}
    names = {fold(name): name for name in known}
    modules = {names.get(fold(name), name) for name in modules}
    priorities = {fold(name) for name in priorities}
    if modules - known:
        sys.exit(f"Xəta: belə modul yoxdur: {', '.join(sorted(modules - known))}. Var: {', '.join(sorted(known))}")
    if priorities - {"P0", "P1", "P2"}:
        sys.exit("Xəta: prioritet P0, P1 və ya P2 olmalıdır")
    if os.path.exists(output):
        sys.exit(f"Xəta: {output} artıq var, nəticələr itməsin deyə üzərinə yazılmır")
    chosen = [row for row in rows if (not modules or row[0].split("-")[1] in modules)
              and (not priorities or row[1] in priorities)]
    with open(output, "w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter=";" if excel else ",")
        writer.writerow(FIELDS)
        for row in chosen:
            access = "baxis" if row[2] == "\U0001f50d" else "icaze lazimdir"
            writer.writerow([row[0], row[1], access, *row[3:6], "", "", ""])
    print(f"{len(chosen)} test case yazıldı: {output}")
    return 0


def read_status(text):
    text = text.strip().lower().replace("\u0307", "").replace("ç", "c").replace("ə", "e").replace("ı", "i")
    return ALIASES.get(text, text)


def write_table(rows, output):
    """Hesabata düşən cədvəl: statuslar oxunaqlı yazılışda."""
    header = "| ID | Priority | Test | Status | Sübut |\n|---|---|---|---|---|\n"
    if os.path.exists(output) and not read_text(output).replace("\r\n", "\n").startswith(header):
        sys.exit(f"Xəta: {output} başqa fayldır, üzərinə yazılmır")
    with open(output, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(header)
        for row in rows:
            status = LABELS.get(read_status(row["status"]), row["status"])
            cells = [row["id"], row["pr"], row.get("test", ""), status, row["subut"]]
            handle.write("| " + " | ".join(re.sub(r"\s*\n\s*", "<br>", cell).replace("|", "\\|") for cell in cells) + " |\n")
    print(f"Hesabat cədvəli yazıldı: {output}")


def check_coverage(path, table):
    reader = read_csv(path)
    missing = {"id", "pr", "status", "subut", "problem_id"} - set(reader.fieldnames or [])
    if missing:
        sys.exit(f"Xəta: sütun çatışmır: {', '.join(sorted(missing))}")
    rows = [{key: (value or "").strip() for key, value in row.items() if key} for row in reader]
    if not rows:
        sys.exit("Xəta: siyahı boşdur")
    totals, problems, risks, missed = defaultdict(lambda: defaultdict(int)), [], [], []
    for row in rows:
        status = read_status(row["status"])
        parts = row["id"].split("-")
        module = parts[1] if len(parts) > 2 else row["id"]
        totals[module]["cemi"] += 1
        if status not in STATUSES:
            problems.append(f"{row['id']}: status " + (f"tanınmır ({row['status']})" if status else "boşdur"))
            continue
        totals[module][status] += 1
        if not row["subut"]:
            problems.append(f"{row['id']}: sübut və ya səbəb yazılmayıb")
        if status == "kecmedi" and not row["problem_id"]:
            problems.append(f"{row['id']}: keçməyib, ID yoxdur (problem: BUG-01, müşahidə: M-01)")
        if status in ("yoxlanmayib", "qismen") and row["pr"] == "P0":
            risks.append(row["id"] + (" (qismən)" if status == "qismen" else ""))
        if status == "yoxlanmayib" and row.get("icaze") == "baxis":
            missed.append(row["id"])
    print(f"{'Modul':<8}{'Cəmi':>6}{'Keçdi':>8}{'Keçmədi':>9}{'Qismən':>8}{'Yoxlanmayıb':>13}{'Aid deyil':>11}")
    for module, count in totals.items():
        print(f"{module:<8}{count['cemi']:>6}{count['kecdi']:>8}{count['kecmedi']:>9}{count['qismen']:>8}"
              f"{count['yoxlanmayib']:>13}{count['aid deyil']:>11}")
    if risks:
        print("\nQalan risk, tam yoxlanmayan P0: " + ", ".join(risks))
    if missed:
        print("\nİcazə tələb etmir, amma yoxlanmayıb (səbəbə yenidən bax): " + ", ".join(missed))
    for problem in problems:
        print("  ! " + problem)
    if table:
        write_table(rows, table)
    return len(problems)


def number(text):
    """1 240 / 1,240 / 1.240 -> 1240; 12,5 / 12.5 / 45% -> 12.5, 45. Dəqiq üç rəqəm minlik sayılır."""
    text = "".join(ch for ch in text if ch not in " \u00a0\u202f'%")
    if re.fullmatch(r"-?\d{1,3}([.,]\d{3})+", text):
        return int(re.sub(r"[.,]", "", text))
    if re.fullmatch(r"-?\d+", text):
        return int(text)
    if re.fullmatch(r"-?\d{1,3}(,\d{3})+\.\d+", text):
        return float(text.replace(",", ""))
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+,\d+", text):
        return float(text.replace(".", "").replace(",", "."))
    return float(text.replace(",", "."))


def check_counts(path, tolerance):
    groups, problems = defaultdict(list), 0
    reader = read_csv(path)
    missing = {"gosterici", "sert", "yer", "deyer"} - set(reader.fieldnames or [])
    if missing:
        sys.exit(f"Xəta: sütun çatışmır: {', '.join(sorted(missing))}")
    for line, row in enumerate(reader, 2):
        try:
            value = number(row["deyer"] or "")
        except ValueError:
            sys.exit(f"Xəta: {line}-ci sətirdə dəyər ədəd deyil: {row['deyer']!r}")
        groups[((row["gosterici"] or "").strip(), (row["sert"] or "").strip())].append(((row["yer"] or "").strip(), value))
    if not groups:
        sys.exit("Xəta: faylda ölçmə yoxdur")
    for (query, period), items in groups.items():
        low, high = min(v for _, v in items), max(v for _, v in items)
        base = max(abs(low), abs(high))
        spread = (high - low) / base * 100 if base else 0
        if len(items) < 2:
            verdict = "MÜQAYİSƏ YOXDUR (bir ölçmə)"
        elif spread > tolerance:
            verdict, problems = f"UYĞUN GƏLMİR, fərq {spread:.1f}%", problems + 1
        else:
            verdict = "UYĞUNDUR" + (f", fərq {spread:.1f}%" if spread else "")
        print(f"\n{query} | {period}: {verdict}")
        for module, value in sorted(items, key=lambda item: -item[1]):
            note = "  <- limit şübhəsi" if value in LIMITS else ""
            if value == 0 and high:
                note = "  <- sıfır, digərlərində data var"
            print(f"  {value:>12}  {module}{note}")
    return problems


def check_sum(path, column, target, tolerance):
    reader, values = read_csv(path), []
    if column not in (reader.fieldnames or []):
        sys.exit(f"Xəta: '{column}' sütunu yoxdur. Var: {', '.join(reader.fieldnames or [])}")
    for line, row in enumerate(reader, 2):
        try:
            values.append(number(row[column] or ""))
        except ValueError:
            sys.exit(f"Xəta: {line}-ci sətirdə dəyər ədəd deyil: {row[column]!r}")
    total = round(sum(values), 6)
    difference = round(total - target, 6)
    good = abs(difference) <= tolerance
    print(f"{len(values)} sətir, cəm {total}, hədəf {target}: " + ("UYĞUNDUR" if good else f"FƏRQ {difference:+}"))
    return 0 if good else 1


def check_junit(paths):
    counts, groups, skipped, mismatched = defaultdict(int), defaultdict(list), [], 0
    for path in paths:
        try:
            root = ElementTree.parse(path).getroot()
        except (OSError, ElementTree.ParseError) as error:
            sys.exit(f"Xəta: {path} oxunmur: {error}")
        cases = list(root.iter("testcase"))
        suites = [root] if root.get("tests") else [item for item in root if item.tag == "testsuite"]
        stated = sum(int(suite.get("tests") or 0) for suite in suites)
        if stated and stated != len(cases):
            print(f"! {os.path.basename(path)}: başlıqda {stated} test yazılıb, faylda {len(cases)} var")
            mismatched += 1
        for case in cases:
            name = ".".join(filter(None, (case.get("classname"), case.get("name"))))
            failure = case.find("failure")
            failure = case.find("error") if failure is None else failure
            if failure is not None:
                counts["fail"] += 1
                lines = (failure.get("message") or failure.text or "").strip().splitlines()
                groups[lines[0][:160] if lines else "mətn yoxdur"].append(name)
            elif case.find("skipped") is not None:
                counts["skip"] += 1
                skipped.append((name, case.find("skipped").get("message") or "səbəb yazılmayıb"))
            else:
                counts["pass"] += 1
    total, executed = sum(counts.values()), counts["pass"] + counts["fail"]
    if not total:
        sys.exit("Xəta: test tapılmadı")
    print(f"Cəmi {total}: keçdi {counts['pass']}, yıxıldı {counts['fail']}, ötürüldü {counts['skip']}")
    print(f"Yıxılma qrupu: {len(groups)} (xəta mətninə görə, bir səbəbdən ola bilər)")
    print(f"Keçmə: icra olunanlardan {counts['pass'] / executed * 100 if executed else 0:.1f}%, "
          f"ümumidən {counts['pass'] / total * 100:.1f}%")
    for message, names in sorted(groups.items(), key=lambda item: -len(item[1])):
        print(f"\n[{len(names)}] {message}\n    " + ", ".join(names))
    if skipped:
        print("\nÖtürülən, yəni yoxlanmayan:")
        for name, reason in skipped:
            print(f"    {name}: {reason}")
    return counts["fail"] + mismatched


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Yönləndirməni izləmir: ünvan görünsün və açar başqa sayta getməsin."""

    def redirect_request(self, *args, **kwargs):
        return None


LEAKS = re.compile(rb"Traceback \(most recent|SQLSTATE\[|Stack trace:|at [\w.$]+\([\w]+\.java:\d+\)|\"trace\":\s*\[")


WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def split_cells(line):
    line = line.strip()
    line = line[1:] if line.startswith("|") else line
    line = line[:-1] if line.endswith("|") and not line.endswith("\\|") else line
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line)]


def read_rows(path):
    """Hesabatdakı cədvəllər, hər sətir (nömrə, xanalar): .docx və ya .md."""
    if path.lower().endswith(".docx"):
        try:
            with zipfile.ZipFile(path) as archive:
                root = ElementTree.fromstring(archive.read("word/document.xml"))
        except (KeyError, zipfile.BadZipFile, ElementTree.ParseError) as error:
            sys.exit(f"Xəta: {path} Word faylı kimi oxunmur: {error}")
        for table in root.iter(WORD + "tbl"):
            yield [(number, ["".join(node.text or "" for node in cell.iter(WORD + "t")).strip()
                             for cell in row.iter(WORD + "tc")]) for number, row in enumerate(table.iter(WORD + "tr"), 1)]
        return
    table, fenced = [], False
    for number, line in enumerate(read_text(path).splitlines() + [""], 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if line.lstrip().startswith("|") and not fenced:
            cells = split_cells(line)
            if not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                table.append((number, cells))
        elif table:
            yield table
            table = []


VAGUE = re.compile(
    r"^(hər şey |hamısı )?(düzgün|normal|yaxşı|problemsiz|lazımi kimi|gözlənildiyi kimi)( şəkildə)?"
    r"( işləyir| işləməlidir| görünür| açılır| olur)?$|^(işləyir|işləməlidir|ok|uğurludur|problem yoxdur|xəta yoxdur)$"
    r"|^(it )?(works|should work|works (correctly|fine|as expected)|as expected|looks (good|right|fine)|no (errors?|issues?))$",
    re.IGNORECASE)
OPEN_ENDED = re.compile(r"\bvə s\.|\betc\.|\bvə sair", re.IGNORECASE)


def check_cases(path):
    """Test case cədvəllərinin keyfiyyəti: gözlənilən nəticə, boş xana, təkrar ID."""
    problems, seen, total = [], {}, 0
    for table in read_rows(path):
        header = [cell.lower() for cell in table[0][1]]
        result = next((i for i, cell in enumerate(header) if cell.startswith(("gözlənilən", "expected"))), None)
        steps = next((i for i, cell in enumerate(header) if cell.startswith(("addım", "step"))), None)
        if "id" not in header or result is None:
            continue
        for number, cells in table[1:]:
            if len(cells) <= max(result, steps or 0, header.index("id")):
                problems.append(f"{number}: xana çatışmır")
                continue
            total += 1
            name, expected = cells[header.index("id")], cells[result].rstrip(".")
            if name in seen:
                problems.append(f"{number}: {name} təkrardır, ilk dəfə {seen[name]}-ci sətirdə")
            seen.setdefault(name, number)
            if not expected:
                problems.append(f"{number}: {name} gözlənilən nəticə boşdur")
            elif VAGUE.match(expected):
                problems.append(f"{number}: {name} gözlənilən nəticə yoxlanıla bilmir: '{expected}'")
            if steps is not None and not cells[steps]:
                problems.append(f"{number}: {name} addım boşdur")
            if any(OPEN_ENDED.search(cell) for cell in cells):
                problems.append(f"{number}: {name} açıq siyahı ('və s.'), konkret yaz")
    if not total:
        sys.exit("Xəta: 'ID' və 'Gözlənilən nəticə' sütunlu cədvəl tapılmadı")
    print(f"{total} test case oxundu")
    for problem in problems:
        print("  ! sətir " + problem)
    return len(problems)


def read_problems(path):
    found = {}
    for table in read_rows(path):
        header = [cell.lower() for cell in table[0][1]] if table else []
        if "id" not in header or "problem" not in header:
            continue
        place = next((i for i, cell in enumerate(header) if cell in ("yer", "modul", "place", "where")), None)
        for _, row in table[1:]:
            if len(row) == len(header) and row[header.index("id")]:
                text = row[header.index("problem")]
                found.setdefault(row[header.index("id")], (text, row[place] if place is not None else ""))
    if not found:
        sys.exit(f"Xəta: {path} faylında 'ID' və 'Problem' sütunlu cədvəl yoxdur")
    return found


def similarity(first, second):
    def words(item):
        return {word[:5] for word in re.findall(r"\w{3,}", " ".join(item).lower())}
    left, right = words(first), words(second)
    shared = len(left & right) / min(len(left), len(right)) if left and right else 0
    return max(shared, difflib.SequenceMatcher(None, first[0].lower(), second[0].lower()).ratio())


def expand(text, prefix):
    """"T-01, 03, T-05 – T-07" -> T-01, T-03, T-05, T-06, T-07."""
    found = []
    for first, last in re.findall(r"(?:%s-)?(\d+)(?:\s*(?:\.\.|–|—|-)\s*(?:%s-)?(\d+))?" % (prefix, prefix), text):
        width, start, end = len(first), int(first), int(last or first)
        if start <= end <= start + 200:
            found += [f"{prefix}-{number:0{width}d}" for number in range(start, end + 1)]
    return found


def make_matrix(path, requirements):
    """Test case cədvəlindən əhatə matrisi, saylar və cavab gözləyən bəndlər (Markdown)."""
    cover, waiting, priorities, total = defaultdict(list), defaultdict(list), defaultdict(int), 0
    prefix = re.match(r"\s*([^\W\d]+)-", requirements)
    prefix = prefix[1] if prefix else "T"
    for table in read_rows(path):
        header = [cell.lower() for cell in table[0][1]]
        result = next((i for i, cell in enumerate(header) if cell.startswith(("gözlənilən", "expected"))), None)
        source = next((i for i, cell in enumerate(header) if cell.startswith(("tələb", "maddə", "requirement"))), None)
        rank = next((i for i, cell in enumerate(header) if cell.startswith(("priority", "pr.", "prioritet"))), None)
        if "id" not in header or result is None or source is None:
            continue
        for _, cells in table[1:]:
            if len(cells) < len(header):
                continue
            total += 1
            name = cells[header.index("id")]
            if rank is not None:
                priorities[cells[rank] or "yazılmayıb"] += 1
            for item in dict.fromkeys(expand(cells[source], prefix) if re.search(prefix + r"-\d", cells[source]) else []):
                cover[item].append(name)
            for question in dict.fromkeys(re.findall(r"\bS-\d+", cells[result])):
                waiting[question].append(name)
    if not total:
        sys.exit("Xəta: 'ID', 'Tələb' və 'Gözlənilən nəticə' sütunlu cədvəl tapılmadı")
    wanted = list(dict.fromkeys(expand(requirements, prefix))) if requirements else sorted(cover)
    missing = [item for item in wanted if item not in cover]
    print("| Tələb | Test case |\n|---|---|")
    for item in wanted + sorted(set(cover) - set(wanted)):
        print(f"| {item} | {', '.join(cover[item]) if item in cover else 'Əhatə olunmayıb: <səbəb>'} |")
    if waiting:
        print("\n| Sual | Cavab gözləyən test case |\n|---|---|")
        for question in sorted(waiting):
            print(f"| {question} | {', '.join(waiting[question])} |")
    blocked = {name for names in waiting.values() for name in names}
    print(f"\nTest case: {total}" + "".join(f", {name}: {priorities[name]}" for name in sorted(priorities)) + f". Cavab gözləyən: {len(blocked)}.")
    return len(missing)


def check_history(old_path, new_path):
    old, new, problems = read_problems(old_path), read_problems(new_path), 0
    pairs = sorted(((similarity(a, b), i, j) for i, a in old.items() for j, b in new.items()), reverse=True)
    matched, used = {}, set()
    for score, i, j in pairs:
        if score >= 0.5 and i not in matched and j not in used:
            matched[i] = (j, score)
            used.add(j)
    print(f"Əvvəl {len(old)} problem, indi {len(new)}. Uyğunluq mətnə görə təxminidir, özün təsdiqlə.")
    for name, (text, _) in old.items():
        if name not in matched:
            problems += 1
            print(f"  ! {name} üçün uyğun problem tapılmadı (buraxılıb və ya başqa cür yazılıb), statusunu yaz: {text}")
        elif matched[name][0] != name:
            problems += 1
            print(f"  ! {name} -> {matched[name][0]}, nömrə dəyişib ({matched[name][1] * 100:.0f}%): {text}")
        else:
            print(f"    {name} saxlanıb")
    fresh = [name for name in new if name not in used]
    if fresh:
        print("  Yeni: " + ", ".join(fresh))
    return problems


def ascii_url(url):
    """ə, ş, ı olan ünvanı brauzer kimi kodlaşdırır, hazır %C9%99 yazılışına toxunmur."""
    parts = urlsplit(url)
    host = parts.hostname or ""
    if not host or parts.username:
        raise ValueError("ünvan düzgün deyil")
    if not host.isascii():
        host = host.encode("idna").decode("ascii")
    if ":" in host:
        host = f"[{host}]"
    if parts.port:
        host += f":{parts.port}"
    safe = "%/:=&?~+!$,;'@()*[]"
    return urlunsplit((parts.scheme, host, quote(parts.path or "/", safe=safe), quote(parts.query, safe=safe), ""))


def fetch(opener, url, headers):
    """(kod, ünvan, yönləndirmə ünvanı, cavab). Kod: ədəd, "domen yoxdur", "cavab yoxdur" və ya "bağlantı kəsildi"."""
    try:
        with opener.open(urllib.request.Request(url, headers=headers), timeout=15) as reply:
            return str(reply.status), "", reply.read(200000)
    except urllib.error.HTTPError as error:
        location = error.headers.get("Location") or ""
        try:
            location = location.encode("latin-1").decode("utf-8")
        except UnicodeError:
            pass
        try:
            body = error.read(200000)
        except (OSError, http.client.HTTPException):
            body = b""
        return str(error.code), location, body
    except (OSError, http.client.HTTPException) as error:
        reason = getattr(error, "reason", error)
        if isinstance(reason, socket.gaierror):
            return "domen yoxdur", "", b""
        if isinstance(reason, (TimeoutError, ConnectionResetError, ConnectionAbortedError, http.client.HTTPException)):
            return "bağlantı kəsildi", "", b""
        return f"cavab yoxdur ({reason})", "", b""


def check_links(path, token_env, pause):
    token = os.environ.get(token_env) if token_env else None
    if token_env and not token:
        sys.exit(f"Xəta: {token_env} mühit dəyişəni boşdur")
    opener, targets = urllib.request.build_opener(NoRedirect), []
    for line in read_text(path).splitlines():
        parts = line.split()
        if not parts or parts[0].startswith("#"):
            continue
        if not parts[0].startswith(("http://", "https://")):
            sys.exit(f"Xəta: ünvan http(s) ilə başlamalıdır: {parts[0]}")
        if len(parts) > 1 and not re.fullmatch(r"\d{3}(\|\d{3})*", parts[1]):
            sys.exit(f"Xəta: '{parts[1]}' kod deyil. Ünvandakı boşluğu %20 yaz: {parts[0]}")
        targets.append((parts[0], parts[1] if len(parts) > 1 else ""))
    if not targets:
        sys.exit("Xəta: faylda ünvan yoxdur")
    if token and len({urlsplit(url).netloc for url, _ in targets}) > 1:
        sys.exit("Xəta: açarla yalnız bir saytın ünvanlarını yoxla")
    counts = defaultdict(int)
    for index, (url, expected) in enumerate(targets):
        if index:
            time.sleep(pause)
        started, note, hops = time.time(), "", []
        headers = {"User-Agent": "Mozilla/5.0 (compatible; link-check)", "Accept": "*/*"}
        if token:
            headers["Authorization"] = "Bearer " + token
        try:
            current = ascii_url(url)
            status, location, body = fetch(opener, current, headers)
            # Kod yazılıbsa, cavab olduğu kimi yoxlanır. Yazılmayıbsa, brauzer kimi sona qədər gedilir.
            while not expected and location and status.startswith("3") and len(hops) < 10:
                following = ascii_url(urljoin(current, location))
                if urlsplit(following)[:2] != urlsplit(current)[:2]:
                    headers.pop("Authorization", None)  # açar başqa sayta getməsin
                current = following
                hops.append(current)
                status, location, body = fetch(opener, current, headers)
        except (ValueError, UnicodeError) as error:
            status, location, body = f"ünvan düzgün deyil ({error})", "", b""
        if LEAKS.search(body):
            verdict, note = "FƏRQ", "  <- daxili xəta mətni görünür"
        elif expected:
            verdict = "OK" if status in expected.split("|") else "FƏRQ"
        elif status == "200":
            verdict = "YÖNLƏNİR" if hops else "OK"
        elif status in ("401", "403", "429", "999", "bağlantı kəsildi"):
            verdict = "ƏL İLƏ YOXLA"
        else:
            verdict = "FƏRQ"
        if hops:
            note = f" -> {hops[-1]}" + note
        elif location:
            note = f" -> {location}" + note
        counts[verdict] += 1
        wanted = f" (gözlənilən {expected})" if expected else ""
        print(f"{verdict:<12} {status}{wanted} {time.time() - started:.2f}s {url}{note}")
    print(f"\nOK {counts['OK']}, yönlənir {counts['YÖNLƏNİR']}, əl ilə yoxla {counts['ƏL İLƏ YOXLA']}, fərq {counts['FƏRQ']}")
    if counts["YÖNLƏNİR"]:
        print("Yönlənən linkin düzgün səhifəyə, yoxsa giriş və ya ana səhifəyə apardığına bax.")
    if counts["ƏL İLƏ YOXLA"]:
        print("Əl ilə yoxlanan linki brauzerdə aç: sayt skripti bloklaya bilər, bu hələ problem deyil.")
    return counts["FƏRQ"]


def real_type(path):
    with open(path, "rb") as handle:
        head = handle.read(512)
    if not head:
        return "boş fayl"
    if head.startswith(b"%PDF"):
        return "pdf"
    for start, kind in ((b"\xff\xd8\xff", "jpg"), (b"\x89PNG\r\n", "png"), (b"GIF8", "gif"), (b"\xd0\xcf\x11\xe0", "köhnə office")):
        if head.startswith(start):
            return kind
    if head.startswith(b"PK"):
        try:
            with zipfile.ZipFile(path) as archive:
                names = archive.namelist()
        except zipfile.BadZipFile:
            return "zədəli zip"
        for prefix, kind in (("word/", "docx"), ("xl/", "xlsx"), ("ppt/", "pptx")):
            if any(name.startswith(prefix) for name in names):
                return kind
        return "zip"
    if head.lstrip().lower().startswith((b"<!doctype", b"<html")):
        return "html (çox güman xəta səhifəsi)"
    if head.lstrip().startswith((b"{", b"[")):
        return "json (çox güman xəta cavabı)"
    return "mətn/csv" if b"\0" not in head else "naməlum"


def check_letters(path):
    """CSV-də itmiş hərflər: ə yerinə ? və Excel-in tanımadığı kodlaşdırma."""
    with open(path, "rb") as handle:
        data = handle.read()
    notes = []
    try:
        text = data.decode("utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8")
        if not data.isascii() and not data.startswith((b"\xef\xbb\xbf", b"\xff\xfe", b"\xfe\xff")):
            print("            qeyd: UTF-8-dir, amma BOM yoxdur, Excel hərfləri səhv göstərə bilər")
    except UnicodeDecodeError:
        text = data.decode("cp1254", "replace")
        notes.append("UTF-8 deyil, bu kodlaşdırmada ə hərfi yoxdur")
    lost = re.findall(r"[^\W\d_]+\?[^\W\d_]+", re.sub(r"https?://\S+", "", text))
    if lost:
        notes.append(f"söz içində ? var, hərf itib: {', '.join(list(dict.fromkeys(lost))[:3])}")
    for note in notes:
        print("            ! " + note)
    return 1 if notes else 0


def check_files(paths):
    problems, seen = 0, {}
    for path in paths:
        if not os.path.isfile(path):
            print(f"TAPILMADI  {path}")
            problems += 1
            continue
        wanted, actual = os.path.splitext(path)[1].lstrip(".").lower(), real_type(path)
        good = actual == wanted or (wanted, actual) in SAME_TYPE
        problems += not good
        print(f"{'OK        ' if good else 'UYĞUN DEYİL'} {os.path.basename(path)}: "
              f"uzantı {wanted or '-'}, real {actual}, {os.path.getsize(path)} bayt")
        if actual == "mətn/csv" and wanted in ("csv", "txt"):
            problems += check_letters(path)
        with open(path, "rb") as handle:
            digest = hashlib.sha256(handle.read()).hexdigest()
        if digest in seen and os.path.splitext(seen[digest])[1].lower() != os.path.splitext(path)[1].lower():
            print(f"            məzmunu {os.path.basename(seen[digest])} ilə tam eynidir")
        seen.setdefault(digest, path)
    return problems


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    counts = commands.add_parser("say", help="CSV: gosterici,sert,yer,deyer")
    counts.add_argument("csv")
    counts.add_argument("--tolerans", type=float, default=0.0, help="icazəli fərq, faizlə")
    files = commands.add_parser("fayl", help="ixrac fayllarının real formatı")
    files.add_argument("paths", nargs="+")
    plan = commands.add_parser("siyahi", help="kataloqdan icra siyahısı (CSV)")
    plan.add_argument("--modul", default="", help="məsələn GIR,FRM; boş = hamısı")
    plan.add_argument("--pr", default="", help="məsələn P0,P1")
    plan.add_argument("-o", "--output", default="icra.csv")
    plan.add_argument("--excel", action="store_true", help="sütunları ; ilə ayır (Azərbaycan və rus dilli Excel)")
    coverage = commands.add_parser("ehate", help="doldurulmuş icra siyahısını yoxla")
    coverage.add_argument("csv")
    coverage.add_argument("--cedvel", default="", help="hesabat üçün Markdown cədvəli yaz")
    total = commands.add_parser("cem", help="CSV sütununun cəmini hədəflə tutuşdur")
    total.add_argument("csv")
    total.add_argument("--sutun", required=True)
    total.add_argument("--hedef", type=float, default=100.0)
    total.add_argument("--tolerans", type=float, default=0.2)
    junit = commands.add_parser("junit", help="JUnit XML nəticələrini say və qruplaşdır")
    junit.add_argument("paths", nargs="+")
    links = commands.add_parser("link", help="ünvanları yalnız oxumaqla (GET) yoxla: hər sətirdə URL, API üçün yanında gözlənilən kod")
    links.add_argument("file")
    links.add_argument("--token-env", default="", help="API açarının olduğu mühit dəyişəninin adı")
    links.add_argument("--fasile", type=float, default=0.3, help="sorğular arasında saniyə")
    lint = commands.add_parser("lint", help="Markdown test case cədvəlinin keyfiyyəti")
    lint.add_argument("file")
    history = commands.add_parser("davam", help="iki hesabatı müqayisə et: itən və nömrəsi dəyişən problemlər")
    history.add_argument("evvelki")
    history.add_argument("yeni")
    matrix = commands.add_parser("matris", help="test case cədvəlindən əhatə matrisi və saylar")
    matrix.add_argument("file")
    matrix.add_argument("--telebler", default="", help="məsələn T-01..T-07, əhatə olunmayanı göstərmək üçün")
    args = parser.parse_args()
    if args.command == "siyahi":
        sys.exit(make_checklist(args.output, split_list(args.modul), split_list(args.pr), args.excel))
    if args.command == "say":
        problems = check_counts(args.csv, args.tolerans)
    elif args.command == "cem":
        problems = check_sum(args.csv, args.sutun, args.hedef, args.tolerans)
    elif args.command == "matris":
        problems = make_matrix(args.file, args.telebler)
        print(f"Əhatə olunmayan tələb: {problems}")
        sys.exit(1 if problems else 0)
    elif args.command == "davam":
        problems = check_history(args.evvelki, args.yeni)
    elif args.command == "lint":
        problems = check_cases(args.file)
    elif args.command == "link":
        problems = check_links(args.file, args.token_env, max(args.fasile, 0.1))
    elif args.command == "junit":
        problems = check_junit(args.paths)
        sys.exit(1 if problems else 0)
    elif args.command == "ehate":
        problems = check_coverage(args.csv, args.cedvel)
        print(f"\nSiyahıda doldurulmamış və ya natamam bənd: {problems}")
        sys.exit(1 if problems else 0)
    else:
        problems = check_files(args.paths)
    print(f"\nProblem sayı: {problems}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        sys.exit(f"Xəta: {error.filename or 'fayl'} açılmır: {error.strerror or error}")
