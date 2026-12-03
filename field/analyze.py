"""Turn the two form tabs into the numbers the deck needs.
Usage: python3 analyze.py survey.csv [tally.csv]
(In the response sheet: File > Download > CSV, once per tab.)"""
import csv, sys, math, statistics as st

def load(p):
    with open(p, newline='', encoding='utf-8-sig') as f: return list(csv.DictReader(f))

def col(rows, prefix):
    k = next(k for k in rows[0] if k.strip().startswith(prefix)); return [r[k].strip() for r in rows]

def share(vals, pick):
    n = len(vals); x = sum(1 for v in vals if v in pick)
    p = x / n if n else 0; moe = 1.96 * math.sqrt(p * (1 - p) / n) if n else 0
    return p, moe, x, n

def pct(p, moe): return f"{p*100:.0f}% (±{moe*100:.0f})"

s = load(sys.argv[1]); print(f"\nSURVEY: {len(s)} responses")
cooks = [r for r in s if 'I do not cook at home' not in r[next(k for k in r if k.startswith('5.'))]]
print(f"  cook at home: {len(cooks)}")
q9 = col(cooks, '9.')
always, _, a, n = share(q9, {'Yes, every time'}); some, _, b, _ = share(q9, {'Sometimes (when it is on my way)'})
est = always + 0.5 * some; moe = 1.96 * math.sqrt(est * (1 - est) / n) if n else 0
print(f"  Q9 would swap: every time {a}/{n}, sometimes {b}/{n}")
print(f"  >> WALK-IN SHARE estimate (every time + half of sometimes): {pct(est, moe)}  [deck assumes 40%; network carries ≈45%]")
q6 = col(cooks, '6.'); months = {'Within 1 month': 0.75, 'Every 1 to 2 months': 1.5, 'Every 2 to 3 months': 2.5, 'Every 3 months or longer': 4}
m = [months[v] for v in q6 if v in months]
if m: print(f"  >> REFILL GAP: median {st.median(m):.1f} months between full cylinders of whatever size they use (n={len(m)}) -> {12/st.median(m):.1f} refills a year")
for q in ('7.', '8.', '10.', '12.', '2.', '3.', '4.', '1.'):
    v = col(s, q); n = len(v); print(f"  Q{q[:-1]}:", '; '.join(f"{k} {v.count(k)*100//n}%" for k in sorted(set(v), key=lambda k: -v.count(k))))
k11 = next(k for k in s[0] if k.startswith('11.')); opts = {}
OPT11 = ['Lowest price', 'Get gas the same day, no waiting', 'No address proof needed', 'Knowing how much gas is left', 'Light cylinder, easy to carry', 'Safety']
for r in s:
    for o in OPT11:
        if o in r[k11]: opts[o] = opts.get(o, 0) + 1
print("  Q11 top needs:", '; '.join(f"{o} {c*100//len(s)}%" for o, c in sorted(opts.items(), key=lambda x: -x[1])))

if len(sys.argv) > 2:
    t = load(sys.argv[2]); print(f"\nOUTLET TALLY: {len(t)} visits")
    def num(r, pre):
        k = next(k for k in r if k.startswith(pre)); 
        try: return float(r[k])
        except ValueError: return None
    rates = []
    for r in t:
        mins, cust = num(r, 'Minutes you observed'), num(r, 'Cylinder customers you saw')
        if mins: rates.append(cust / mins * 60)
    if rates: print(f"  observed cylinder customers per hour: median {st.median(rates):.1f} (n={len(rates)})")
    for pre in ('Staff estimate: small-cylinder sales', 'Staff estimate: how many in a busy day', 'Full small cylinders'):
        v = [x for x in (num(r, pre) for r in t) if x is not None]
        if v: print(f"  {pre}: median {st.median(v):g}, range {min(v):g}-{max(v):g} (n={len(v)})")
    k = next(k for k in t[0] if k.startswith('Can a customer find out')); v = [r[k] for r in t]
    print("  stock visible before coming:", '; '.join(f"{x} {v.count(x)}" for x in set(v)))
