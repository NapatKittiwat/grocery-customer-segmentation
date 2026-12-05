"""
Mock data generator: Sabai Grocer (a fictional Thai supermarket chain)

Period covered: 2025-12-01 to 2026-11-30 (365 days), local time Asia/Bangkok.
Everything here is synthetic. No real company, person or brand is represented.

Run:  python generate.py            -> writes CSVs to ./data
The seed is fixed, so every run produces the same files.
"""
from __future__ import annotations

import os
import numpy as np
import pandas as pd

SEED = 42
rng = np.random.default_rng(SEED)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(OUT, exist_ok=True)

START = pd.Timestamp("2025-12-01")
N_DAYS = 365
DATES = pd.date_range(START, periods=N_DAYS, freq="D")
N_MEMBERS = 4000
NONMEMBER_SHARE = 0.12  # share of all baskets made without a member card

# ---------------------------------------------------------------------------
# 1. Stores
# ---------------------------------------------------------------------------
stores = pd.DataFrame(
    [
        ("S01", "Sabai Grocer Ladprao", "Bangkok", "hypermarket", "2015-03-01"),
        ("S02", "Sabai Grocer Bang Na", "Bangkok", "hypermarket", "2016-07-15"),
        ("S03", "Sabai Grocer Ari", "Bangkok", "supermarket", "2017-11-01"),
        ("S04", "Sabai Grocer Thonglor", "Bangkok", "supermarket", "2018-05-20"),
        ("S05", "Sabai Express Silom", "Bangkok", "mini", "2019-02-01"),
        ("S06", "Sabai Express Victory Monument", "Bangkok", "mini", "2020-09-10"),
        ("S07", "Sabai Grocer Nonthaburi", "Bangkok Metro", "hypermarket", "2016-01-10"),
        ("S08", "Sabai Express Rangsit", "Bangkok Metro", "mini", "2021-06-01"),
        ("S09", "Sabai Grocer Chiang Mai", "North", "supermarket", "2018-10-01"),
        ("S10", "Sabai Grocer Khon Kaen", "Northeast", "hypermarket", "2019-04-01"),
        ("S11", "Sabai Grocer Pattaya", "East", "supermarket", "2020-01-15"),
        ("S12", "Sabai Grocer Phuket", "South", "supermarket", "2021-12-01"),
        ("S99", "Sabai Online", "Online", "online", "2020-04-01"),
    ],
    columns=["store_id", "store_name", "region", "store_format", "open_date"],
)
PHYSICAL = stores.loc[stores.store_format != "online", "store_id"].to_numpy()
FORMAT_OF = dict(zip(stores.store_id, stores.store_format))

# ---------------------------------------------------------------------------
# 2. Products
# ---------------------------------------------------------------------------
DEPTS = [
    "Fresh Produce", "Meat & Seafood", "Dairy & Eggs", "Bakery", "Rice & Dry Goods",
    "Snacks", "Beverages", "Alcohol", "Frozen", "Ready Meals", "Household",
    "Personal Care", "Baby", "Pet",
]
CATALOG = {
    "Fresh Produce": [("Hom bananas (bunch)", 45), ("Nam Dok Mai mango 1kg", 89), ("Morning glory 250g", 15),
                      ("Chinese kale 300g", 22), ("Tomatoes 500g", 35), ("Cucumbers 500g", 25), ("Shallots 250g", 30),
                      ("Garlic 250g", 35), ("Bird's eye chilies 100g", 20), ("Limes 500g", 40), ("Papaya 1kg", 35),
                      ("Watermelon (whole)", 79), ("Mixed salad 200g", 55), ("Imported apples 1kg", 149), ("Avocado 2pc", 129)],
    "Meat & Seafood": [("Pork belly 500g", 115), ("Minced pork 500g", 85), ("Chicken breast 1kg", 109),
                       ("Chicken thigh 1kg", 99), ("Chicken wings 1kg", 119), ("Imported beef sirloin 300g", 459),
                       ("White shrimp 500g", 189), ("Sea bass (whole)", 159), ("Squid 500g", 145),
                       ("Salmon fillet 200g", 249), ("Pork sausages 500g", 89), ("Crab sticks 250g", 59)],
    "Dairy & Eggs": [("Eggs 10pc", 52), ("Fresh milk 1L", 49), ("UHT milk 180ml x6", 64), ("Yogurt cup 135g", 17),
                     ("Drinking yogurt 4-pack", 42), ("Butter 200g", 115), ("Cheese slices 10pc", 89),
                     ("Imported cheddar 200g", 229), ("Soy milk 1L", 39)],
    "Bakery": [("White bread loaf", 42), ("Wholewheat bread loaf", 55), ("Croissant 2pc", 59), ("Sweet buns 4pc", 35),
               ("Cake slice", 65), ("Sourdough loaf", 145)],
    "Rice & Dry Goods": [("Jasmine rice 5kg", 225), ("Jasmine rice 1kg", 52), ("Brown rice 2kg", 119),
                         ("Fish sauce 700ml", 39), ("Oyster sauce 600ml", 55), ("Soy sauce 700ml", 45), ("Sugar 1kg", 28),
                         ("Palm oil 1L", 55), ("Instant noodles 5-pack", 35), ("Instant noodles (single)", 7),
                         ("Rice noodles 400g", 29), ("Canned tuna 165g", 39), ("Coconut milk 400ml", 32),
                         ("Green curry paste 100g", 25), ("Extra virgin olive oil 500ml", 299)],
    "Snacks": [("Potato chips 75g", 35), ("Prawn crackers 60g", 22), ("Seaweed snack 36g", 30), ("Chocolate bar 40g", 35),
               ("Biscuits 150g", 29), ("Dried mango 100g", 69), ("Mixed nuts 150g", 119), ("Wafer 100g", 25)],
    "Beverages": [("Drinking water 600ml x6", 39), ("Drinking water 1.5L", 14), ("Cola 1.25L", 32),
                  ("Green tea bottle 500ml", 20), ("Energy drink 150ml", 12), ("Orange juice 1L", 79),
                  ("3-in-1 coffee 27-pack", 129), ("Ground coffee 250g", 245), ("Canned coffee 180ml", 17),
                  ("Soda water 325ml", 10)],
    "Alcohol": [("Lager beer can 6-pack", 249), ("Lager beer bottle 620ml", 62), ("Imported craft beer 330ml", 119),
                ("Red wine 750ml", 459), ("White wine 750ml", 429), ("Thai whisky 700ml", 289),
                ("Imported whisky 700ml", 1290)],
    "Frozen": [("Frozen dumplings 500g", 99), ("Frozen fries 1kg", 89), ("Ice cream tub 1L", 159), ("Frozen pizza", 149),
               ("Frozen shrimp 500g", 169), ("Frozen mixed vegetables 500g", 59)],
    "Ready Meals": [("Rice box meal", 49), ("Sandwich", 39), ("Onigiri", 25), ("Salad bowl", 79), ("Sushi pack", 129),
                    ("Fried chicken pack", 69), ("Som tam pack", 45), ("Fruit cup", 30)],
    "Household": [("Laundry detergent 2.5kg", 189), ("Fabric softener 1.3L", 89), ("Dishwashing liquid 550ml", 35),
                  ("Toilet paper 6-roll", 89), ("Facial tissue box", 35), ("Trash bags 30pc", 45),
                  ("Floor cleaner 1L", 59), ("Insect spray 600ml", 119)],
    "Personal Care": [("Shampoo 400ml", 149), ("Body wash 500ml", 129), ("Toothpaste 160g", 65), ("Toothbrush 2-pack", 59),
                      ("Deodorant roll-on", 79), ("Facial cleanser 100g", 139), ("Sunscreen 50ml", 299),
                      ("Sanitary pads 16pc", 59)],
    "Baby": [("Diapers M 56pc", 459), ("Diapers L 48pc", 459), ("Baby wipes 80pc", 69), ("Infant formula 600g", 529),
             ("Baby food jar 120g", 45), ("Baby lotion 200ml", 129)],
    "Pet": [("Dry dog food 3kg", 389), ("Dry cat food 1.2kg", 229), ("Wet cat food pouch", 18), ("Cat litter 10L", 159)],
}
BRANDS = {
    "Fresh Produce": ["Farm Fresh", "Doi Valley"], "Meat & Seafood": ["Golden Farm", "Andaman Catch"],
    "Dairy & Eggs": ["Meadow Cow", "Sunrise Dairy"], "Bakery": ["Oven House", "Daily Crust"],
    "Rice & Dry Goods": ["Royal Grain", "Mae Krua", "Thai Kitchen Co"], "Snacks": ["Crunchie", "Happy Bite", "Nutty Co"],
    "Beverages": ["Clear Spring", "Fizzup", "Bean Brew"], "Alcohol": ["Chang Wave", "Vineyard Select", "Highland Malt"],
    "Frozen": ["Frosty", "Quick Chef"], "Ready Meals": ["Sabai Kitchen"], "Household": ["Sparkle", "CleanPro"],
    "Personal Care": ["Fresh Me", "Silky", "Bright Smile"], "Baby": ["Little One", "Baby Soft"],
    "Pet": ["Happy Paws", "Purr Plus"],
}
PRIVATE_LABEL = "Sabai Basics"

rows = []
pid = 1
for dept in DEPTS:
    for item, base in CATALOG[dept]:
        brands = list(rng.choice(BRANDS[dept], size=min(len(BRANDS[dept]), rng.integers(1, 3)), replace=False))
        # Private label exists for staples, not for imported or premium items.
        if base < 300 and dept not in ("Ready Meals", "Alcohol") and rng.random() < 0.6:
            brands.append(PRIVATE_LABEL)
        for b in brands:
            mult = 0.75 if b == PRIVATE_LABEL else rng.uniform(0.95, 1.25)
            price = max(5.0, round(base * mult))
            rows.append((f"P{pid:04d}", f"{b} {item}", dept, b, b == PRIVATE_LABEL, float(price)))
            pid += 1
products = pd.DataFrame(rows, columns=["product_id", "product_name", "department", "brand", "is_private_label",
                                       "list_price"])
products["popularity"] = rng.lognormal(0, 0.8, len(products))
N_PROD = len(products)
PROD_DEPT_IDX = products.department.map({d: i for i, d in enumerate(DEPTS)}).to_numpy()
PRICE = products.list_price.to_numpy()

# ---------------------------------------------------------------------------
# 3. Personas (hidden: they are NOT written to the customer table)
# ---------------------------------------------------------------------------
#                 share  trips/mo  items  online  promo  churn  weekend  redeem_p  lift
PERSONAS = {
    "family_stockup": dict(share=.18, trips=3.0, items=16, online=.12, promo=.15, churn=.08, weekend=1.9, redeem=.45, lift=1.05),
    "daily_topup":    dict(share=.24, trips=9.0, items=2.6, online=.02, promo=.08, churn=.10, weekend=0.8, redeem=.20, lift=1.03),
    "premium_foodie": dict(share=.09, trips=5.0, items=9, online=.25, promo=.05, churn=.05, weekend=1.3, redeem=.50, lift=1.00),
    "deal_hunter":    dict(share=.17, trips=4.5, items=8, online=.05, promo=.45, churn=.12, weekend=1.2, redeem=.70, lift=1.40),
    "occasional":     dict(share=.20, trips=1.2, items=5, online=.05, promo=.12, churn=.50, weekend=1.2, redeem=.30, lift=1.20),
    "new_joiner":     dict(share=.12, trips=4.0, items=7, online=.08, promo=.15, churn=.20, weekend=1.2, redeem=.35, lift=1.15),
}
PNAMES = list(PERSONAS)
DEPT_W = {  # weights across DEPTS in the order above
    "family_stockup": [14, 12, 10, 5, 14, 8, 9, 2, 5, 2, 8, 5, 5, 1],
    "daily_topup":    [4, 2, 7, 6, 4, 15, 24, 3, 3, 28, 1, 2, 0.2, 1],
    "premium_foodie": [15, 16, 10, 6, 6, 4, 8, 12, 4, 6, 4, 6, 1, 2],
    "deal_hunter":    [10, 9, 8, 4, 16, 10, 12, 3, 6, 4, 10, 7, 2, 2],
    "occasional":     [8, 7, 8, 6, 10, 10, 14, 5, 5, 10, 6, 6, 1, 4],
    "new_joiner":     [9, 8, 9, 6, 9, 10, 13, 4, 5, 10, 6, 6, 2, 3],
    "nonmember":      [5, 4, 7, 5, 6, 13, 20, 6, 3, 22, 3, 3, 1, 2],
}


def product_probs(key: str) -> np.ndarray:
    w_dept = np.array(DEPT_W[key], dtype=float)
    w_dept = w_dept / w_dept.sum()
    w = products.popularity.to_numpy().copy()
    if key == "premium_foodie":
        w *= PRICE ** 0.7
        w *= np.where(products.is_private_label, 0.3, 1.0)
    elif key == "deal_hunter":
        w *= PRICE ** -0.4
        w *= np.where(products.is_private_label, 2.5, 1.0)
    # normalise within each department, then scale by the department weight
    p = np.zeros(N_PROD)
    for d in range(len(DEPTS)):
        m = PROD_DEPT_IDX == d
        p[m] = w[m] / w[m].sum() * w_dept[d]
    return p / p.sum()


PROD_P = {k: product_probs(k) for k in DEPT_W}

# ---------------------------------------------------------------------------
# 4. Customers
# ---------------------------------------------------------------------------
persona_idx = rng.choice(len(PNAMES), size=N_MEMBERS, p=[PERSONAS[p]["share"] for p in PNAMES])
persona = np.array(PNAMES)[persona_idx]

signup = np.empty(N_MEMBERS, dtype="datetime64[D]")
old = persona != "new_joiner"
span = (pd.Timestamp("2025-11-30") - pd.Timestamp("2019-01-01")).days
signup[old] = (np.datetime64("2019-01-01") + rng.integers(0, span, old.sum()).astype("timedelta64[D]"))
signup[~old] = (np.datetime64("2025-12-01") + rng.integers(0, 330, (~old).sum()).astype("timedelta64[D]"))

# demographics correlated with persona
age_mu = {"family_stockup": 40, "daily_topup": 29, "premium_foodie": 42, "deal_hunter": 47, "occasional": 38, "new_joiner": 33}
birth_year = np.array([2026 - int(np.clip(rng.normal(age_mu[p], 8), 18, 80)) for p in persona])
gender = rng.choice(["F", "M", "Other"], N_MEMBERS, p=[.58, .40, .02])
has_kids = np.array([rng.random() < {"family_stockup": .85, "premium_foodie": .35, "deal_hunter": .4}.get(p, .2) for p in persona])
hh = np.where(has_kids, rng.integers(3, 6, N_MEMBERS), rng.integers(1, 3, N_MEMBERS))
inc_p = {"premium_foodie": [.02, .10, .38, .50], "family_stockup": [.10, .40, .38, .12], "deal_hunter": [.35, .45, .17, .03]}
income = np.array([rng.choice(["<15k", "15-30k", "30-60k", "60k+"], p=inc_p.get(p, [.2, .45, .27, .08])) for p in persona])


def pick_home(p):
    fmt_w = {"daily_topup": {"mini": 6, "supermarket": 3, "hypermarket": 1},
             "family_stockup": {"mini": .5, "supermarket": 3, "hypermarket": 6}}.get(p, {"mini": 2, "supermarket": 4, "hypermarket": 4})
    w = np.array([fmt_w[FORMAT_OF[s]] for s in PHYSICAL], dtype=float)
    # Bangkok stores are bigger: more members
    w *= np.array([2.0 if s in ("S01", "S02", "S03", "S04", "S05", "S06") else 1.0 for s in PHYSICAL])
    return rng.choice(PHYSICAL, p=w / w.sum())


home = np.array([pick_home(p) for p in persona])
cust_ids = np.array([f"C{i:05d}" for i in range(1, N_MEMBERS + 1)])

# churn: customer stops shopping after a random day
churn_day = np.full(N_MEMBERS, N_DAYS + 1)
for i, p in enumerate(persona):
    if rng.random() < PERSONAS[p]["churn"]:
        churn_day[i] = rng.integers(30, N_DAYS)
signup_day = np.array([(pd.Timestamp(s) - START).days for s in signup])

# ---------------------------------------------------------------------------
# 5. Daily visit rates (customer x day)
# ---------------------------------------------------------------------------
dow = DATES.dayofweek.to_numpy()
dom = DATES.day.to_numpy()
month = DATES.month.to_numpy()
season = np.array([{12: 1.15, 1: 1.0, 2: .95, 3: 1.0, 4: 1.05, 5: .95, 6: .95, 7: 1.0, 8: 1.0, 9: .95, 10: 1.0, 11: 1.05}[m]
                   for m in month])
season[(month == 4) & (dom >= 9) & (dom <= 12)] *= 1.4   # stock-up before Songkran
season[(month == 4) & (dom >= 13) & (dom <= 15)] *= 0.55  # Songkran holiday: people travel
season[(month == 12) & (dom >= 26)] *= 1.25               # New Year
payday = np.where((dom >= 25) | (dom <= 2), 1.2, np.where((dom >= 15) & (dom <= 20), 0.9, 1.0))

day_rate = np.zeros((N_MEMBERS, N_DAYS))
for k, p in enumerate(PNAMES):
    m = persona == p
    wk = np.where(dow >= 5, PERSONAS[p]["weekend"], 1.0)
    wk = wk / wk.mean()
    base = PERSONAS[p]["trips"] / 30.4
    indiv = rng.lognormal(0, 0.35, m.sum())[:, None]  # individual variation
    day_rate[m] = base * indiv * (season * payday * wk)[None, :]
days = np.arange(N_DAYS)[None, :]
ramp = np.clip((days - signup_day[:, None]) / 45.0, 0, 1)  # new members ramp up over ~6 weeks
ramp[old] = 1.0
active = (days >= signup_day[:, None]) & (days < churn_day[:, None])
after_churn = days >= churn_day[:, None]
rate = day_rate * ramp * active + day_rate * 0.02 * after_churn  # a churned customer very rarely comes back


def draw_baskets(rate_matrix, cust_index):
    counts = rng.poisson(rate_matrix)
    ci, di = np.nonzero(counts)
    reps = counts[ci, di]
    return pd.DataFrame({"cust": np.repeat(cust_index[ci], reps), "day": np.repeat(di, reps)})


baskets = draw_baskets(rate, np.arange(N_MEMBERS))
baskets["source"] = "baseline"

# ---------------------------------------------------------------------------
# 6. Basket items
# ---------------------------------------------------------------------------
INFL = rng.random(N_PROD) < 0.4  # 40% of products get a 3-6% price rise from June 2026
INFL_PCT = rng.uniform(0.03, 0.06, N_PROD)
INFL_DAY = (pd.Timestamp("2026-06-01") - START).days


def make_items(b: pd.DataFrame) -> pd.DataFrame:
    """b needs columns: bid, key (persona or 'nonmember'), day"""
    out = []
    for key, g in b.groupby("key"):
        mean_items = PERSONAS[key]["items"] if key in PERSONAS else 4
        lam = rng.gamma(3, (mean_items - 1) / 3, len(g))
        n = 1 + rng.poisson(lam)
        bid = np.repeat(g.bid.to_numpy(), n)
        day = np.repeat(g.day.to_numpy(), n)
        prod = rng.choice(N_PROD, size=n.sum(), p=PROD_P[key])
        promo_rate = PERSONAS[key]["promo"] if key in PERSONAS else 0.10
        out.append(pd.DataFrame({"bid": bid, "day": day, "prod": prod, "key": key, "promo_rate": promo_rate}))
    it = pd.concat(out, ignore_index=True)
    # same product twice in a basket -> one line with a higher quantity
    it = it.groupby(["bid", "prod"], as_index=False).agg(day=("day", "first"), key=("key", "first"),
                                                         promo_rate=("promo_rate", "first"), quantity=("day", "size"))
    extra = rng.random(len(it)) < np.where(it.key == "family_stockup", 0.25, 0.10)
    it.loc[extra, "quantity"] += rng.integers(1, 3, extra.sum())
    price = PRICE[it["prod"]] * np.where(INFL[it["prod"]] & (it.day >= INFL_DAY), 1 + INFL_PCT[it["prod"]], 1.0)
    it["unit_price"] = np.round(price, 2)
    on_promo = rng.random(len(it)) < it.promo_rate
    pct = rng.choice([.10, .15, .20, .25, .30], len(it))
    it["discount_amount"] = np.where(on_promo, np.round(it.unit_price * it.quantity * pct, 2), 0.0)
    it["line_amount"] = np.round(it.unit_price * it.quantity - it.discount_amount, 2)
    return it.drop(columns=["promo_rate", "key"])


baskets["bid"] = np.arange(len(baskets))
baskets["key"] = persona[baskets.cust]
items = make_items(baskets)
next_bid = len(baskets)

# ---------------------------------------------------------------------------
# 7. Campaigns (processed in date order; targeting uses history up to the start date)
# ---------------------------------------------------------------------------
CAMPAIGNS = [
    # id, name, start, end, targeting, holdout share
    ("CMP01", "New Year Mega Coupon", "2025-12-26", "2026-01-10", "top_spenders", 0.0),
    ("CMP02", "Songkran Family Pack", "2026-04-01", "2026-04-20", "families", 0.0),
    ("CMP03", "We Miss You", "2026-05-15", "2026-06-15", "lapsed", 0.0),
    ("CMP04", "Mid-year Deal Days", "2026-06-20", "2026-07-05", "random_members", 0.50),
    ("CMP05", "Fresh Week", "2026-08-01", "2026-08-14", "top_spenders", 0.25),
    ("CMP06", "We Miss You 2", "2026-09-01", "2026-09-30", "lapsed", 0.25),
    ("CMP07", "Payday Bonus", "2026-10-25", "2026-11-05", "all_members", 0.0),
    ("CMP08", "Year-end Early Bird", "2026-11-15", "2026-11-30", "top_spenders", 0.25),
]
COUPON_DEFS = {
    "CMP01": [("amount", 50, 500, None), ("amount", 150, 1500, None)],
    "CMP02": [("percent", 10, 800, "Baby"), ("amount", 100, 1000, None)],
    "CMP03": [("amount", 80, 300, None)],
    "CMP04": [("percent", 15, 400, "Rice & Dry Goods"), ("amount", 60, 600, None)],
    "CMP05": [("percent", 20, 300, "Fresh Produce"), ("percent", 15, 500, "Meat & Seafood")],
    "CMP06": [("amount", 100, 300, None)],
    "CMP07": [("amount", 40, 400, None)],
    "CMP08": [("amount", 100, 1000, None), ("amount", 300, 2500, None)],
}
campaigns = pd.DataFrame([(c[0], c[1], c[2], c[3], c[4], c[5] > 0) for c in CAMPAIGNS],
                         columns=["campaign_id", "campaign_name", "start_date", "end_date", "targeting_rule",
                                  "has_control_group"])
coupons = []
for cid, defs in COUPON_DEFS.items():
    for j, (dtype, val, min_spend, dept) in enumerate(defs, 1):
        desc = (f"{val}% off" if dtype == "percent" else f"{val} THB off") + \
               (f" {dept}" if dept else "") + f" when you spend {min_spend} THB"
        coupons.append((f"{cid}-{j}", cid, dtype, val, min_spend, dept, desc))
coupons = pd.DataFrame(coupons, columns=["coupon_id", "campaign_id", "discount_type", "discount_value", "min_spend",
                                         "department", "description"])

members_rows = []
spend_by_bid = items.groupby("bid").line_amount.sum()

for cid, name, s, e, rule, hold in CAMPAIGNS:
    s_day = (pd.Timestamp(s) - START).days
    e_day = (pd.Timestamp(e) - START).days
    eligible = signup_day < s_day
    hist = baskets[baskets.day < s_day]
    if rule == "top_spenders":
        h = hist[hist.day >= s_day - 90]
        sp = pd.Series(spend_by_bid.reindex(h.bid).to_numpy(), index=h.cust.to_numpy()).groupby(level=0).sum()
        sp = sp[eligible[sp.index]]
        targets = sp.sort_values(ascending=False).index[: int(len(sp) * 0.30)].to_numpy()
    elif rule == "families":
        targets = np.nonzero(eligible & has_kids)[0]
    elif rule == "lapsed":
        last = hist.groupby("cust").day.max()
        targets = last[(s_day - last >= 45)].index.to_numpy()
        targets = targets[eligible[targets]]
    elif rule == "random_members":
        pool = np.nonzero(eligible)[0]
        targets = rng.choice(pool, size=int(len(pool) * 0.5), replace=False)
    else:  # all_members
        targets = np.nonzero(eligible)[0]
    targets = np.sort(targets)
    is_ctrl = rng.random(len(targets)) < hold
    for c, ctrl in zip(targets, is_ctrl):
        members_rows.append((cid, cust_ids[c], "control" if ctrl else "treatment"))
    treated = targets[~is_ctrl]

    # incremental visits for treated customers
    win = slice(s_day, e_day + 1)
    lift = np.array([PERSONAS[persona[c]]["lift"] for c in treated])
    r = rate[treated, win] * (lift - 1)[:, None]
    # win-back offers can bring a churned customer back for a while
    if rule == "lapsed":
        react_p = np.where(persona[treated] == "occasional", 0.15, 0.08)
        react = (rng.random(len(treated)) < react_p) & (churn_day[treated] <= s_day)
        stay = min(e_day + 60, N_DAYS - 1)
        r_full = np.zeros((len(treated), stay - s_day + 1))
        r_full[:, : e_day - s_day + 1] = r
        r_full[react] += day_rate[treated[react], s_day: stay + 1] * 0.8
        r = r_full
    extra = draw_baskets(r, treated)
    extra["day"] += s_day
    if len(extra):
        extra["source"] = cid
        extra["bid"] = np.arange(next_bid, next_bid + len(extra))
        extra["key"] = persona[extra.cust]
        next_bid += len(extra)
        new_items = make_items(extra)
        baskets = pd.concat([baskets, extra], ignore_index=True)
        items = pd.concat([items, new_items], ignore_index=True)
        spend_by_bid = items.groupby("bid").line_amount.sum()

campaign_members = pd.DataFrame(members_rows, columns=["campaign_id", "customer_id", "assigned_group"])

# ---------------------------------------------------------------------------
# 8. Non-member baskets
# ---------------------------------------------------------------------------
n_non = int(len(baskets) * NONMEMBER_SHARE / (1 - NONMEMBER_SHARE))
w_day = season * payday
nm = pd.DataFrame({"cust": -1, "day": rng.choice(N_DAYS, n_non, p=w_day / w_day.sum())})
nm["source"] = "nonmember"
nm["bid"] = np.arange(next_bid, next_bid + n_non)
nm["key"] = "nonmember"
next_bid += n_non
items = pd.concat([items, make_items(nm)], ignore_index=True)
baskets = pd.concat([baskets, nm], ignore_index=True)

# ---------------------------------------------------------------------------
# 9. Basket attributes: store, channel, time, payment
# ---------------------------------------------------------------------------
B = len(baskets)
key = baskets.key.to_numpy()
online_p = np.array([PERSONAS[k]["online"] if k in PERSONAS else 0.0 for k in key])
online = rng.random(B) < online_p
cust = baskets.cust.to_numpy()
home_of = np.where(cust >= 0, home[np.clip(cust, 0, None)], "")
use_home = (cust >= 0) & (rng.random(B) < 0.85)
store = np.where(use_home, home_of, rng.choice(PHYSICAL, B))
store = np.where(online, "S99", store)

HOUR_MIX = {
    "daily_topup": [(.3, 8, 1), (.2, 12.5, 1), (.5, 18.5, 1.5)],
    "family_stockup": [(.5, 11, 2), (.5, 16, 2)],
    "premium_foodie": [(.4, 11, 2), (.6, 18, 2)],
    "deal_hunter": [(.5, 10, 2), (.5, 15, 2.5)],
}
DEFAULT_MIX = [(.5, 12, 3), (.5, 18, 2)]
hour = np.zeros(B)
for k in np.unique(key):
    m = key == k
    mix = HOUR_MIX.get(k, DEFAULT_MIX)
    comp = rng.choice(len(mix), m.sum(), p=[c[0] for c in mix])
    mu = np.array([c[1] for c in mix])[comp]
    sd = np.array([c[2] for c in mix])[comp]
    hour[m] = rng.normal(mu, sd)
hour = np.where(online, rng.uniform(0, 24, B), np.clip(hour, 6.0, 22.99))
secs = (hour * 3600).astype(int)
ts = START + pd.to_timedelta(baskets.day.to_numpy(), unit="D") + pd.to_timedelta(secs, unit="s")

pay_p = {"premium_foodie": [.05, .60, .15, .20], "daily_topup": [.20, .10, .40, .30],
         "deal_hunter": [.45, .20, .25, .10], "nonmember": [.45, .15, .30, .10]}
payment = np.empty(B, dtype=object)
for k in np.unique(key):
    m = key == k
    payment[m] = rng.choice(["cash", "credit_card", "promptpay_qr", "e_wallet"], m.sum(), p=pay_p.get(k, [.30, .30, .25, .15]))
payment[online] = rng.choice(["credit_card", "promptpay_qr", "e_wallet"], online.sum(), p=[.55, .30, .15])

baskets["store_id"] = store
baskets["channel"] = np.where(online, "online", "in_store")
baskets["ts"] = ts
baskets["payment_method"] = payment
baskets["customer_id"] = np.where(cust >= 0, cust_ids[np.clip(cust, 0, None)], None)

# chronological transaction ids
baskets = baskets.sort_values(["ts", "bid"]).reset_index(drop=True)
baskets["transaction_id"] = np.arange(1_000_001, 1_000_001 + B)
bid2tid = dict(zip(baskets.bid, baskets.transaction_id))
items["transaction_id"] = items.bid.map(bid2tid)

# ---------------------------------------------------------------------------
# 10. Coupon redemptions (treated customers only, at most one per campaign)
# ---------------------------------------------------------------------------
gross = items.groupby("transaction_id").line_amount.sum()
dept_spend = items.assign(dept=PROD_DEPT_IDX[items["prod"]]).groupby(["transaction_id", "dept"]).line_amount.sum()
baskets["gross"] = baskets.transaction_id.map(gross)
bk_mem = baskets[baskets.customer_id.notna()]
redemptions = []
treated_cm = campaign_members[campaign_members.assigned_group == "treatment"]
cust_pos = {c: i for i, c in enumerate(cust_ids)}
for cid, grp in treated_cm.groupby("campaign_id"):
    camp = campaigns.set_index("campaign_id").loc[cid]
    s_ts, e_ts = pd.Timestamp(camp.start_date), pd.Timestamp(camp.end_date) + pd.Timedelta(days=1)
    late_ts = e_ts + pd.Timedelta(days=3)
    cps = coupons[coupons.campaign_id == cid]
    win = bk_mem[(bk_mem.ts >= s_ts) & (bk_mem.ts < late_ts) & bk_mem.customer_id.isin(grp.customer_id)]
    for c, g in win.groupby("customer_id"):
        p = PERSONAS[persona[cust_pos[c]]]["redeem"]
        if rng.random() > p:
            continue
        in_win = g[g.ts < e_ts]
        # a few redemptions slip through after the end date (grace period at the till)
        pool = g if rng.random() < 0.03 else in_win
        if pool.empty:
            continue
        row = pool.iloc[rng.integers(len(pool))]
        ok = cps[cps.min_spend <= row.gross]
        if ok.empty:
            continue
        cp = ok.iloc[rng.integers(len(ok))]
        if cp.discount_type == "amount":
            disc = float(cp.discount_value)
        else:
            base = row.gross if pd.isna(cp.department) else \
                dept_spend.get((row.transaction_id, DEPTS.index(cp.department)), 0.0)
            disc = round(min(base * cp.discount_value / 100, 300), 2)
        if disc <= 0:
            continue
        redemptions.append((cp.coupon_id, c, row.transaction_id, row.ts, disc))
coupon_redemptions = pd.DataFrame(redemptions, columns=["coupon_id", "customer_id", "transaction_id", "redeemed_at",
                                                        "discount_amount"])
coupon_redemptions.insert(0, "redemption_id", [f"R{i:06d}" for i in range(1, len(coupon_redemptions) + 1)])
cdisc = coupon_redemptions.groupby("transaction_id").discount_amount.sum()
baskets["coupon_discount"] = baskets.transaction_id.map(cdisc).fillna(0.0)
baskets["basket_total"] = np.round(baskets.gross - baskets.coupon_discount, 2)
baskets["transaction_type"] = "sale"

# ---------------------------------------------------------------------------
# 11. Returns: separate transactions with negative quantity
# ---------------------------------------------------------------------------
sale_lines = items.merge(baskets[["transaction_id", "customer_id", "store_id", "ts", "channel"]], on="transaction_id")
ret_src = sale_lines.sample(frac=0.002, random_state=SEED)
ret_src = ret_src[ret_src.ts < START + pd.Timedelta(days=N_DAYS - 3)]
ret_ts = ret_src.ts + pd.to_timedelta(rng.integers(3600, 3 * 86400, len(ret_src)), unit="s")
ret_ids = np.arange(baskets.transaction_id.max() + 1, baskets.transaction_id.max() + 1 + len(ret_src))
ret_items = pd.DataFrame({"transaction_id": ret_ids, "prod": ret_src["prod"].to_numpy(),
                          "quantity": -1, "unit_price": ret_src.unit_price.to_numpy(), "discount_amount": 0.0})
ret_items["line_amount"] = -ret_items.unit_price
ret_bk = pd.DataFrame({"transaction_id": ret_ids, "customer_id": ret_src.customer_id.to_numpy(),
                       "store_id": np.where(ret_src.channel == "online", "S99", ret_src.store_id),
                       "channel": ret_src.channel.to_numpy(), "ts": ret_ts.to_numpy(),
                       "payment_method": "refund", "transaction_type": "return",
                       "basket_total": ret_items.line_amount.to_numpy()})

# ---------------------------------------------------------------------------
# 12. Assemble output tables
# ---------------------------------------------------------------------------
tx = pd.concat([
    baskets[["transaction_id", "customer_id", "store_id", "channel", "ts", "payment_method", "transaction_type",
             "basket_total"]],
    ret_bk,
], ignore_index=True)
tx = tx.rename(columns={"ts": "transaction_datetime"})
it = pd.concat([items[["transaction_id", "prod", "quantity", "unit_price", "discount_amount", "line_amount"]],
                ret_items], ignore_index=True)
it["product_id"] = products.product_id.to_numpy()[it["prod"]]
it = it.sort_values(["transaction_id", "prod"]).reset_index(drop=True)
it["line_no"] = it.groupby("transaction_id").cumcount() + 1
it = it[["transaction_id", "line_no", "product_id", "quantity", "unit_price", "discount_amount", "line_amount"]]

customers = pd.DataFrame({
    "customer_id": cust_ids, "signup_date": pd.to_datetime(signup).strftime("%Y-%m-%d"), "home_store_id": home,
    "gender": gender, "birth_year": birth_year.astype(object), "household_size": hh.astype(object),
    "has_kids": has_kids.astype(object), "income_band": income,
})
truth = pd.DataFrame({"customer_id": cust_ids, "persona": persona, "churn_day": churn_day})

# ---------------------------------------------------------------------------
# 13. Planted data quality issues (documented in ANSWER_KEY.md, not in README)
# ---------------------------------------------------------------------------
issues = {}
# a) demographics missing for customers who skipped the optional profile form
miss = rng.random(N_MEMBERS) < 0.35
for col in ["gender", "birth_year", "household_size", "has_kids", "income_band"]:
    customers.loc[miss, col] = None
issues["customers_missing_profile"] = int(miss.sum())
# b) impossible birth years (typing errors at signup)
bad = rng.choice(np.nonzero(~miss)[0], 12, replace=False)
customers.loc[bad[:6], "birth_year"] = 1900
customers.loc[bad[6:], "birth_year"] = rng.choice([2024, 2025, 2026], 6)
issues["bad_birth_year"] = 12
# c) staff test accounts with absurd baskets
test_ids = ["C99901", "C99902", "C99903"]
test_c = pd.DataFrame({"customer_id": test_ids, "signup_date": "2025-12-01", "home_store_id": "S01",
                       "gender": None, "birth_year": 1900, "household_size": None, "has_kids": None,
                       "income_band": None})
customers = pd.concat([customers, test_c], ignore_index=True)
t_n = 40
t_ids = np.arange(tx.transaction_id.max() + 1, tx.transaction_id.max() + 1 + t_n)
t_ts = START + pd.to_timedelta(rng.integers(0, N_DAYS * 86400, t_n), unit="s")
test_tx = pd.DataFrame({"transaction_id": t_ids, "customer_id": rng.choice(test_ids, t_n), "store_id": "S01",
                        "channel": "in_store", "transaction_datetime": t_ts, "payment_method": "cash",
                        "transaction_type": "sale"})
tp = rng.choice(N_PROD, t_n)
test_it = pd.DataFrame({"transaction_id": t_ids, "line_no": 1, "product_id": products.product_id.to_numpy()[tp],
                        "quantity": rng.integers(50, 200, t_n), "unit_price": PRICE[tp], "discount_amount": 0.0})
test_it["line_amount"] = np.round(test_it.quantity * test_it.unit_price, 2)
test_tx["basket_total"] = test_it.line_amount.to_numpy()
tx = pd.concat([tx, test_tx], ignore_index=True)
it = pd.concat([it, test_it], ignore_index=True)
issues["test_accounts"] = test_ids
# d) store_id typed inconsistently by one POS system
m = (tx.store_id == "S07") & (rng.random(len(tx)) < 0.30)
tx.loc[m, "store_id"] = "s07 "
issues["store_id_s07_lowercase_space"] = int(m.sum())
# e) clock errors: transactions dated 1970-01-01 or in the future
ce = rng.choice(tx.index[tx.transaction_type == "sale"], 30, replace=False)
tx.loc[ce[:15], "transaction_datetime"] = pd.Timestamp("1970-01-01 00:00:00")
tx.loc[ce[15:], "transaction_datetime"] = tx.loc[ce[15:], "transaction_datetime"] + pd.DateOffset(years=1)
issues["clock_error_rows"] = 30
# f) header total does not match its lines
mm = rng.choice(tx.index[tx.transaction_type == "sale"], int(len(tx) * 0.003), replace=False)
tx.loc[mm, "basket_total"] = np.round(tx.loc[mm, "basket_total"] * rng.choice([0.9, 1.1, 0.0], len(mm)), 2)
issues["basket_total_mismatch"] = len(mm)
# g) exact duplicate item rows (POS re-sent a batch)
dup = it.sample(frac=0.0015, random_state=7)
it = pd.concat([it, dup], ignore_index=True).sort_values(["transaction_id", "line_no"], kind="stable")
issues["duplicate_item_rows"] = len(dup)
# h) products re-listed under a new id with the same name
relist = products.sample(5, random_state=3)
new_ids = [f"P{N_PROD + i + 1:04d}" for i in range(5)]
relisted = relist.assign(product_id=new_ids)
products = pd.concat([products, relisted], ignore_index=True)
late = it.index[(it.product_id.isin(relist.product_id)) & (it.transaction_id > tx.transaction_id.quantile(0.6))]
mapping = dict(zip(relist.product_id, new_ids))
it.loc[late, "product_id"] = it.loc[late, "product_id"].map(mapping)
issues["relisted_products"] = dict(zip(relist.product_id, new_ids))

# ---------------------------------------------------------------------------
# 14. Write
# ---------------------------------------------------------------------------
tx = tx.sort_values("transaction_id")
tx["transaction_datetime"] = pd.to_datetime(tx.transaction_datetime).dt.strftime("%Y-%m-%d %H:%M:%S")
coupon_redemptions["redeemed_at"] = coupon_redemptions.redeemed_at.dt.strftime("%Y-%m-%d %H:%M:%S")

stores.to_csv(f"{OUT}/stores.csv", index=False)
products.drop(columns=["popularity"]).to_csv(f"{OUT}/products.csv", index=False)
customers.to_csv(f"{OUT}/customers.csv", index=False)
tx.to_csv(f"{OUT}/transactions.csv", index=False)
it.to_csv(f"{OUT}/transaction_items.csv", index=False)
campaigns.to_csv(f"{OUT}/campaigns.csv", index=False)
coupons.to_csv(f"{OUT}/coupons.csv", index=False)
campaign_members.to_csv(f"{OUT}/campaign_members.csv", index=False)
coupon_redemptions.to_csv(f"{OUT}/coupon_redemptions.csv", index=False)

# hidden truth for checking your work later (do not load into BigQuery before you finish)
os.makedirs(os.path.join(os.path.dirname(OUT), "answer_key"), exist_ok=True)
truth.to_csv(os.path.join(os.path.dirname(OUT), "answer_key", "customer_personas.csv"), index=False)

for f in sorted(os.listdir(OUT)):
    p = os.path.join(OUT, f)
    print(f"{f:28s} {sum(1 for _ in open(p)) - 1:>10,d} rows  {os.path.getsize(p) / 1e6:7.1f} MB")
print(issues)
