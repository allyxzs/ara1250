import argparse
import json
import sys

from .core import analyze, chart_svg, demo_data
from .server import serve

TEXTS = {
    "en": {"title": "ARA 1250 — Price Manager (demo, 2026-12-17)",
           "suggested": "suggested", "margin": "margin",
           "avg": "average margin", "below": "below target",
           "ticket": "average ticket", "potential": "repricing potential"},
    "pt": {"title": "ARA 1250 — Gestor de Preços (demo, 2026-12-17)",
           "suggested": "sugerido", "margin": "margem",
           "avg": "margem média", "below": "abaixo da meta",
           "ticket": "ticket médio", "potential": "potencial de reprecificação"},
    "es": {"title": "ARA 1250 — Gestor de Precios (demo, 2026-12-17)",
           "suggested": "sugerido", "margin": "margen",
           "avg": "margen medio", "below": "por debajo de la meta",
           "ticket": "ticket medio", "potential": "potencial de reprecio"},
}


def show(result, lang="en"):
    t = TEXTS.get(lang, TEXTS["en"])
    print(t["title"])
    for p in result["products"]:
        print(f"- {p['name']:<16} {p['sku']:<7} {p['currentPrice']:>8.2f} "
              f"→ {t['suggested']} {p['suggestedPrice']:>8.2f}  "
              f"{t['margin']} {p['marginPct']:>6.2f}%  {p['status']}")
    ind = result["indicators"]
    print(f"{t['avg']} {ind['averageMarginPct']}% · {t['below']} "
          f"{ind['belowTargetCount']}/{ind['productCount']} · "
          f"{t['ticket']} {ind['averageTicket']:.2f} · "
          f"{t['potential']} +{ind['potentialDeltaProfit']:.2f}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1250 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1250")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "prices", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(demo_data()), a.lang)
            return 0
        if a.cmd == "prices":
            if not a.arg:
                print("usage: ara1250 prices exemplo/precos.json",
                      file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            show(analyze(data), a.lang)
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
            return 0
        if a.cmd == "serve":
            serve()
            return 0
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 2
