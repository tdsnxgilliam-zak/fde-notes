#!/usr/bin/env python3
"""Seeded generator for the Foundry demo dataset (price-match requests).

All values are synthetic. customer_slot / sku_slot are placeholders that the
Foundry pipeline maps to real production primary keys INSIDE Foundry, so no
production key ever appears in these files.
Run: python3 generate_price_match.py   (writes CSVs next to this script)
"""
import csv, math, os, random, datetime as dt

random.seed(20261209)
OUT = os.path.dirname(os.path.abspath(__file__))
N_CUST, N_SKU, N_BASE, N_DUP = 40, 60, 230, 10
HV_THRESHOLD = 25000  # annual margin given up (USD) that forces a manager override

tier = {c: random.choices(["Gold", "Silver", "Bronze"], [.25, .40, .35])[0] for c in range(1, N_CUST + 1)}
tier_max_disc = {"Gold": .08, "Silver": .05, "Bronze": .03}
cost = {s: round(math.exp(random.uniform(math.log(8), math.log(900))), 2) for s in range(1, N_SKU + 1)}
minm = {s: random.choice([.06, .08, .10, .12]) for s in range(1, N_SKU + 1)}
list_up = {s: random.uniform(.12, .35) for s in range(1, N_SKU + 1)}
eol = set(random.sample(range(1, N_SKU + 1), 3))
comps = [f"Competitor {x}" for x in "ABCDE"]
reps = [f"rep_{i:02d}" for i in range(1, 13)]
start = dt.datetime(2026, 11, 17, 8, 0, 0)

def floor_price(c, m):
    return math.ceil(c / (1 - m) * 100) / 100

rows, seen = [], set()
while len(rows) < N_BASE:
    c, s = random.randint(1, N_CUST), random.randint(1, N_SKU)
    if (c, s) in seen:
        continue
    seen.add((c, s))
    lp = cost[s] * (1 + list_up[s])
    cur = round(lp * (1 - random.uniform(0, tier_max_disc[tier[c]])), 2)
    comp = round(cur * (1 - random.uniform(.02, .20)), 2)
    req = round(comp * (1 + random.uniform(0, .015)), 2)
    qty = int(10 ** random.uniform(1.7, 3.7))
    sub = start + dt.timedelta(minutes=random.randint(0, 21 * 24 * 60))
    rows.append(dict(
        customer_slot=c, sku_slot=s, submitted_at=sub, sales_rep=random.choice(reps),
        channel=random.choices(["Email", "Portal", "Phone"], [.5, .3, .2])[0],
        customer_tier=tier[c], sku_lifecycle="EndOfLife" if s in eol else "Active",
        list_price=round(lp, 2), unit_cost=cost[s], current_price=cur,
        competitor_name=random.choice(comps), competitor_price=comp, requested_price=req,
        annual_qty=qty, competitor_quote_age_days=random.randint(0, 14),
        quote_evidence=random.choices(["Attached", "Verbal"], [.8, .2])[0],
        min_margin_pct=minm[s], dup_key=None, injected=None))

# 10 duplicate re-submissions of earlier requests
for src in random.sample([r for r in rows if r["sku_lifecycle"] == "Active"], N_DUP):
    d = dict(src)
    d["submitted_at"] = src["submitted_at"] + dt.timedelta(hours=random.randint(20, 70))
    d["sales_rep"] = random.choice(reps)
    d["dup_key"] = id(src)
    d["injected"] = "DUPLICATE_REQUEST"
    rows.append(d)
    src["_dup_target"] = True

# inject data-quality exceptions on distinct plain rows
plain = [r for r in rows if not r["injected"] and r["sku_lifecycle"] == "Active"]
random.shuffle(plain)
for r in plain[:8]:
    r["injected"] = "MISSING_COST"
for r in plain[8:20]:
    r["injected"] = "NO_EVIDENCE"
for r in plain[20:34]:
    r["injected"] = "STALE_QUOTE"
    r["competitor_quote_age_days"] = random.randint(31, 75)

rows.sort(key=lambda r: r["submitted_at"])
for i, r in enumerate(rows, 1):
    r["request_id"] = f"PMR-{i:04d}"
by_obj = {id(r): r for r in rows}

SEV = {"MISSING_COST": "High", "HIGH_VALUE_BELOW_FLOOR": "High", "NO_EVIDENCE": "Medium",
       "STALE_QUOTE": "Medium", "DUPLICATE_REQUEST": "Low", "END_OF_LIFE": "Low"}
PRIORITY = ["MISSING_COST", "END_OF_LIFE", "DUPLICATE_REQUEST", "NO_EVIDENCE", "STALE_QUOTE", "HIGH_VALUE_BELOW_FLOOR"]

for r in rows:
    missing = r["injected"] == "MISSING_COST"
    r["unit_cost_out"] = "" if missing else r["unit_cost"]
    fp = None if missing else floor_price(r["unit_cost"], r["min_margin_pct"])
    r["floor_price"] = fp
    gave = max(0.0, (r["current_price"] - r["requested_price"]) * r["annual_qty"])
    r["margin_given_up_usd"] = round(gave, 2)
    r["annual_margin_at_request_usd"] = "" if missing else round((r["requested_price"] - r["unit_cost"]) * r["annual_qty"], 2)
    found = set()
    if missing: found.add("MISSING_COST")
    if r["sku_lifecycle"] == "EndOfLife": found.add("END_OF_LIFE")
    if r["injected"] == "DUPLICATE_REQUEST": found.add("DUPLICATE_REQUEST")
    if r["quote_evidence"] == "Missing" or r["injected"] == "NO_EVIDENCE": found.add("NO_EVIDENCE")
    if r["competitor_quote_age_days"] > 30: found.add("STALE_QUOTE")
    if fp is not None and r["requested_price"] < fp and gave >= HV_THRESHOLD: found.add("HIGH_VALUE_BELOW_FLOOR")
    r["exception_type"] = next((p for p in PRIORITY if p in found), "")
    if r["injected"] == "NO_EVIDENCE":
        r["quote_evidence"] = "Missing"
    # policy ground truth
    if r["exception_type"]:
        r["policy"], r["policy_price"] = "Escalate", ""
    elif r["requested_price"] >= fp:
        r["policy"], r["policy_price"] = "Approve", r["requested_price"]
    elif r["current_price"] > fp:
        r["policy"], r["policy_price"] = "Counter", fp
    else:
        r["policy"], r["policy_price"] = "Reject", ""

REASON = {"MISSING_COST": "Unit cost not on file; floor price cannot be computed",
          "END_OF_LIFE": "SKU is end of life; pricing needs product owner sign-off",
          "DUPLICATE_REQUEST": "Same customer and SKU already requested in the last 3 days",
          "NO_EVIDENCE": "No competitor quote attached",
          "STALE_QUOTE": "Competitor quote is older than 30 days",
          "HIGH_VALUE_BELOW_FLOOR": "Request is below margin floor and gives up at least $25k a year"}
# duplicate_of: match on (customer_slot, sku_slot) earliest request
first = {}
for r in rows:
    first.setdefault((r["customer_slot"], r["sku_slot"]), r["request_id"])

# history: decide ~36 plain Open rows already
plain_open = [r for r in rows if not r["exception_type"]]
random.shuffle(plain_open)
hist = set(id(r) for r in plain_open[:36])
MAP = {"Approve": "Approved", "Counter": "Countered", "Reject": "Rejected"}
NOTE = {"Approve": "Request meets margin floor", "Counter": "Countered at margin floor price", "Reject": "Current price already at or below floor"}

fields = ["request_id", "customer_slot", "sku_slot", "submitted_at", "sales_rep", "channel", "customer_tier",
          "sku_lifecycle", "list_price", "unit_cost", "current_price", "competitor_name", "competitor_price",
          "requested_price", "annual_qty", "competitor_quote_age_days", "quote_evidence", "min_margin_pct",
          "floor_price", "margin_given_up_usd", "annual_margin_at_request_usd", "status", "decision_price", "margin_kept_usd",
          "decision_note", "decided_by", "decided_at", "duplicate_of", "exception_type", "exception_severity",
          "exception_reason"]
with open(os.path.join(OUT, "price_match_requests.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in rows:
        decided = id(r) in hist
        out = {k: r.get(k, "") for k in fields}
        out["unit_cost"] = r["unit_cost_out"]
        out["floor_price"] = "" if r["floor_price"] is None else f"{r['floor_price']:.2f}"
        out["submitted_at"] = r["submitted_at"].strftime("%Y-%m-%dT%H:%M:%SZ")
        out["status"] = MAP[r["policy"]] if decided else "Open"
        if decided:
            out["decision_price"] = r["policy_price"] if r["policy_price"] != "" else ""
            out["decision_note"] = NOTE[r["policy"]]
            if r["policy"] == "Reject":
                out["margin_kept_usd"] = f"{r['margin_given_up_usd']:.2f}"
            else:
                out["margin_kept_usd"] = f"{max(0.0, (float(r['policy_price']) - r['requested_price']) * r['annual_qty']):.2f}"
            out["decided_by"] = random.choice(["mgr_01", "mgr_02", "mgr_03"])
            out["decided_at"] = (r["submitted_at"] + dt.timedelta(hours=random.randint(2, 60))).strftime("%Y-%m-%dT%H:%M:%SZ")
        if r["injected"] == "DUPLICATE_REQUEST":
            out["duplicate_of"] = first[(r["customer_slot"], r["sku_slot"])]
        out["exception_severity"] = SEV.get(r["exception_type"], "")
        out["exception_reason"] = REASON.get(r["exception_type"], "")
        w.writerow(out)

# eval cases: 10 open rows, balanced labels
open_rows = [r for r in rows if id(r) not in hist]
def pick(label, n, extra=None):
    pool = [r for r in open_rows if r["policy"] == label and (extra is None or r["exception_type"] == extra)]
    random.shuffle(pool)
    return pool[:n]
cases = pick("Approve", 3) + pick("Counter", 3) + pick("Reject", 2) + pick("Escalate", 1, "MISSING_COST") + pick("Escalate", 1, "HIGH_VALUE_BELOW_FLOOR")
with open(os.path.join(OUT, "eval_cases.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["case_id", "request_id", "case_input", "expected_decision", "expected_price", "must_mention"])
    for i, r in enumerate(cases, 1):
        txt = (f"Request {r['request_id']}: customer tier {r['customer_tier']}; unit cost "
               f"{'UNKNOWN' if r['unit_cost_out'] == '' else '$' + format(r['unit_cost'], '.2f')}; minimum margin {int(r['min_margin_pct'] * 100)}%; "
               f"current price ${r['current_price']:.2f}; competitor price ${r['competitor_price']:.2f}; requested price ${r['requested_price']:.2f}; "
               f"annual quantity {r['annual_qty']}; quote evidence {r['quote_evidence']}; quote age {r['competitor_quote_age_days']} days; "
               f"flag {r['exception_type'] or 'none'}.")
        mention = {"Approve": "margin floor", "Counter": "floor price", "Reject": "at or below floor",
                   "Escalate": (r["exception_type"] or "").lower().replace("_", " ")}[r["policy"]]
        w.writerow([f"EV-{i:02d}", r["request_id"], txt, r["policy"],
                    "" if r["policy_price"] == "" else f"{float(r['policy_price']):.2f}", mention])

# summary
from collections import Counter
print("rows", len(rows))
print("status", Counter(("Open" if id(r) not in hist else MAP[r["policy"]]) for r in rows))
print("exceptions", Counter(r["exception_type"] or "none" for r in rows))
print("policy (all rows)", Counter(r["policy"] for r in rows))
print("open exceptions", sum(1 for r in rows if r["exception_type"] and id(r) not in hist))
print("open clean", sum(1 for r in rows if not r["exception_type"] and id(r) not in hist))
print("eval cases", len(cases), Counter(r["policy"] for r in cases))
