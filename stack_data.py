"""
stack_data.py — Curated "stack map" analysis for the Stack Maps dashboard page.

Each sector is broken into layers. Within a layer:
  primary   = holdings whose full portfolio weight is counted in THIS layer.
  secondary = holdings that also play a role here but whose weight is counted
              in their primary layer (shown without a weight).
  gaps      = parts of the layer you don't own, each with ranked candidates.

Candidate ratings: moat (wide/narrow), fcf (++/+/-), pe (low/mid/high/v.high/
speculative). stale=True marks "†" items (latest results not re-checked).

The `w` on each primary holding is the 11/25/2026 snapshot weight (% of total
portfolio). The dashboard recomputes these live from the Google Sheet where the
ticker has a live price, and falls back to this snapshot value otherwise
(private/untracked names like SPCX and ANT have no live quote).

Source: Claude-chat "stack map" PDFs prepared for Julie Cole, 11/25/2026.
Ratings are qualitative, not personalized investment advice.
"""


def _c(ticker, moat, fcf, pe, stale=False):
    return {"ticker": ticker, "moat": moat, "fcf": fcf, "pe": pe, "stale": stale}


AI_TECH = {
    "sector": "AI / Tech",
    "snapshot_date": "2026-11-25",
    "note": ("Tech is 21.1% of the total portfolio (41.5% of individual stocks) "
             "at the 11/25/26 snapshot, before counting tech inside VTTHX / VVIAX."),
    "layers": [
        {
            "name": "Apps & devices", "kind": "digital", "counts_as_tech": True,
            "primary": [
                {"ticker": "AAPL", "w": 1.6, "note": "iPhones & devices"},
                {"ticker": "INTU", "w": 0.9, "note": "Tax & small-business software"},
                {"ticker": "TSLA", "w": 0.7, "note": "EVs & self-driving"},
                {"ticker": "AXON", "w": 0.7, "note": "Police body cams & software"},
                {"ticker": "PLTR", "w": 0.4, "note": "AI data-analytics software"},
                {"ticker": "CRM",  "w": 0.2, "note": "Sales software & AI agents"},
            ],
            "secondary": [
                {"ticker": "MSFT", "note": "Copilot, Office"},
                {"ticker": "MSFT", "note": "Security: Defender, Sentinel, Entra"},
                {"ticker": "GOOG", "note": "Search, YouTube"},
                {"ticker": "GOOG", "note": "Security: Mandiant"},
                {"ticker": "META", "note": "Facebook, Instagram"},
            ],
            "gaps": [
                {"label": "Partial gap: pure-play cybersecurity", "candidates": [
                    _c("PANW", "wide", "++", "high"),
                    _c("FTNT", "wide", "++", "mid"),
                    _c("CRWD", "wide", "++", "v.high"),
                ]},
            ],
        },
        {
            "name": "AI models", "kind": "digital", "counts_as_tech": True,
            "primary": [
                {"ticker": "ANT", "w": 0.05, "note": "Claude AI models"},
            ],
            "secondary": [
                {"ticker": "GOOG", "note": "Gemini"},
                {"ticker": "META", "note": "Muse"},
                {"ticker": "MSFT", "note": "Copilot / OpenAI stake"},
                {"ticker": "AMZN", "note": "Anthropic investment"},
                {"ticker": "SPCX", "note": "Grok / xAI"},
                {"ticker": "TSLA", "note": "Self-driving AI"},
            ],
            "gaps": [],
        },
        {
            "name": "Cloud & hyperscale platforms", "kind": "digital", "counts_as_tech": True,
            "tag": "heaviest layer",
            "primary": [
                {"ticker": "MSFT", "w": 2.4, "note": "Azure cloud & Office"},
                {"ticker": "AMZN", "w": 2.0, "note": "AWS cloud & e-commerce"},
                {"ticker": "GOOG", "w": 1.3, "note": "Google Cloud & Search"},
                {"ticker": "META", "w": 1.0, "note": "Social apps & AI data centers"},
                {"ticker": "SPCX", "w": 0.8, "note": "Starlink & AI compute"},
            ],
            "secondary": [],
            "gaps": [
                {"label": "Gap: data / database software", "candidates": [
                    _c("DDOG", "narrow", "++", "v.high"),
                    _c("SNOW", "narrow", "+", "v.high"),
                    _c("ORCL", "wide", "-", "mid"),
                ]},
            ],
        },
        {
            "name": "Servers & networking", "kind": "digital", "counts_as_tech": True,
            "primary": [
                {"ticker": "DELL", "w": 1.3, "note": "AI servers & storage"},
            ],
            "secondary": [
                {"ticker": "AVGO", "note": "Networking chips"},
            ],
            "gaps": [
                {"label": "Gap: optical networking & fiber", "candidates": [
                    _c("ANET", "wide", "++", "high"),
                    _c("GLW", "narrow", "+", "high"),
                    _c("CIEN", "narrow", "+", "high"),
                ]},
            ],
        },
        {
            "name": "Chip design", "kind": "digital", "counts_as_tech": True,
            "primary": [
                {"ticker": "NVDA", "w": 2.1, "note": "AI GPUs"},
                {"ticker": "AVGO", "w": 2.0, "note": "Custom AI chips & networking"},
                {"ticker": "ADI",  "w": 1.1, "note": "Analog & power chips"},
                {"ticker": "QCOM", "w": 0.3, "note": "Phone & auto chips"},
            ],
            "secondary": [
                {"ticker": "AAPL", "note": "Designs its own chips"},
                {"ticker": "GOOG", "note": "TPU AI chips"},
                {"ticker": "AMZN", "note": "Trainium AI chips"},
                {"ticker": "TSLA", "note": "AI5 / AI6 self-driving chips"},
            ],
            "gaps": [
                {"label": "Gap: memory", "candidates": [
                    _c("MU", "narrow", "++", "low"),
                    _c("WDC", "narrow", "+", "mid", stale=True),
                    _c("STX", "narrow", "+", "mid", stale=True),
                ]},
                {"label": "Gap: CPUs", "candidates": [
                    _c("AMD", "narrow", "+", "high"),
                    _c("ARM", "wide", "+", "v.high", stale=True),
                    _c("INTC", "narrow", "-", "speculative", stale=True),
                ]},
                {"label": "Gap: chip-design software", "candidates": [
                    _c("CDNS", "wide", "++", "high"),
                    _c("SNPS", "wide", "++", "high"),
                    _c("KEYS", "narrow", "++", "mid", stale=True),
                ]},
            ],
        },
        {
            "name": "Chip manufacturing", "kind": "physical", "counts_as_tech": True,
            "primary": [
                {"ticker": "TSM", "w": 0.9, "note": "Contract chip factories"},
            ],
            "secondary": [
                {"ticker": "TSLA", "note": "TeraFab JV (planned)"},
                {"ticker": "SPCX", "note": "TeraFab JV (planned)"},
            ],
            "gaps": [],
        },
        {
            "name": "Chipmaking equipment & materials", "kind": "physical", "counts_as_tech": True,
            "primary": [
                {"ticker": "AMAT", "w": 1.1, "note": "Deposition & materials tools"},
                {"ticker": "ASML", "w": 0.4, "note": "EUV lithography (bought 11/25)"},
            ],
            "secondary": [],
            "gaps": [
                {"label": "Gap: etch & inspection", "candidates": [
                    _c("LRCX", "wide", "++", "high", stale=True),
                    _c("KLAC", "wide", "++", "high", stale=True),
                    _c("ONTO", "narrow", "+", "high", stale=True),
                ]},
                {"label": "Gap: chip materials & gases", "candidates": [
                    _c("LIN", "wide", "++", "mid", stale=True),
                    _c("ENTG", "narrow", "+", "high", stale=True),
                    _c("APD", "wide", "+", "mid", stale=True),
                ]},
            ],
        },
        {
            "name": "Power, cooling & fuel", "kind": "physical", "counts_as_tech": False,
            "tag": "not counted as tech",
            "primary": [
                {"ticker": "KMI",  "w": 1.7, "note": "Gas pipelines: fuel for power plants"},
                {"ticker": "DOV",  "w": 0.9, "note": "Liquid cooling for servers"},
                {"ticker": "ECL",  "w": 0.8, "note": "Cooling water & server cooling"},
                {"ticker": "CAT",  "w": 0.5, "note": "Power generators & turbines"},
                {"ticker": "GNRC", "w": 0.4, "note": "Backup generators"},
                {"ticker": "ET",   "w": 0.4, "note": "Gas pipelines: fuel"},
            ],
            "secondary": [],
            "gaps": [
                {"label": "Gap: power & thermal equipment", "candidates": [
                    _c("VRT", "narrow", "++", "high"),
                    _c("GEV", "wide", "++", "v.high"),
                    _c("ETN", "wide", "++", "high", stale=True),
                ]},
                {"label": "Gap: utilities / nuclear power", "candidates": [
                    _c("CEG", "wide", "+", "high"),
                    _c("VST", "narrow", "+", "mid"),
                    _c("NEE", "wide", "-", "mid", stale=True),
                ]},
                {"label": "Gap: data-center real estate", "candidates": [
                    _c("EQIX", "wide", "+", "high"),
                    _c("DLR", "narrow", "+", "high", stale=True),
                    _c("IRM", "narrow", "+", "high", stale=True),
                ]},
            ],
        },
        {
            "name": "Raw materials", "kind": "physical", "counts_as_tech": True,
            "primary": [
                {"ticker": "RIO",  "w": 0.5, "note": "Copper for wiring & grid"},
                {"ticker": "MP",   "w": 0.4, "note": "Rare-earth mining & magnets"},
                {"ticker": "USAR", "w": 0.2, "note": "Rare-earth magnets"},
                {"ticker": "IDR",  "w": 0.2, "note": "Gold; rare-earth exploration"},
            ],
            "secondary": [],
            "gaps": [
                {"label": "Gap: uranium & nuclear fuel", "candidates": [
                    _c("CCJ", "wide", "+", "high"),
                    _c("BWXT", "wide", "+", "high", stale=True),
                    _c("LEU", "narrow", "+", "speculative", stale=True),
                ]},
            ],
        },
    ],
}

# Sectors available on the Stack Maps page. Rollout: add the other five here.
STACKS = {
    "AI / Tech": AI_TECH,
}


def all_primary_tickers(stack):
    """Every ticker that carries a primary weight in this stack."""
    return {h["ticker"] for layer in stack["layers"] for h in layer["primary"]}
