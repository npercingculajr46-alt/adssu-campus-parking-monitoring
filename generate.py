import random,csv,datetime
from pathlib import Path
r=random.Random(42); base=Path(__file__).parent/'data'; base.mkdir(exist_ok=True)
slots=[(f'{z}-{i:03}',z,t) for z,t,n in [('A','Motorcycle',80),('B','Car',50),('C','Other',20)] for i in range(1,n+1)]
with open(base/'slots.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['slot_id','zone','slot_type']);w.writerows(slots)
rows=[]; free={s:datetime.datetime.min for s,z,t in slots}; start=datetime.datetime(2026,9,1)
for d in range(100):
 for m in sorted(r.sample(range(420,960),50)):
  a=start+datetime.timedelta(days=d,minutes=m); s,z,t=r.choice([x for x in slots if free[x[0]]<=a]); b=a+datetime.timedelta(minutes=r.randint(30,360));free[s]=b
  rows.append([f'LOG-{len(rows)+1:05}',f'VH-{r.randint(1,800):04}',t,r.choice(['Student','Faculty','Staff','Visitor']),s,z,a.isoformat(' '),b.isoformat(' ')])
with open(base/'parking.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['record_id','vehicle_id','vehicle_type','owner_category','slot_id','zone','entry_time','exit_time']);w.writerows(rows)
