import json, os, sys, threading, unittest, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from food_glossary.core import plan, DEMO, TERMS
from food_glossary.grafico import grafico_svg
from food_glossary.web import PAGE
from food_glossary.server import make_server


class CoreTest(unittest.TestCase):
    def test_demo_techniques(self):
        r = plan(DEMO)
        self.assertEqual(r["count"], 8)
        self.assertEqual(r["total_terms"], 25)
        self.assertEqual(r["first_en"], "simmer")
        self.assertEqual(r["first_pt"], "cozinhar em fogo baixo")
        self.assertEqual(r["first_es"], "cocer a fuego lento")
        self.assertIn("blanch = branquear = blanquear", r["matches"])
        self.assertEqual(r["warnings"], [])

    def test_search_across_languages(self):
        self.assertEqual(plan({"category": "all", "query": "feijoada"})["count"], 1)
        self.assertEqual(plan({"category": "all", "query": "salmoura"})["first_en"], "brine")
        self.assertEqual(plan({"category": "dish", "query": "brasileiro"})["count"], 3)
        self.assertEqual(plan({"category": "tool", "query": ""})["count"], 5)

    def test_no_match_and_validation(self):
        r = plan({"category": "all", "query": "sushi"})
        self.assertEqual(r["count"], 0)
        self.assertEqual(r["warnings"], ["no_match"])
        with self.assertRaises(ValueError):
            plan({"category": "drink", "query": ""})
        with self.assertRaises(ValueError):
            plan({"category": "all", "query": "x" * 61})

    def test_every_term_trilingual(self):
        for term in TERMS:
            self.assertEqual(len(term), 7)
            self.assertTrue(all(term))


class PageTest(unittest.TestCase):
    def test_i18n_parity_and_selector(self):
        raw = PAGE.split("var I18N=", 1)[1].split(";\nvar FIELDS", 1)[0]
        i18n = json.loads(raw)
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = set(i18n["en"])
        self.assertEqual(keys, set(i18n["pt"]))
        self.assertEqual(keys, set(i18n["es"]))
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class ServerTest(unittest.TestCase):
    def test_health_demo_and_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1998", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r), plan(DEMO))
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/glossary",
                data=json.dumps({"category": "dish", "query": "moqueca"}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["first_en"], "moqueca")
        finally:
            httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
