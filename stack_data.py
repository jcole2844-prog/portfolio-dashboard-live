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

FINANCIALS = {
    "sector": "Financials",
    "snapshot_date": "2026-11-25",
    "note": "Financials total 7.1% of the portfolio (14.0% of individual stocks).",
    "layers": [
        {"name": "Money-center banks", "tag": "heaviest layer",
         "primary": [{"ticker": "JPM", "w": 1.7, "note": "Largest US bank: consumer, commercial, IB"},
                     {"ticker": "BAC", "w": 0.6, "note": "Consumer banking, Merrill wealth"}],
         "secondary": [], "gaps": [], "nogap_note": "Two of the four largest US banks owned"},
        {"name": "Regional & community banks",
         "primary": [{"ticker": "PNC", "w": 0.9, "note": "Super-regional: commercial & retail"},
                     {"ticker": "DWNX", "w": 0.6, "note": "Small NY community bank, thinly traded"},
                     {"ticker": "FITB", "w": 0.3, "note": "Midwest regional; integrating Comerica"}],
         "secondary": [], "gaps": [], "nogap_note": "Overlap instead: 3 regionals, same credit & rate risks"},
        {"name": "Investment banking & trading", "tag": "covered",
         "primary": [{"ticker": "GS", "w": 1.6, "note": "M&A advisory, trading, asset & wealth mgmt"}],
         "secondary": [{"ticker": "JPM", "note": "#1 global investment bank"},
                       {"ticker": "BAC", "note": "Markets & trading"}], "gaps": []},
        {"name": "Payment networks", "tag": "covered",
         "primary": [{"ticker": "MA", "w": 1.5, "note": "Global card network"}],
         "secondary": [{"ticker": "JPM", "note": "Chase cards & merchant services"},
                       {"ticker": "AAPL", "note": "Apple Pay"}, {"ticker": "AMZN", "note": "Amazon Pay"}],
         "gaps": [], "nogap_note": "V would duplicate MA"},
        {"name": "Cards, consumer lending & fintech",
         "primary": [],
         "secondary": [{"ticker": "JPM", "note": "Chase Sapphire cards"},
                       {"ticker": "BAC", "note": "Credit cards"}],
         "gaps": [{"label": "Gap: closed-loop card & fintech", "candidates": [
             _c("AXP", "wide", "++", "mid"), _c("COF", "narrow", "+", "low", stale=True),
             _c("PYPL", "narrow", "++", "low", stale=True)]}]},
        {"name": "Asset & wealth management",
         "primary": [],
         "secondary": [{"ticker": "GS", "note": "Asset & wealth management"},
                       {"ticker": "BAC", "note": "Merrill"}, {"ticker": "JPM", "note": "J.P. Morgan Asset Mgmt"}],
         "gaps": [{"label": "Gap: asset manager & brokerage", "candidates": [
             _c("BLK", "wide", "++", "high"), _c("SCHW", "wide", "++", "mid", stale=True),
             _c("MS", "wide", "++", "mid", stale=True)]}]},
        {"name": "Alternative assets & private credit",
         "primary": [], "secondary": [{"ticker": "GS", "note": "Private credit & alternatives"}],
         "gaps": [{"label": "Gap: alternative asset managers", "candidates": [
             _c("BX", "wide", "++", "high", stale=True), _c("KKR", "wide", "+", "high", stale=True),
             _c("APO", "narrow", "++", "mid", stale=True)]}]},
        {"name": "Exchanges, ratings & financial data",
         "primary": [], "secondary": [{"ticker": "MA", "note": "Data & services segment"}],
         "gaps": [{"label": "Gap: market 'toll roads'", "candidates": [
             _c("SPGI", "wide", "++", "high"), _c("CME", "wide", "++", "high", stale=True),
             _c("ICE", "wide", "++", "mid", stale=True)]}]},
        {"name": "Property & casualty insurance",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Gap: P&C insurers", "candidates": [
             _c("CB", "wide", "++", "low"), _c("PGR", "wide", "++", "low"),
             _c("BRK.B", "wide", "++", "mid", stale=True)]}]},
        {"name": "Insurance brokers",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Gap: brokers (capital-light)", "candidates": [
             _c("AJG", "wide", "++", "high", stale=True), _c("MMC", "wide", "++", "mid", stale=True),
             _c("AON", "wide", "++", "mid", stale=True)]}]},
        {"name": "Life insurance & retirement",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Optional: life & annuities", "candidates": [
             _c("AFL", "narrow", "++", "low", stale=True), _c("MET", "narrow", "++", "low", stale=True),
             _c("PRU", "narrow", "+", "low", stale=True)]}]},
    ],
}

CONSUMER = {
    "sector": "Consumer",
    "snapshot_date": "2026-11-25",
    "note": "Discretionary 2.7% (AMZN+TSLA, counted in tech) + staples 3.7% of the portfolio.",
    "layers": [
        {"name": "E-commerce & marketplaces", "tag": "heaviest layer",
         "primary": [{"ticker": "AMZN", "w": 2.0, "note": "Online retail, marketplace, Prime"}],
         "secondary": [{"ticker": "WMT", "note": "Walmart.com & marketplace"}],
         "gaps": [], "nogap_note": "AMZN dominates; heavy single-name weight"},
        {"name": "Autos & EVs",
         "primary": [{"ticker": "TSLA", "w": 0.7, "note": "EVs & robotaxi"}],
         "secondary": [{"ticker": "GOOG", "note": "Waymo robotaxi"}],
         "gaps": [], "nogap_note": "Legacy automakers are low-quality; not needed"},
        {"name": "Home improvement & housing",
         "primary": [], "secondary": [{"ticker": "GNRC", "note": "Home standby generators"}],
         "gaps": [{"label": "Gap: home improvement", "candidates": [
             _c("HD", "wide", "++", "high"), _c("LOW", "wide", "++", "mid", stale=True),
             _c("SHW", "wide", "++", "high", stale=True)]}]},
        {"name": "Off-price & specialty retail",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Gap: off-price & auto-parts retail", "candidates": [
             _c("TJX", "wide", "++", "high", stale=True), _c("ORLY", "wide", "++", "v.high", stale=True),
             _c("AZO", "wide", "++", "high", stale=True)]}]},
        {"name": "Restaurants",
         "primary": [], "secondary": [{"ticker": "SYY", "note": "Supplies restaurants (foodservice)"},
                                      {"ticker": "PEP", "note": "Fountain drinks & snacks in restaurants"}],
         "gaps": [{"label": "Gap: restaurant brands", "candidates": [
             _c("MCD", "wide", "++", "high", stale=True), _c("CMG", "wide", "++", "high", stale=True),
             _c("DRI", "narrow", "++", "mid", stale=True)]}]},
        {"name": "Travel, leisure & experiences",
         "primary": [], "secondary": [{"ticker": "MA", "note": "Cross-border travel spending"},
                                      {"ticker": "AMZN", "note": "Prime Video"}],
         "gaps": [{"label": "Gap: travel booking & lodging", "candidates": [
             _c("BKNG", "wide", "++", "mid", stale=True), _c("MAR", "wide", "++", "high", stale=True),
             _c("RCL", "narrow", "++", "mid", stale=True)]}]},
        {"name": "Consumer credit & payments", "tag": "covered",
         "primary": [], "secondary": [{"ticker": "MA", "note": "Card network"},
                                      {"ticker": "JPM", "note": "Chase cards"},
                                      {"ticker": "BAC", "note": "Consumer banking & cards"}],
         "gaps": [], "nogap_note": "Financials already cover the consumer wallet"},
        {"name": "Mass retail & warehouse clubs",
         "primary": [{"ticker": "WMT", "w": 0.5, "note": "Discount retail, grocery, Sam's Club"}],
         "secondary": [{"ticker": "AMZN", "note": "Whole Foods & grocery delivery"},
                       {"ticker": "CVS", "note": "Front-store retail"}],
         "gaps": [{"label": "Gap: warehouse club & grocery", "candidates": [
             _c("COST", "wide", "++", "v.high"), _c("BJ", "narrow", "+", "mid", stale=True),
             _c("KR", "narrow", "+", "low", stale=True)]}]},
        {"name": "Food & beverage brands",
         "primary": [{"ticker": "PEP", "w": 1.1, "note": "Frito-Lay snacks & beverages"}],
         "secondary": [{"ticker": "CCK", "note": "Beverage cans (Materials)"}],
         "gaps": [{"label": "Optional: diversify beyond PEP", "candidates": [
             _c("KO", "wide", "++", "high", stale=True), _c("MDLZ", "wide", "++", "mid", stale=True),
             _c("HSY", "wide", "+", "mid", stale=True)]}]},
        {"name": "Household & personal care",
         "primary": [{"ticker": "KMB", "w": 1.3, "note": "Huggies, Kleenex + Kenvue brands"}],
         "secondary": [],
         "gaps": [{"label": "Optional: category leader", "candidates": [
             _c("PG", "wide", "++", "high"), _c("CL", "wide", "++", "mid", stale=True),
             _c("CHD", "narrow", "++", "high", stale=True)]}]},
        {"name": "Food distribution", "tag": "covered",
         "primary": [{"ticker": "SYY", "w": 0.7, "note": "Largest US foodservice distributor"}],
         "secondary": [], "gaps": [], "nogap_note": "Dominant player owned"},
        {"name": "Tobacco & alcohol",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Gap: high-yield defensive", "candidates": [
             _c("PM", "wide", "++", "mid", stale=True), _c("MO", "wide", "++", "low", stale=True),
             _c("STZ", "wide", "+", "low", stale=True)]}]},
    ],
}

INDUSTRIALS = {
    "sector": "Industrials",
    "snapshot_date": "2026-11-25",
    "note": "Industrials total 8.1% of the portfolio (16.0% of individual stocks).",
    "layers": [
        {"name": "Defense primes & shipbuilding", "tag": "heaviest layer",
         "primary": [{"ticker": "NOC", "w": 1.1, "note": "B-21 bomber, Sentinel ICBM, space"},
                     {"ticker": "GD", "w": 1.1, "note": "Submarines, combat vehicles, IT"},
                     {"ticker": "HII", "w": 0.5, "note": "Navy shipbuilding: carriers, subs"}],
         "secondary": [{"ticker": "RTX", "note": "Raytheon missiles & air defense"},
                       {"ticker": "PLTR", "note": "Defense AI & targeting software"}],
         "gaps": [], "nogap_note": "Overlap instead: 3 primes plus RTX, TDG"},
        {"name": "Commercial aerospace & aftermarket",
         "primary": [{"ticker": "RTX", "w": 0.6, "note": "Pratt & Whitney engines, Collins avionics"},
                     {"ticker": "TDG", "w": 0.4, "note": "Proprietary aircraft parts & aftermarket"}],
         "secondary": [{"ticker": "GD", "note": "Gulfstream business jets"}],
         "gaps": [{"label": "Gap: engines & structural parts", "candidates": [
             _c("GE", "wide", "++", "high"), _c("HWM", "wide", "++", "v.high", stale=True),
             _c("HEI", "wide", "+", "v.high", stale=True)]}]},
        {"name": "Space & launch", "tag": "covered",
         "primary": [], "secondary": [{"ticker": "SPCX", "note": "Launch, Starlink, Starshield"},
                                      {"ticker": "NOC", "note": "Satellites, solid rocket motors"}],
         "gaps": [], "nogap_note": "SPCX dominates launch"},
        {"name": "Public safety & security tech", "tag": "covered",
         "primary": [{"ticker": "AXON", "w": 0.7, "note": "Tasers, body cameras, evidence cloud"}],
         "secondary": [], "gaps": [], "nogap_note": "Single dominant player owned"},
        {"name": "Rail, freight & logistics", "tag": "one stock",
         "primary": [{"ticker": "UNP", "w": 1.9, "note": "Western US railroad"}],
         "secondary": [{"ticker": "AMZN", "note": "Amazon logistics & air cargo"},
                       {"ticker": "TSLA", "note": "Tesla Semi"}],
         "gaps": [{"label": "Gap: trucking & parcel", "candidates": [
             _c("ODFL", "wide", "+", "high", stale=True), _c("FDX", "narrow", "+", "low", stale=True),
             _c("EXPD", "narrow", "++", "mid", stale=True)]}]},
        {"name": "Machinery & heavy equipment",
         "primary": [{"ticker": "CAT", "w": 0.5, "note": "Construction, mining & engines"}],
         "secondary": [],
         "gaps": [{"label": "Gap: ag & industrial machinery", "candidates": [
             _c("DE", "wide", "+", "high"), _c("PH", "wide", "++", "high", stale=True),
             _c("ITW", "wide", "++", "high", stale=True)]}]},
        {"name": "Electrical equipment & grid power",
         "primary": [{"ticker": "GNRC", "w": 0.4, "note": "Backup generators: home & data center"}],
         "secondary": [{"ticker": "CAT", "note": "Gensets & Solar Turbines"}],
         "gaps": [{"label": "Gap: electrical gear & grid", "candidates": [
             _c("ETN", "wide", "++", "high"), _c("GEV", "wide", "++", "v.high", stale=True),
             _c("VRT", "narrow", "++", "v.high", stale=True)]}]},
        {"name": "Flow control, automation & robotics",
         "primary": [{"ticker": "DOV", "w": 0.9, "note": "Pumps, compressors, liquid cooling"}],
         "secondary": [{"ticker": "TSLA", "note": "Optimus humanoid robots"},
                       {"ticker": "ECL", "note": "Water treatment & cooling"}],
         "gaps": [{"label": "Gap: factory automation", "candidates": [
             _c("ROK", "wide", "+", "high", stale=True), _c("EMR", "narrow", "++", "mid", stale=True),
             _c("AME", "wide", "++", "high", stale=True)]}]},
        {"name": "Building systems & HVAC",
         "primary": [], "secondary": [{"ticker": "DOV", "note": "Commercial refrigeration, heat exchangers"}],
         "gaps": [{"label": "Gap: HVAC & building controls", "candidates": [
             _c("TT", "wide", "++", "high", stale=True), _c("CARR", "narrow", "+", "mid", stale=True),
             _c("JCI", "narrow", "+", "high", stale=True)]}]},
        {"name": "Engineering & construction",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Gap: grid & data-center builders", "candidates": [
             _c("PWR", "narrow", "++", "v.high"), _c("EME", "narrow", "++", "mid", stale=True),
             _c("FIX", "narrow", "++", "high", stale=True)]}]},
        {"name": "Business services, waste & rental",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Gap: recurring-revenue services", "candidates": [
             _c("WM", "wide", "++", "high", stale=True), _c("CTAS", "wide", "++", "v.high", stale=True),
             _c("URI", "narrow", "++", "low", stale=True)]}]},
    ],
}

HEALTHCARE = {
    "sector": "Healthcare",
    "snapshot_date": "2026-11-25",
    "note": "Health care holdings total 3.6% of the portfolio (7.0% of individual stocks).",
    "layers": [
        {"name": "Insurance & benefits",
         "primary": [{"ticker": "CVS", "w": 0.4, "note": "Aetna insurance & Caremark PBM"}],
         "secondary": [],
         "gaps": [{"label": "Gap: managed care", "candidates": [
             _c("CI", "wide", "++", "low"), _c("UNH", "wide", "+", "mid"),
             _c("ELV", "wide", "+", "low", stale=True)]}]},
        {"name": "Care delivery",
         "primary": [], "secondary": [{"ticker": "CVS", "note": "Oak Street primary care, MinuteClinic"},
                                      {"ticker": "AMZN", "note": "One Medical"}],
         "gaps": [{"label": "Gap: hospitals & providers", "candidates": [
             _c("HCA", "wide", "++", "mid"), _c("UHS", "narrow", "+", "low", stale=True),
             _c("THC", "narrow", "+", "low", stale=True)]}]},
        {"name": "Pharmacy & drug distribution",
         "primary": [], "secondary": [{"ticker": "CVS", "note": "Retail pharmacy (spin-off planned 2028)"},
                                      {"ticker": "WMT", "note": "In-store pharmacy"},
                                      {"ticker": "AMZN", "note": "Amazon Pharmacy"}],
         "gaps": [{"label": "Gap: drug wholesalers", "candidates": [
             _c("COR", "wide", "++", "mid"), _c("MCK", "wide", "++", "mid", stale=True),
             _c("CAH", "narrow", "+", "mid", stale=True)]}]},
        {"name": "Health IT, data & AI",
         "primary": [], "secondary": [{"ticker": "MSFT", "note": "Nuance / DAX clinical AI"},
                                      {"ticker": "PLTR", "note": "Hospital operations AI"},
                                      {"ticker": "NVDA", "note": "Medical imaging & drug-discovery AI"},
                                      {"ticker": "GOOG", "note": "Isomorphic Labs, Verily"}],
         "gaps": [{"label": "Gap: health software & data", "candidates": [
             _c("VEEV", "wide", "++", "high", stale=True), _c("DOCS", "narrow", "++", "high", stale=True),
             _c("TEM", "narrow", "-", "speculative", stale=True)]}]},
        {"name": "Consumer health", "tag": "covered",
         "primary": [], "secondary": [{"ticker": "KMB", "note": "Kenvue: Tylenol, Band-Aid, Listerine"},
                                      {"ticker": "AAPL", "note": "Apple Watch health features"},
                                      {"ticker": "WMT", "note": "Over-the-counter retail"}],
         "gaps": [], "nogap_note": "Covered via KMB (Kenvue) and secondary exposure"},
        {"name": "Pharmaceuticals",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Gap: no pharma held (PFE sold 11/25)", "candidates": [
             _c("LLY", "wide", "++", "high"), _c("JNJ", "wide", "++", "mid"),
             _c("ABBV", "wide", "++", "mid", stale=True)]}]},
        {"name": "Biotech", "tag": "covered",
         "primary": [{"ticker": "IBB", "w": 0.6, "note": "~243 biotech companies (ETF)"}],
         "secondary": [], "gaps": [], "nogap_note": "IBB already holds Amgen, Vertex, Gilead, Regeneron"},
        {"name": "Medical devices & robotics", "tag": "heaviest layer",
         "primary": [{"ticker": "ISRG", "w": 1.5, "note": "Robotic surgery"},
                     {"ticker": "MDT", "w": 1.0, "note": "Cardiac, neuro & surgical devices"}],
         "secondary": [],
         "gaps": [{"label": "Gap: diagnostics, diabetes & ortho", "candidates": [
             _c("ABT", "wide", "++", "mid"), _c("SYK", "wide", "++", "high"),
             _c("BSX", "wide", "+", "high")]}]},
        {"name": "Life-science tools & research services",
         "primary": [], "secondary": [{"ticker": "ECL", "note": "Life sciences cleaning & bioprocess"}],
         "gaps": [{"label": "Gap: lab tools & clinical research", "candidates": [
             _c("TMO", "wide", "++", "high"), _c("DHR", "wide", "++", "high"),
             _c("IQV", "narrow", "+", "mid")]}]},
    ],
}

ENERGY = {
    "sector": "Energy",
    "snapshot_date": "2026-11-25",
    "note": "Energy holdings total 5.2% of the portfolio (10.2% of individual stocks).",
    "layers": [
        {"name": "Integrated majors", "tag": "covered",
         "primary": [{"ticker": "CVX", "w": 0.7, "note": "Oil & gas production, refining, chemicals"},
                     {"ticker": "XOM", "w": 0.6, "note": "Oil & gas production, refining, chemicals"}],
         "secondary": [], "gaps": [], "nogap_note": "Two largest US majors owned"},
        {"name": "Exploration & production (E&P)",
         "primary": [], "secondary": [{"ticker": "XOM", "note": "Permian & Guyana production"},
                                      {"ticker": "CVX", "note": "Permian & Hess/Guyana production"}],
         "gaps": [{"label": "Optional: independent producers", "candidates": [
             _c("COP", "narrow", "++", "low"), _c("EOG", "narrow", "++", "low", stale=True),
             _c("EQT", "narrow", "+", "mid", stale=True)]}]},
        {"name": "Oilfield services & equipment",
         "primary": [], "secondary": [{"ticker": "CAT", "note": "Solar Turbines, gas compression engines"},
                                      {"ticker": "DOV", "note": "Compressors & pumps"}],
         "gaps": [{"label": "Gap: services & energy equipment", "candidates": [
             _c("BKR", "narrow", "++", "mid"), _c("SLB", "narrow", "++", "low"),
             _c("HAL", "narrow", "++", "low", stale=True)]}]},
        {"name": "Midstream pipelines & storage", "tag": "heaviest layer",
         "primary": [{"ticker": "KMI", "w": 1.7, "note": "Natural gas pipelines & storage"},
                     {"ticker": "EPD", "w": 0.7, "note": "NGL pipelines & export docks (K-1)"},
                     {"ticker": "ET", "w": 0.4, "note": "Diversified pipelines (K-1)"}],
         "secondary": [], "gaps": [], "nogap_note": "Overlap instead: three pipeline owners"},
        {"name": "LNG export", "tag": "covered",
         "primary": [{"ticker": "LNG", "w": 1.2, "note": "Largest US LNG exporter"}],
         "secondary": [{"ticker": "KMI", "note": "Feed-gas pipelines to LNG plants"},
                       {"ticker": "XOM", "note": "Golden Pass LNG"}],
         "gaps": [], "nogap_note": "Market leader owned"},
        {"name": "Refining & marketing",
         "primary": [], "secondary": [{"ticker": "XOM", "note": "Refining"},
                                      {"ticker": "CVX", "note": "Refining & retail fuel"}],
         "gaps": [{"label": "Optional: pure-play refiners", "candidates": [
             _c("MPC", "narrow", "++", "low", stale=True), _c("VLO", "narrow", "++", "low", stale=True),
             _c("PSX", "narrow", "+", "mid", stale=True)]}]},
        {"name": "Power generation & utilities",
         "primary": [], "secondary": [{"ticker": "GNRC", "note": "Gas-fired backup generators"},
                                      {"ticker": "CAT", "note": "Gas gensets for data centers"}],
         "gaps": [{"label": "Gap: power producers (same as tech map)", "candidates": [
             _c("CEG", "wide", "+", "high"), _c("VST", "narrow", "+", "mid"),
             _c("NEE", "wide", "-", "mid", stale=True)]}]},
        {"name": "Nuclear & uranium",
         "primary": [], "secondary": [],
         "gaps": [{"label": "Gap: nuclear fuel (same as tech map)", "candidates": [
             _c("CCJ", "wide", "+", "high"), _c("BWXT", "wide", "+", "high", stale=True),
             _c("LEU", "narrow", "+", "speculative", stale=True)]}]},
        {"name": "Renewables & storage",
         "primary": [], "secondary": [{"ticker": "TSLA", "note": "Megapack & Powerwall batteries"},
                                      {"ticker": "GNRC", "note": "Home batteries & solar inverters"}],
         "gaps": [{"label": "Optional: solar & renewables", "candidates": [
             _c("NEE", "wide", "-", "mid", stale=True), _c("FSLR", "narrow", "+", "low", stale=True),
             _c("ENPH", "narrow", "+", "low", stale=True)]}]},
    ],
}

# Sectors available on the Stack Maps page.
STACKS = {
    "AI / Tech":   AI_TECH,
    "Financials":  FINANCIALS,
    "Consumer":    CONSUMER,
    "Industrials": INDUSTRIALS,
    "Healthcare":  HEALTHCARE,
    "Energy":      ENERGY,
}


def all_primary_tickers(stack):
    """Every ticker that carries a primary weight in this stack."""
    return {h["ticker"] for layer in stack["layers"] for h in layer["primary"]}
