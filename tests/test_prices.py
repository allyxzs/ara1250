import json
import os
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))

from price_manager.core import analyze, chart_svg, demo_data  # noqa: E402
from price_manager.server import Handler  # noqa: E402
from price_manager.web import DICIONARIOS, page_html  # noqa: E402


def one(**over):
    data = {"targetMarginPct": 30, "taxPct": 12, "feePct": 3,
            "products": [{"name": "X", "sku": "X-1", "cost": 55,
                          "currentPrice": 100, "competitorPrice": 90,
                          "unitsSold": 10, "category": "c"}]}
    data.update(over)
    return data


class CoreTests(unittest.TestCase):
    def test_suggested_price_formula(self):
        p = analyze(one())["products"][0]
        self.assertAlmostEqual(p["suggestedPrice"], 55 / 0.55)  # = 100

    def test_margin_markup_gap_status(self):
        p = analyze(one())["products"][0]
        self.assertAlmostEqual(p["marginPct"], 30.0)  # 1-.55-.15
        self.assertAlmostEqual(p["markupPct"], 81.82)
        self.assertAlmostEqual(p["competitorGapPct"], 11.11)
        self.assertEqual(p["status"], "healthy")

    def test_statuses(self):
        d = demo_data()
        statuses = {p["name"]: p["status"] for p in analyze(d)["products"]}
        self.assertEqual(statuses["Breeze Fan"], "below-target")
        self.assertEqual(statuses["Aurora Lamp"], "healthy")
        self.assertEqual(statuses["Delta Mug"], "premium")

    def test_revenue_profit_potential(self):
        p = analyze(one(products=[{"name": "Y", "sku": "Y", "cost": 68,
                                   "currentPrice": 119,
                                   "competitorPrice": 109,
                                   "unitsSold": 85,
                                   "category": "climate"}]))["products"][0]
        self.assertAlmostEqual(p["revenue"], 119 * 85)
        self.assertAlmostEqual(p["grossProfit"], 51 * 85)
        self.assertGreater(p["potentialDeltaProfit"], 0)

    def test_indicators(self):
        ind = analyze(demo_data())["indicators"]
        self.assertEqual(ind["productCount"], 6)
        self.assertEqual(ind["belowTargetCount"], 2)
        self.assertEqual(ind["totalUnits"], 2075)
        self.assertAlmostEqual(ind["averageTicket"],
                               round(ind["totalRevenue"] / 2075, 2))

    def test_process_steps_derived(self):
        rows = {p["name"]: p for p in analyze(demo_data())["products"]}
        echo = {s["key"]: s["state"] for s in rows["Echo Speaker"]["steps"]}
        self.assertEqual(echo["competitor"], "pending")  # no competitor
        self.assertEqual(echo["margin"], "attention")
        aurora = {s["key"]: s["state"] for s in rows["Aurora Lamp"]["steps"]}
        self.assertEqual(aurora["publication"], "done")
        self.assertEqual(len(rows["Aurora Lamp"]["steps"]), 5)

    def test_burden_at_or_over_100_rejected(self):
        with self.assertRaisesRegex(ValueError, "below 100"):
            analyze(one(targetMarginPct=85))  # 85+12+3 = 100

    def test_validation_errors(self):
        for bad in ({"products": []}, {"products": [{"currentPrice": 1}]},
                    one(products=[{"name": "X", "cost": -1,
                                   "currentPrice": 10}]),
                    one(products=[{"name": "X", "cost": 1,
                                   "currentPrice": 0}]),
                    one(taxPct=100), "nope"):
            with self.assertRaises(ValueError):
                analyze(bad)

    def test_chart_deterministic(self):
        svg = chart_svg()
        self.assertEqual(svg, chart_svg())
        self.assertIn("Aurora Lamp", svg)
        self.assertIn("#ff3b6b", svg)


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def get(self, path):
        with urllib.request.urlopen(
                f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode()

    def test_health(self):
        status, body = self.get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body),
                         {"ok": True, "agente": "ara1250", "porta": 12500})

    def test_demo_and_page(self):
        _, body = self.get("/api/demo")
        self.assertEqual(json.loads(body)["indicators"]["productCount"], 6)
        _, page = self.get("/")
        self.assertIn("ara1250-lang", page)

    def test_post_prices_and_error(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/prices",
            data=json.dumps(one()).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["products"][0]["status"],
                             "healthy")
        bad = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/prices",
            data=b'{"products": []}',
            headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad)
        self.assertEqual(ctx.exception.code, 400)


class I18nTests(unittest.TestCase):
    def test_dictionaries_same_nonempty_keys(self):
        keys = {lang: set(d) for lang, d in DICIONARIOS.items()}
        self.assertEqual(set(DICIONARIOS), {"en", "pt", "es"})
        self.assertEqual(keys["en"], keys["pt"])
        self.assertEqual(keys["en"], keys["es"])
        for d in DICIONARIOS.values():
            self.assertTrue(all(isinstance(v, str) and v.strip()
                                for v in d.values()))

    def test_page_selector_storage_default_no_cdn(self):
        page = page_html()
        for marker in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'localStorage.getItem("ara1250-lang")||"en"',
                       'localStorage.setItem("ara1250-lang",lang)',
                       '<html lang="en">', "document.documentElement.lang",
                       "flex-wrap:wrap", "minmax("):
            self.assertIn(marker, page)
        for banned in ("http://cdn", "https://cdn", "unpkg", "jsdelivr",
                       "googleapis"):
            self.assertNotIn(banned, page)
        for lang in ("en", "pt", "es"):
            self.assertIn(DICIONARIOS[lang]["title"], page)

    def test_readmes_exist_link_and_demo(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                head = f.read(1200)
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif"):
                self.assertIn(link, head, f"{name} missing {link}")
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                self.assertIn("127.0.0.1:12500", f.read())


if __name__ == "__main__":
    unittest.main()
