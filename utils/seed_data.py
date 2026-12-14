"""Demo dataset seeder: 1,000 diverse, realistic watch estimations across 10 brands and 100 models.

All demo records use the application's exact age and depreciation calculators
and are clearly tagged in ``source_note`` (prefixed with ``"Demo "``) so they
remain distinguishable from live user submissions (``source_note = "Entered by user"``).
Both ``USER`` ("My estimations") and ``REFERENCE`` ("Reference models") record
types are seeded across varied purchase years (2018-2026), conditions, box and
invoice availability, realistic INR prices, and multi-year estimation dates.
"""
from datetime import date, datetime, time, timedelta
import random
from typing import Dict, List, Tuple

import database as db
from utils.date_calculator import calculate_age
from utils.price_calculator import calculate_estimate

DEMO_NOTE_PREFIX = "Demo "
USER_DEMO_NOTE = "Demo user estimation (synthetic sample)"
TOTAL_DEMO_RECORDS = 1000
LEGACY_SEED_NOTE_PATTERN = "List price:%Age/condition assumed for demo."

# Brand distribution totaling 1,000 records (realistic Indian market share)
BRAND_QUOTAS: Dict[str, int] = {
    "Titan": 145,
    "Casio": 140,
    "Fastrack": 115,
    "Fossil": 110,
    "Seiko": 105,
    "Timex": 100,
    "Citizen": 90,
    "Apple": 80,
    "Tissot": 65,
    "Rado": 50,
}

# 10 brands x 10 models = 100 distinct watch models
# (brand, model_name, category, base_inr_price, earliest_release_year, price_source)
WATCH_CATALOG: List[Tuple[str, str, str, int, int, str]] = [
    # ---- Titan (10) ----
    ("Titan", "Karishma 2758YM01", "Analog", 4045, 2018, "kamalwatch.com listing"),
    ("Titan", "Karishma 2760NM01", "Analog", 3795, 2018, "kamalwatch.com listing"),
    ("Titan", "Raga 311WM05", "Analog", 10925, 2019, "kamalwatch.com listing"),
    ("Titan", "Neo Splash 1805QM04", "Analog", 6995, 2019, "titan.co.in MRP"),
    ("Titan", "Edge Ceramic 1696NC01", "Analog", 24995, 2020, "titan.co.in MRP"),
    ("Titan", "Octane 90110QM01", "Analog", 11495, 2018, "titan.co.in MRP"),
    ("Titan", "Maritime 1830KL02", "Automatic", 18995, 2021, "titan.co.in MRP"),
    ("Titan", "Grandmaster 1828QL01", "Automatic", 21995, 2020, "titan.co.in MRP"),
    ("Titan", "Smart Crest 90197AP01", "Smartwatch", 7995, 2022, "Flipkart MRP"),
    ("Titan", "Talk S 90165AP01", "Smartwatch", 9995, 2022, "titan.co.in MRP"),
    # ---- Casio (10) ----
    ("Casio", "G-Shock GA-2100-1A1", "Digital", 9195, 2019, "Flipkart MRP"),
    ("Casio", "G-Shock GA-B2100-1A1", "Digital", 11995, 2022, "kamalwatch.com listing"),
    ("Casio", "G-Shock GBM-2100A-1A2DR", "Digital", 19995, 2023, "Flipkart MRP"),
    ("Casio", "G-Shock DW-5600UE-1DR", "Digital", 5495, 2018, "casioindiashop.com MRP"),
    ("Casio", "G-Shock Mudmaster GG-B100-1A", "Digital", 24995, 2019, "casioindiashop.com MRP"),
    ("Casio", "Vintage A158WA-1DF", "Digital", 1895, 2018, "casioindiashop.com MRP"),
    ("Casio", "Vintage A168WA-1WDF", "Digital", 2895, 2018, "casioindiashop.com MRP"),
    ("Casio", "Edifice EFV-610D-1AV", "Analog", 7495, 2019, "casioindiashop.com MRP"),
    ("Casio", "Edifice EFR-S108D-1AV", "Analog", 11495, 2021, "casioindiashop.com MRP"),
    ("Casio", "Enticer MTP-1374D-1AV", "Analog", 5295, 2018, "Amazon India MRP"),
    # ---- Seiko (10) ----
    ("Seiko", "Seiko 5 SNK807", "Automatic", 15900, 2018, "bajajfinserv.in price list"),
    ("Seiko", "Seiko 5 Sports SRPD51K1", "Automatic", 30000, 2019, "bajajfinserv.in price list"),
    ("Seiko", "Seiko 5 Sports SRPE53K1", "Automatic", 25000, 2020, "seikowatches.co.in MRP"),
    ("Seiko", "Presage SRPB41J1", "Automatic", 47000, 2018, "bajajfinserv.in price list"),
    ("Seiko", "Presage SRPE43J1", "Automatic", 43000, 2020, "ethoswatches.com MRP"),
    ("Seiko", "Prospex SRPE93K1 Turtle", "Automatic", 45000, 2019, "ethoswatches.com MRP"),
    ("Seiko", "Prospex SSC813P1 Speedtimer", "Analog", 62000, 2022, "seikowatches.co.in MRP"),
    ("Seiko", "Prospex SPB143J1", "Automatic", 115000, 2020, "ethoswatches.com MRP"),
    ("Seiko", "Alpinist SPB121J1", "Automatic", 68000, 2020, "seikowatches.co.in MRP"),
    ("Seiko", "Essentials SUR307P1", "Analog", 21500, 2019, "seikowatches.co.in MRP"),
    # ---- Fossil (10) ----
    ("Fossil", "Grant FS4735", "Analog", 12995, 2018, "Flipkart MRP"),
    ("Fossil", "Grant FS4835", "Analog", 12495, 2018, "fossil.com/en-in"),
    ("Fossil", "Machine FS4656", "Analog", 11995, 2018, "fossil.com/en-in"),
    ("Fossil", "Neutra FS5384", "Analog", 10995, 2019, "fossil.com/en-in"),
    ("Fossil", "Townsman ME3098", "Automatic", 19995, 2018, "fossil.com/en-in"),
    ("Fossil", "Heritage ME3227", "Automatic", 21995, 2021, "fossil.com/en-in"),
    ("Fossil", "Minimalist FS5304", "Analog", 9995, 2018, "Amazon India MRP"),
    ("Fossil", "Bronson FS5851", "Analog", 13495, 2021, "fossil.com/en-in"),
    ("Fossil", "Gen 5 Carlyle FTW4025", "Smartwatch", 22995, 2019, "Flipkart MRP"),
    ("Fossil", "Gen 6 FTW4061", "Smartwatch", 24995, 2021, "fossil.com/en-in"),
    # ---- Timex (10) ----
    ("Timex", "Weekender TW2R42500", "Analog", 6900, 2018, "US list ~$81 converted at INR 85/USD"),
    ("Timex", "Expedition Scout TW4B04700", "Analog", 5995, 2018, "shop.timexindia.com MRP"),
    ("Timex", "Marlin Automatic TW2T22700", "Automatic", 18995, 2019, "shop.timexindia.com MRP"),
    ("Timex", "Q Timex Reissue TW2T80700", "Analog", 14995, 2020, "shop.timexindia.com MRP"),
    ("Timex", "Waterbury Classic TW2R71100", "Analog", 9495, 2018, "shop.timexindia.com MRP"),
    ("Timex", "T80 Digital TW2R79300", "Digital", 4995, 2019, "shop.timexindia.com MRP"),
    ("Timex", "Ironman Classic TW5M15900", "Digital", 4295, 2018, "Amazon India MRP"),
    ("Timex", "Command Urban TW5M28900", "Digital", 7495, 2020, "shop.timexindia.com MRP"),
    ("Timex", "Harborside Coast TW2V42000", "Analog", 8495, 2022, "shop.timexindia.com MRP"),
    ("Timex", "Easy Reader TW2R58300", "Analog", 4495, 2018, "Flipkart MRP"),
    # ---- Citizen (10) ----
    ("Citizen", "Eco-Drive BM8180-03E", "Analog", 11500, 2018, "US price ~$135 converted at INR 85/USD"),
    ("Citizen", "Eco-Drive AW1231-58E", "Analog", 16500, 2018, "citizenwatches.co.in MRP"),
    ("Citizen", "Eco-Drive CA0641-24E", "Analog", 24900, 2019, "citizenwatches.co.in MRP"),
    ("Citizen", "Promaster Diver BN0150-28E", "Analog", 29900, 2018, "citizenwatches.co.in MRP"),
    ("Citizen", "Promaster NY0040-09E", "Automatic", 34900, 2018, "citizenwatches.co.in MRP"),
    ("Citizen", "Tsuyosa NJ0150-81Z", "Automatic", 41900, 2022, "ethoswatches.com MRP"),
    ("Citizen", "Tsuyosa NJ0151-88M", "Automatic", 41900, 2022, "citizenwatches.co.in MRP"),
    ("Citizen", "Series 8 NB6010-81E", "Automatic", 89900, 2021, "ethoswatches.com MRP"),
    ("Citizen", "Nighthawk BJ7000-52E", "Analog", 32500, 2018, "citizenwatches.co.in MRP"),
    ("Citizen", "Chrono Perpetual AT4008-51E", "Analog", 49900, 2019, "citizenwatches.co.in MRP"),
    # ---- Tissot (10) ----
    ("Tissot", "PRX Quartz T137.410.11.041.00", "Analog", 36500, 2021, "tissotwatches.com/en-in MRP"),
    ("Tissot", "PRX Powermatic 80 T137.407.11.041.00", "Automatic", 69500, 2021, "ethoswatches.com MRP"),
    ("Tissot", "PRX 35mm T137.210.11.091.00", "Analog", 36500, 2022, "tissotwatches.com/en-in MRP"),
    ("Tissot", "Gentleman Powermatic 80 T127.407.11.041.00", "Automatic", 79500, 2019, "ethoswatches.com MRP"),
    ("Tissot", "Le Locle Powermatic 80 T006.407.16.033.00", "Automatic", 61500, 2018, "tissotwatches.com/en-in MRP"),
    ("Tissot", "Seastar 1000 T120.407.11.041.03", "Automatic", 76500, 2019, "ethoswatches.com MRP"),
    ("Tissot", "PR 100 Quartz T101.410.11.051.00", "Analog", 28500, 2018, "tissotwatches.com/en-in MRP"),
    ("Tissot", "Classic Dream T129.410.11.013.00", "Analog", 25500, 2020, "tissotwatches.com/en-in MRP"),
    ("Tissot", "Chrono XL T116.617.16.057.00", "Analog", 33500, 2018, "tissotwatches.com/en-in MRP"),
    ("Tissot", "Visodate Heritage T118.410.16.277.00", "Analog", 31500, 2019, "ethoswatches.com MRP"),
    # ---- Fastrack (10) ----
    ("Fastrack", "Tees 38003PP08", "Analog", 1295, 2018, "fastrack.in MRP"),
    ("Fastrack", "Bare Basics 3114PP01", "Analog", 1995, 2018, "fastrack.in MRP"),
    ("Fastrack", "Vyb 38087PP01", "Analog", 2495, 2021, "fastrack.in MRP"),
    ("Fastrack", "Stunners 3255SM02", "Analog", 3495, 2020, "Flipkart MRP"),
    ("Fastrack", "Trendies 38045PP02", "Analog", 2295, 2019, "fastrack.in MRP"),
    ("Fastrack", "Reflex Vox 38072AP01", "Smartwatch", 4995, 2021, "fastrack.in MRP"),
    ("Fastrack", "Reflex Play 38076AP01", "Smartwatch", 5995, 2022, "fastrack.in MRP"),
    ("Fastrack", "Limitless FS1 38090AP01", "Smartwatch", 3995, 2023, "Amazon India MRP"),
    ("Fastrack", "Digital Chronograph 38058PP01", "Digital", 2795, 2019, "fastrack.in MRP"),
    ("Fastrack", "Pulse Digital 38067PP03", "Digital", 3195, 2020, "Flipkart MRP"),
    # ---- Apple (10) ----
    ("Apple", "Watch Series 5 44mm", "Smartwatch", 40900, 2019, "apple.com/in MRP"),
    ("Apple", "Watch Series 6 44mm", "Smartwatch", 40900, 2020, "apple.com/in MRP"),
    ("Apple", "Watch Series 7 45mm", "Smartwatch", 41900, 2021, "apple.com/in MRP"),
    ("Apple", "Watch Series 8 45mm", "Smartwatch", 45900, 2022, "apple.com/in MRP"),
    ("Apple", "Watch Series 9 45mm", "Smartwatch", 44900, 2023, "apple.com/in MRP"),
    ("Apple", "Watch Series 10 46mm", "Smartwatch", 49900, 2024, "apple.com/in MRP"),
    ("Apple", "Watch SE 1st Gen 40mm", "Smartwatch", 29900, 2020, "apple.com/in MRP"),
    ("Apple", "Watch SE 2nd Gen 44mm", "Smartwatch", 32900, 2022, "apple.com/in MRP"),
    ("Apple", "Watch Ultra 49mm", "Smartwatch", 89900, 2022, "apple.com/in MRP"),
    ("Apple", "Watch Ultra 2 49mm", "Smartwatch", 89900, 2023, "apple.com/in MRP"),
    # ---- Rado (10) ----
    ("Rado", "Captain Cook Automatic R32505203", "Automatic", 215000, 2019, "ethoswatches.com MRP"),
    ("Rado", "DiaStar Original R12160213", "Automatic", 138000, 2018, "rado.com/en-in MRP"),
    ("Rado", "Centrix Quartz R30927103", "Analog", 115000, 2018, "rado.com/en-in MRP"),
    ("Rado", "Centrix Automatic R30019152", "Automatic", 178000, 2020, "ethoswatches.com MRP"),
    ("Rado", "Coupole Classic R22876105", "Automatic", 145000, 2019, "rado.com/en-in MRP"),
    ("Rado", "Florence Classic R48901103", "Analog", 98000, 2018, "rado.com/en-in MRP"),
    ("Rado", "HyperChrome R32259153", "Analog", 165000, 2018, "ethoswatches.com MRP"),
    ("Rado", "True Square Automatic R27078152", "Automatic", 225000, 2020, "rado.com/en-in MRP"),
    ("Rado", "True Thinline Quartz R27955152", "Analog", 152000, 2019, "rado.com/en-in MRP"),
    ("Rado", "Golden Horse R33930153", "Automatic", 192000, 2019, "ethoswatches.com MRP"),
]


def _month_windows(today: date, total_months: int = 36) -> List[Tuple[date, date]]:
    """Return chronological (month_start, month_end) pairs ending yesterday."""
    end_cap = today - timedelta(days=1)
    y, m = end_cap.year, end_cap.month
    months: List[Tuple[date, date]] = []
    for i in range(total_months):
        start = date(y, m, 1)
        if i == 0:
            end = end_cap
        else:
            next_m = date(y + (m == 12), 1 if m == 12 else m + 1, 1)
            end = next_m - timedelta(days=1)
        months.append((start, end))
        m -= 1
        if m == 0:
            y -= 1
            m = 12
    return months[::-1]


def _pick_condition(rng: random.Random, age_years: float) -> str:
    if age_years < 1.5:
        weights = [0.46, 0.36, 0.13, 0.05]
    elif age_years < 3.5:
        weights = [0.26, 0.41, 0.23, 0.10]
    elif age_years < 6.0:
        weights = [0.14, 0.34, 0.34, 0.18]
    else:
        weights = [0.07, 0.23, 0.40, 0.30]
    return rng.choices(["Excellent", "Good", "Fair", "Poor"], weights=weights, k=1)[0]


def _vary_inr_price(rng: random.Random, base_price: int, record_source: str) -> float:
    """Apply realistic Indian retail/MRP variance around the base model price."""
    if record_source == "REFERENCE" and rng.random() < 0.35:
        return float(base_price)
    factor = rng.uniform(0.90, 1.10)
    raw = base_price * factor
    step = 50 if base_price < 5000 else (100 if base_price < 40000 else 500)
    varied = int(round(raw / step) * step)
    if base_price % 100 == 95 and rng.random() < 0.4:
        varied = max(500, varied - 5)
    return float(max(500, varied))


def _build_demo_records(brands: Dict[str, dict], today: date) -> List[dict]:
    """Generate 1,000 deterministic, non-duplicate demo estimation records."""
    rng = random.Random(20261213)
    by_brand: Dict[str, List[Tuple[str, str, str, int, int, str]]] = {}
    for entry in WATCH_CATALOG:
        by_brand.setdefault(entry[0], []).append(entry)

    # Expand model list per brand: guarantee >=4 occurrences of every model, then weighted fill
    model_slots: List[Tuple[str, str, str, int, int, str]] = []
    for brand_name, quota in BRAND_QUOTAS.items():
        models = by_brand[brand_name]
        chosen = []
        base_each = max(4, quota // (2 * len(models)))
        for m in models:
            chosen.extend([m] * base_each)
        weights = [rng.uniform(0.7, 1.5) for _ in models]
        while len(chosen) < quota:
            chosen.append(rng.choices(models, weights=weights, k=1)[0])
        model_slots.extend(chosen)

    rng.shuffle(model_slots)
    assert len(model_slots) == TOTAL_DEMO_RECORDS

    # 600 USER ("My estimations") + 400 REFERENCE ("Reference models")
    sources = ["USER"] * 600 + ["REFERENCE"] * 400
    rng.shuffle(sources)

    windows = _month_windows(today, total_months=36)
    # Gentle upward activity trend across the 36 months (every month gets multiple records)
    month_weights = [1.0 + 0.045 * idx for idx in range(len(windows))]

    seen_records = set()
    seen_timestamps = set()
    records: List[dict] = []

    for (brand_name, model_name, category, base_price, min_year, src), record_source in zip(model_slots, sources):
        brand_info = brands[brand_name]
        brand_factor = float(brand_info["brand_factor"])
        earliest_possible = date(max(2018, min_year), 1, 1)

        # Eligible estimation months where est_end >= earliest_possible + 7 days
        eligible = [
            (idx, w) for idx, w in enumerate(windows)
            if w[1] >= earliest_possible + timedelta(days=7)
        ]
        elig_windows = [w for _, w in eligible]
        elig_weights = [month_weights[idx] for idx, _ in eligible]

        for attempt in range(200):
            m_start, m_end = rng.choices(elig_windows, weights=elig_weights, k=1)[0]
            low_est = max(m_start, earliest_possible + timedelta(days=7))
            span_est = (m_end - low_est).days
            est_date = low_est + timedelta(days=rng.randint(0, max(0, span_est)))

            # Purchase date between earliest_possible and est_date (inclusive of multi-year span)
            max_pdate = est_date - timedelta(days=rng.randint(7, 45))
            if max_pdate < earliest_possible:
                max_pdate = est_date
            p_span = (max_pdate - earliest_possible).days
            purchase_date = earliest_possible + timedelta(days=rng.randint(0, max(0, p_span)))

            age = calculate_age(purchase_date, est_date)
            condition = _pick_condition(rng, age["decimal_years"])

            tier_bonus = 0.14 if brand_info["tier"] == "Premium" else (0.04 if brand_info["tier"] == "Mid-range" else -0.05)
            age_penalty = min(0.35, age["decimal_years"] * 0.05)
            has_box = rng.random() < max(0.20, min(0.90, 0.72 + tier_bonus - age_penalty))
            has_invoice = rng.random() < max(0.15, min(0.88, 0.65 + tier_bonus - age_penalty))
            price = _vary_inr_price(rng, base_price, record_source)

            dedup_key = (brand_name, model_name, purchase_date, price, condition, has_box, has_invoice)
            if dedup_key in seen_records:
                continue

            # Unique timestamp within est_date
            sec_offset = rng.randint(8 * 3600 + 1800, 22 * 3600 + 1800)
            created_at = datetime.combine(est_date, time(0, 0, 0)) + timedelta(seconds=sec_offset)
            while created_at in seen_timestamps:
                created_at += timedelta(seconds=1)

            seen_records.add(dedup_key)
            seen_timestamps.add(created_at)

            res = calculate_estimate(
                price, age["decimal_years"], brand_factor, category, condition, has_box, has_invoice
            )
            note = (
                f"{DEMO_NOTE_PREFIX}reference model | List price: {src}"
                if record_source == "REFERENCE"
                else USER_DEMO_NOTE
            )
            records.append({
                "user_id": None,
                "brand_id": brand_info["id"],
                "model_name": model_name,
                "category": category,
                "condition": condition,
                "purchase_price": price,
                "purchase_date": purchase_date,
                "age_days": age["total_days"],
                "age_years": round(age["decimal_years"], 2),
                "has_box": has_box,
                "has_invoice": has_invoice,
                "depreciation_pct": res["depreciation_pct"],
                "estimated_price": res["estimated_price"],
                "value_difference": res["value_difference"],
                "image_path": None,
                "record_source": record_source,
                "source_note": note[:255],
                "created_at": created_at,
            })
            break
        else:
            raise RuntimeError(f"Could not generate unique demo record for {brand_name} {model_name}")

    return records


def seed_reference_data() -> int:
    """Insert 1,000 demo records once (idempotent). Returns number of rows inserted."""
    if db.query("SELECT id FROM watch_estimations WHERE source_note LIKE %s LIMIT 1", (f"{DEMO_NOTE_PREFIX}%",)):
        return 0

    db.ensure_default_brands()
    brands = {b["name"]: b for b in db.list_brands(active_only=False)}

    # Cleanly replace legacy 13-record reference seed without touching live user submissions
    db.execute(
        "DELETE FROM watch_estimations WHERE record_source = 'REFERENCE' AND source_note LIKE %s",
        (LEGACY_SEED_NOTE_PATTERN,),
    )

    records = _build_demo_records(brands, date.today())
    return db.insert_estimations_bulk(records)
