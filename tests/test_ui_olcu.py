"""ui_olcu.js sınağı: səhvli və düzgün səhifə. Playwright və brauzer yoxdursa, ötürülür."""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = (ROOT / "qa-analiz" / "scripts" / "ui_olcu.js").read_text(encoding="utf-8")
BAD = ROOT / "qa-analiz" / "evals" / "ui-ux-qeydiyyat" / "files" / "qeydiyyat.html"
GOOD = ROOT / "tests" / "ui" / "duzgun.html"
FACTS = {"ekran", "element", "duyme", "sahe", "duyme_uslubu", "siyahi", "parol_gozu_var_basib_yoxla"}

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


@unittest.skipUnless(sync_playwright, "playwright yoxdur")
class UiOlcu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = sync_playwright().start()
        cls.addClassCleanup(cls.engine.stop)
        for channel in (None, "chrome", "msedge"):
            try:
                cls.browser = cls.engine.chromium.launch(channel=channel)
                break
            except Exception:
                continue
        else:
            raise unittest.SkipTest("brauzer tapılmadı")
        cls.addClassCleanup(cls.browser.close)

    def measure(self, path, width, height=768):
        page = self.browser.new_page(viewport={"width": width, "height": height})
        self.addCleanup(page.close)
        page.goto(path.as_uri())
        before = page.evaluate("document.body.outerHTML + scrollY")
        result = json.loads(page.evaluate(SCRIPT))
        self.assertEqual(before, page.evaluate("document.body.outerHTML + scrollY"), "skript səhifəni dəyişib")
        return page, result

    def has(self, result, key, text):
        self.assertIn(key, result)
        self.assertTrue(any(text in line for line in result[key]["siyahi"]), f"{key}: {result[key]}")

    def test_sehvli_sehife(self):
        _, r = self.measure(BAD, 1366)
        self.has(r, "parol_gozu_yoxdur", "#parol2")
        self.has(r, "parol_gozu_var_basib_yoxla", "#parol ")
        self.assertEqual(r["parol_gozu_yoxdur"]["say"], 1)
        self.has(r, "goz_formani_gondere_biler", "#goz2")
        self.has(r, "adsiz", "#kukiBagla")
        self.assertEqual(r["eyni_ad_ferqli_uslub"]["say"], 1)
        self.has(r, "kicik_24px", "#kukiBagla")
        self.has(r, "kesilen_metn", "#sertler")
        self.has(r, "zeif_kontrast", ".izah")
        self.has(r, "klaviatura_ile_catilmir", "#komek")
        self.has(r, "tehlukeli_duyme_yaxin", "#sil")
        self.has(r, "sahe_xetti_pozulub", "#telefon")
        self.has(r, "eyni_ad_ferqli_uslub", "yadda saxla")

    def test_mobil_ortulme(self):
        _, r = self.measure(BAD, 360, 640)
        self.has(r, "ustu_ortulu", "Yadda saxla")

    def test_duzgun_sehife_temizdir(self):
        for width in (1366, 360):
            _, r = self.measure(GOOD, width)
            self.assertEqual(set(r) - FACTS, set(), {k: r[k] for k in set(r) - FACTS})


if __name__ == "__main__":
    unittest.main()
