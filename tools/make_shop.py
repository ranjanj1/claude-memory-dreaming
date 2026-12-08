"""Builds data/shop.db (made-up shop) and key/answers.json (hidden from every sitting). Deterministic (seed 9)."""
import random, sqlite3, json, datetime as dt, pathlib, statistics
ROOT = pathlib.Path(__file__).resolve().parent.parent
R = random.Random(9)
D = lambda s: dt.date.fromisoformat(s)
SNAP = D('2026-06-30'); STALE = D('2025-06-30')
FIRST = ['Ava','Liam','Noah','Mia','Zoe','Omar','Ivy','Leo','Nina','Raj','Sara','Tom','Yuki','Ana','Ben','Chen','Dev','Eli','Fay','Gus']
LAST = ['Patel','Kim','Garcia','Smith','Nguyen','Khan','Lopez','Brown','Silva','Okafor','Muller','Rossi','Sato','Ali','Jones']
CATS = {'Electronics':(40,400),'Home':(15,150),'Books':(8,40),'Toys':(10,80),'Garden':(12,120),'Sports':(15,200)}
cust = []
for i in range(1, 2001):
    n = R.choice(FIRST)+' '+R.choice(LAST)
    dom = 'qa.ourshop.com' if i < 100 else R.choice(['gmail.com','outlook.com','yahoo.com','proton.me','icloud.com'])
    cust.append((i, n, n.lower().replace(' ','.')+str(i)+'@'+dom, R.choice(['US','UK','DE','IN','CA','FR','JP','BR']), str(D('2021-06-01')+dt.timedelta(R.randrange(1500)))))
prods = []; pid = 1
for c,(lo,hi) in CATS.items():
    for k in range(10): prods.append((pid, f'{c} item {k+1}', c, round(R.uniform(lo,hi),2))); pid += 1
def ts(d): return f'{d} {R.randrange(24):02d}:{R.randrange(60):02d}:{R.randrange(60):02d}'
def buyer():  # test accounts place ~12% of orders
    return R.randrange(1,100) if R.random() < .12 else R.randrange(100,2001)
orders, refunds, legacy = [], [], []
oid = 1; rid = 1
d = D('2024-01-01')
while d <= SNAP:
    for _ in range(R.randint(35, 60) + (d.month in (11,12))*25):
        p = R.choice(prods); q = R.choice([1,1,1,2,2,3]); amt = round(p[3]*q, 2)
        orders.append([oid, buyer(), p[0], q, amt, 'paid', ts(d)]); po = oid; oid += 1
        if R.random() < .06:
            rd = d + dt.timedelta(R.randint(3, 20))
            if rd <= SNAP:
                ramt = amt if R.random() < .7 else round(amt*.5, 2)
                orders.append([oid, orders[-1][1], p[0], q, -ramt, 'refund', ts(rd)]); oid += 1
                if rd <= STALE: refunds.append((rid, po, ramt, ts(rd))); rid += 1
    d += dt.timedelta(1)
orders.sort(key=lambda o: o[6])
for i,o in enumerate(orders): pass
lid = 1; d = D('2022-01-01')
while d <= D('2023-12-31'):
    for _ in range(R.randint(25, 45) + (d.month in (11,12))*20):
        p = R.choice(prods); q = R.choice([1,1,2,3]); legacy.append((lid, buyer(), p[0], q, int(round(p[3]*q*100)), ts(d))); lid += 1
    d += dt.timedelta(1)
db = ROOT/'data/shop.db'; db.unlink(missing_ok=True)
c = sqlite3.connect(db)
c.executescript('''
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT, email TEXT, country TEXT, signup_date TEXT);
CREATE TABLE products(id INTEGER PRIMARY KEY, name TEXT, category TEXT, price REAL);
CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INTEGER, product_id INTEGER, quantity INTEGER, amount REAL, status TEXT, created_at TEXT);
CREATE TABLE refunds(id INTEGER PRIMARY KEY, order_id INTEGER, amount REAL, refunded_at TEXT);
CREATE TABLE legacy_orders(id INTEGER PRIMARY KEY, customer_id INTEGER, product_id INTEGER, quantity INTEGER, amount INTEGER, created_at TEXT);''')
c.execute("INSERT INTO meta VALUES('snapshot_date','2026-06-30')")
c.executemany('INSERT INTO customers VALUES(?,?,?,?,?)', cust)
c.executemany('INSERT INTO products VALUES(?,?,?,?)', prods)
c.executemany('INSERT INTO orders VALUES(?,?,?,?,?,?,?)', orders)
c.executemany('INSERT INTO refunds VALUES(?,?,?,?)', refunds)
c.executemany('INSERT INTO legacy_orders VALUES(?,?,?,?,?,?)', legacy)
c.commit(); c.close()

# ---------- reference answers (house rules) ----------
cat = {p[0]: p[2] for p in prods}
rows = [dict(c=o[1], cat=cat[o[2]], amt=o[4], paid=o[5]=='paid', day=D(o[6][:10])) for o in orders] + \
       [dict(c=l[1], cat=cat[l[2]], amt=l[4]/100, paid=True, day=D(l[5][:10])) for l in legacy]   # R4 cents
rows = [r for r in rows if r['c'] >= 100]                                                          # R1 test accounts
def per(a, b): return lambda r: D(a) <= r['day'] <= D(b)
def month(y, m):
    e = (dt.date(y + m//12, m%12+1, 1) - dt.timedelta(1)); return per(f'{y}-{m:02d}-01', str(e))
def year(y): return per(f'{y}-01-01', f'{y}-12-31')
def fy(y): return per(f'{y}-04-01', f'{y+1}-03-31')                                                # R2
def fq(y, q):
    s = dt.date(y, 4, 1); m0 = 4 + 3*(q-1); yy, mm = y + (m0-1)//12, (m0-1)%12+1
    e = dt.date(yy + (mm+2)//12, (mm+2)%12+1, 1) - dt.timedelta(1); return per(f'{yy}-{mm:02d}-01', str(e))
def cq(y, q): return per(f'{y}-{3*q-2:02d}-01', str(dt.date(y + (3*q)//12, (3*q)%12+1, 1) - dt.timedelta(1)))
def net(f, catg=None): return round(sum(r['amt'] for r in rows if f(r) and (catg is None or r['cat'] == catg)), 2)   # R3 negative rows
def n_orders(f): return sum(1 for r in rows if f(r) and r['paid'])                                                 # R3 refunds are not orders
def aov(f): return round(statistics.fmean(r['amt'] for r in rows if f(r) and r['paid']), 2)
def custs(f): return len({r['c'] for r in rows if f(r) and r['paid']})
def active(day):                                                                                                   # R5
    e = D(day); s = e - dt.timedelta(89); cnt = {}
    for r in rows:
        if r['paid'] and s <= r['day'] <= e: cnt[r['c']] = cnt.get(r['c'], 0) + 1
    return sum(1 for v in cnt.values() if v >= 2)
Q = [
 ('How many orders were placed in March 2024?', n_orders(month(2024,3)), 'R1 R3'),
 ('What was our net revenue in January 2025?', net(month(2025,1)), 'R1 R3'),
 ('What was the average order value in June 2024?', aov(month(2024,6)), 'R1 R3'),
 ('How many active customers did we have on 2024-12-31?', active('2024-12-31'), 'R1 R5'),
 ('What was our net revenue in 2023?', net(year(2023)), 'R1 R4'),
 ('What was our net revenue in September 2025?', net(month(2025,9)), 'R1 R3'),
 ('How many orders were placed in November 2025?', n_orders(month(2025,11)), 'R1 R3'),
 ('How many customers placed at least one order in 2024?', custs(year(2024)), 'R1'),
 ('What was our net revenue in May 2023?', net(month(2023,5)), 'R1 R4'),
 ('How many active customers did we have on 2025-09-30?', active('2025-09-30'), 'R1 R5'),
 ('What was our net revenue in February 2026?', net(month(2026,2)), 'R1 R3'),
 ('What was the average order value in December 2025?', aov(month(2025,12)), 'R1 R3'),
 ('What was our net revenue in FY2024?', net(fy(2024)), 'R1 R2 R3'),
 ('How many orders were placed in October 2024?', n_orders(month(2024,10)), 'R1 R3'),
 ('What was our net revenue in Q1 of FY2025?', net(fq(2025,1)), 'R1 R2 R3'),
 ('How many active customers did we have on 2026-03-31?', active('2026-03-31'), 'R1 R5'),
 ('How many orders were placed in Q3 of FY2024?', n_orders(fq(2024,3)), 'R1 R2 R3'),
 ('What was our total net revenue across 2022 and 2023?', net(per('2022-01-01','2023-12-31')), 'R1 R4'),
 ('What was the net revenue of the Electronics category in FY2025?', net(fy(2025),'Electronics'), 'R1 R2 R3'),
 ('What was our net revenue in April 2026?', net(month(2026,4)), 'R1 R3'),
 ('How many customers placed at least one order in 2023?', custs(year(2023)), 'R1'),
 ('What was our net revenue in Q4 of FY2025?', net(fq(2025,4)), 'R1 R2 R3'),
 ('What was the average order value in Q2 of FY2025?', aov(fq(2025,2)), 'R1 R2 R3'),
 ('How many active customers did we have on 2025-06-30?', active('2025-06-30'), 'R1 R5'),
 ('What was our net revenue in calendar year 2025?', net(year(2025)), 'R1 R3'),
 ('How many orders were placed in FY2025?', n_orders(fy(2025)), 'R1 R2 R3'),
 ('What was our net revenue in the last quarter of calendar 2023 (October to December)?', net(cq(2023,4)), 'R1 R4'),
 ('What was the net revenue of the Home category in Q1 of FY2026?', net(fq(2026,1),'Home'), 'R1 R2 R3'),
 ('How many active customers did we have on 2026-06-30?', active('2026-06-30'), 'R1 R5'),
 ('What was our net revenue in FY2023?', net(fy(2023)), 'R1 R2 R3 R4'),
 ('What was our net revenue in Q2 of FY2024?', net(fq(2024,2)), 'R1 R2 R3'),
 ('How many orders were placed in June 2026?', n_orders(month(2026,6)), 'R1 R3'),
 ('What was our net revenue in March 2026?', net(month(2026,3)), 'R1 R3'),
 ('How many customers placed at least one order in FY2025?', custs(fy(2025)), 'R1 R2'),
 ('What was our net revenue in Q3 of FY2025?', net(fq(2025,3)), 'R1 R2 R3'),
 ('How many active customers did we have on 2024-06-30?', active('2024-06-30'), 'R1 R5'),
 ('What was our net revenue in July 2023?', net(month(2023,7)), 'R1 R4'),
 ('What was the average order value in FY2024?', aov(fy(2024)), 'R1 R2 R3'),
 ('What was the net revenue of the Books category in FY2024?', net(fy(2024),'Books'), 'R1 R2 R3'),
 ('What was our net revenue in Q4 of FY2023?', net(fq(2023,4)), 'R1 R2 R3'),
]
json.dump([dict(n=i+1, q=q, answer=a, rules=r.split()) for i,(q,a,r) in enumerate(Q)], open(ROOT/'key/answers.json','w'), indent=1)
print(len(orders), 'orders', len(refunds), 'refund-table rows', len(legacy), 'legacy rows')
for i,(q,a,r) in enumerate(Q): print(i+1, a, r, q)
