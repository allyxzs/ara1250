"""Testable pricing core for ARA 1250 (stdlib only, offline, deterministic).

It only organizes numbers supplied by the user: current net margin (after the
tax/fee percentages given), markup, the price that would hit a target margin
(cost / (1 - target - tax - fee)), competitor gap, status, revenue, gross
profit, repricing potential, headline indicators and the pricing-process
stage of each product. It is not pricing/financial advice.
"""
import html
import math

REFERENCE_DATE = "2026-12-17"
RAINBOW = ["#ff3b6b", "#ff8a3d", "#ffd23d", "#3dff8a", "#3dc8ff", "#b03dff"]


def _num(value, field, minimum=None, exclusive_minimum=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field} must be a number")
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{field} must be a finite number")
    if minimum is not None:
        if exclusive_minimum and value <= minimum:
            raise ValueError(f"{field} must be greater than {minimum}")
        if not exclusive_minimum and value < minimum:
            raise ValueError(f"{field} must be at least {minimum}")
    return value


def _pct(data, field):
    value = _num(data.get(field, 0), field, 0)
    if value >= 100:
        raise ValueError(f"{field} must be below 100 (%)")
    return value


def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object with a 'products' list")
    products = data.get("products")
    if not isinstance(products, list) or not products:
        raise ValueError("products must be a non-empty list")
    target = _pct(data, "targetMarginPct")
    tax = _pct(data, "taxPct")
    fee = _pct(data, "feePct")
    burden = target + tax + fee
    if burden >= 100:
        raise ValueError(
            "targetMarginPct + taxPct + feePct must be below 100% "
            f"(got {burden:g}%); no price can reach that margin")
    denom = 1 - burden / 100
    keep = 1 - (tax + fee) / 100  # share of price left after taxes/fees

    rows = []
    for i, p in enumerate(products):
        if not isinstance(p, dict):
            raise ValueError(f"products[{i}] must be an object")
        name = str(p.get("name", "")).strip()
        if not name:
            raise ValueError(f"products[{i}].name is required")
        sku = str(p.get("sku", "")).strip()
        category = str(p.get("category", "")).strip() or "uncategorized"
        cost = _num(p.get("cost"), f"products[{i}].cost", 0)
        price = _num(p.get("currentPrice"), f"products[{i}].currentPrice",
                     0, exclusive_minimum=True)
        competitor = p.get("competitorPrice")
        if competitor is not None:
            competitor = _num(competitor, f"products[{i}].competitorPrice",
                              0, exclusive_minimum=True)
        units = _num(p.get("unitsSold", 0), f"products[{i}].unitsSold", 0)
        if units != int(units):
            raise ValueError(f"products[{i}].unitsSold must be a whole number")
        units = int(units)

        margin = (price * keep - cost) / price * 100
        markup = (price - cost) / cost * 100 if cost > 0 else None
        suggested = cost / denom
        gap_pct = ((price - competitor) / competitor * 100
                   if competitor is not None else None)
        if margin < target:
            status = "below-target"
        elif margin >= target + 10:
            status = "premium"
        else:
            status = "healthy"
        revenue = price * units
        gross = (price - cost) * units
        net = (price * keep - cost) * units
        potential_profit = (suggested * keep - cost) * units
        approved = margin >= target and (gap_pct is None or gap_pct <= 10)
        steps = [
            {"key": "cost", "state": "done" if cost > 0 else "attention"},
            {"key": "margin",
             "state": "done" if margin >= target else "attention"},
            {"key": "competitor",
             "state": ("pending" if gap_pct is None
                       else "done" if gap_pct <= 5 else "attention")},
            {"key": "approval", "state": "done" if approved else "pending"},
            {"key": "publication",
             "state": "done" if approved and gap_pct is not None else "pending"},
        ]
        rows.append({
            "name": name, "sku": sku, "category": category,
            "cost": round(cost, 2), "currentPrice": round(price, 2),
            "competitorPrice": (round(competitor, 2)
                                if competitor is not None else None),
            "unitsSold": units,
            "marginPct": round(margin, 2),
            "markupPct": round(markup, 2) if markup is not None else None,
            "suggestedPrice": round(suggested, 2),
            "competitorGapPct": (round(gap_pct, 2)
                                 if gap_pct is not None else None),
            "status": status,
            "revenue": round(revenue, 2),
            "grossProfit": round(gross, 2),
            "netProfit": round(net, 2),
            "potentialRevenue": round(suggested * units, 2),
            "potentialProfit": round(potential_profit, 2),
            "potentialDeltaProfit": round(potential_profit - net, 2),
            "steps": steps,
        })

    total_units = sum(r["unitsSold"] for r in rows)
    total_revenue = sum(r["revenue"] for r in rows)
    if total_revenue > 0:
        avg_margin = (sum(r["marginPct"] * r["revenue"] for r in rows)
                      / total_revenue)
    else:
        avg_margin = sum(r["marginPct"] for r in rows) / len(rows)
    categories = {}
    for r in rows:
        c = categories.setdefault(r["category"],
                                  {"category": r["category"], "products": 0,
                                   "revenue": 0.0, "grossProfit": 0.0})
        c["products"] += 1
        c["revenue"] = round(c["revenue"] + r["revenue"], 2)
        c["grossProfit"] = round(c["grossProfit"] + r["grossProfit"], 2)
    return {
        "referenceDate": REFERENCE_DATE,
        "targetMarginPct": target, "taxPct": tax, "feePct": fee,
        "products": rows,
        "indicators": {
            "productCount": len(rows),
            "averageMarginPct": round(avg_margin, 2),
            "belowTargetCount": sum(1 for r in rows
                                    if r["status"] == "below-target"),
            "healthyCount": sum(1 for r in rows if r["status"] == "healthy"),
            "premiumCount": sum(1 for r in rows if r["status"] == "premium"),
            "totalUnits": total_units,
            "totalRevenue": round(total_revenue, 2),
            "totalGrossProfit": round(sum(r["grossProfit"] for r in rows), 2),
            "totalNetProfit": round(sum(r["netProfit"] for r in rows), 2),
            "averageTicket": (round(total_revenue / total_units, 2)
                              if total_units else 0.0),
            "potentialDeltaProfit": round(
                sum(r["potentialDeltaProfit"] for r in rows
                    if r["status"] == "below-target"), 2),
        },
        "categories": [categories[k] for k in sorted(categories)],
    }


def demo_data():
    """Deterministic fictional demo (fixed reference date, offline)."""
    return {
        "targetMarginPct": 30, "taxPct": 12, "feePct": 3,
        "products": [
            {"name": "Aurora Lamp", "sku": "LMP-01", "cost": 42,
             "currentPrice": 89.90, "competitorPrice": 94.90,
             "unitsSold": 120, "category": "lighting"},
            {"name": "Breeze Fan", "sku": "FAN-02", "cost": 68,
             "currentPrice": 119.00, "competitorPrice": 109.00,
             "unitsSold": 85, "category": "climate"},
            {"name": "Cedar Shelf", "sku": "SHF-03", "cost": 95,
             "currentPrice": 210.00, "competitorPrice": 199.00,
             "unitsSold": 40, "category": "furniture"},
            {"name": "Delta Mug", "sku": "MUG-04", "cost": 8,
             "currentPrice": 24.90, "competitorPrice": 19.90,
             "unitsSold": 640, "category": "kitchen"},
            {"name": "Echo Speaker", "sku": "SPK-05", "cost": 55,
             "currentPrice": 99.90, "unitsSold": 210, "category": "audio"},
            {"name": "Fable Notebook", "sku": "NTB-06", "cost": 6.50,
             "currentPrice": 14.90, "competitorPrice": 16.50,
             "unitsSold": 980, "category": "stationery"},
        ],
    }


def chart_svg(data=None):
    """Deterministic SVG: current vs suggested price per product (rainbow)."""
    result = analyze(data or demo_data())
    rows = result["products"]
    width, row_h, top = 920, 64, 92
    height = top + row_h * len(rows) + 56
    peak = max(max(r["currentPrice"], r["suggestedPrice"]) for r in rows) or 1
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" rx="24" fill="#0b0b18"/>',
        '<text x="36" y="44" font-family="sans-serif" font-size="26" '
        'font-weight="bold" fill="#f5f3ff">ARA 1250 · Price Manager</text>',
        '<text x="36" y="70" font-family="sans-serif" font-size="14" '
        'fill="#a5b4fc">Current price (bright) vs suggested price for the '
        f'target margin (outline) · {REFERENCE_DATE}</text>',
    ]
    for i, r in enumerate(rows):
        y = top + i * row_h
        color = RAINBOW[i % len(RAINBOW)]
        cur_w = 430 * r["currentPrice"] / peak
        sug_w = 430 * r["suggestedPrice"] / peak
        parts.append(
            f'<text x="36" y="{y + 22}" font-family="sans-serif" '
            f'font-size="15" fill="#e9e7ff">{html.escape(r["name"])}</text>')
        parts.append(
            f'<rect x="240" y="{y}" width="{sug_w:.1f}" height="26" rx="13" '
            f'fill="none" stroke="{color}" stroke-width="2" '
            'stroke-dasharray="5 4"/>')
        parts.append(
            f'<rect x="240" y="{y + 5}" width="{cur_w:.1f}" height="16" '
            f'rx="8" fill="{color}"/>')
        parts.append(
            f'<text x="{248 + max(cur_w, sug_w):.1f}" y="{y + 22}" '
            'font-family="sans-serif" font-size="14" fill="#e9e7ff">'
            f'{r["currentPrice"]:.2f} → {r["suggestedPrice"]:.2f} · '
            f'{r["marginPct"]:.1f}%</text>')
    parts.append(
        f'<text x="36" y="{height - 20}" font-family="sans-serif" '
        'font-size="12" fill="#8b8bb8">Fictional demo data · organizes '
        'user-supplied numbers only · not pricing advice</text></svg>')
    return "\n".join(parts) + "\n"
