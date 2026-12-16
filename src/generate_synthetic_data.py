from pathlib import Path
import csv,random,datetime as dt,collections,zipfile
r=random.Random(4812); root=Path(__file__).resolve().parents[1]; root.mkdir(exist_ok=True)
def put(p,s):
 f=root/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s.strip()+'\n',encoding='utf-8')
def csvout(p,h,rows):
 f=root/p;f.parent.mkdir(parents=True,exist_ok=True)
 with f.open('w',newline='',encoding='utf-8') as o:w=csv.writer(o);w.writerow(h);w.writerows(rows)
products=[(f'P{i:03}',f'Demo Product {i:02}',f'Group {(i-1)//8+1}', ['Standard','Premium'][i%2]) for i in range(1,49)]
customers=[(f'A{i:03}',f'Demo Account {i:02}',f'C{(i-1)//5+1:02}',f'Demo Corporate {(i-1)//5+1:02}',f'Division {(i-1)//15+1}',f'Region {(i-1)//5%3+1}',f'Team {(i-1)//3%5+1}') for i in range(1,61)]
# two complete fictional fiscal years, October to September; reference date 2026-09-30
sales=[]; ix=0
for a in customers:
 for p in products:
  # leave some true gaps, prior-only, current-only
  q=r.random(); years=[] if q<.24 else [2025] if q<.39 else [2026] if q<.49 else [2025,2026]
  for fy in years:
   for m in r.sample(range(12),r.randint(3,9)):
    date=dt.date(fy-1 if m<3 else fy,(m+9)%12+1,r.randint(1,28));ix+=1
    sales.append((f'T{ix:06}',date.isoformat(),a[0],p[0],r.randint(1,120)*(49-int(p[0][1:]))))
csvout('data/raw/products.csv',['product_id','product_name','product_group','label_type'],products)
csvout('data/raw/customers.csv',['account_id','account_name','corporate_id','corporate_name','division','region','sales_team'],customers)
csvout('data/raw/sales_transactions.csv',['transaction_id','sale_date','account_id','product_id','units'],sales)
agg=collections.defaultdict(int); hist=set(); totals=collections.Counter()
for _,d,a,p,u in sales:
 fy=int(d[:4])+(int(d[5:7])>=10);agg[a,p,fy]+=u;hist.add((a,p));
 if fy==2026:totals[p]+=u
rank={p:i+1 for i,(p,v) in enumerate(sorted(totals.items(),key=lambda x:(-x[1],x[0])))}
rows=[]
for a in customers:
 for p in products:
  if p[0] not in rank:continue
  cy=agg[a[0],p[0],2026];py=agg[a[0],p[0],2025]
  rows.append((*a,*p,rank[p[0]],cy,py,'Currently Purchased' if cy>0 else 'Sales Opportunity','No Historical Purchase' if (a[0],p[0]) not in hist else 'Historical Purchase'))
header=['account_id','account_name','corporate_id','corporate_name','division','region','sales_team','product_id','product_name','product_group','label_type','opportunity_rank','cy_units','py_units','current_status','history_status']
csvout('data/expected/opportunity_reference.csv',header,rows)
active=sum(x[-2]=='Currently Purchased' for x in rows); gaps=len(rows)-active;never=sum(x[-1]=='No Historical Purchase' for x in rows);lapsed=gaps-never
