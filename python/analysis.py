"""Common metrics for the dashboard, notebook and static reports."""
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]

def read():
    return pd.read_csv(ROOT/'data/processed/deals.csv',parse_dates=['created','closed'])

def metrics(data):
    d=data[data.outcome!='Open']
    w=d[d.outcome=='Won']
    lost=d[d.outcome=='Lost']
    return dict(total=len(data),decisions=len(d),wins=len(w),losses=len(lost),win=d.outcome.eq('Won').mean()*100,
                loss=d.outcome.eq('Lost').mean()*100,bookings=w.price.sum(),lost_value=lost.price.sum(),
                avg_size=w.price.mean(),days=d.cycle_days.mean(),discount=d.discount.mean(),
                matched=d.premium.count(),premium=d.premium.mean(),margin=100*(1-w.cost.sum()/w.price.sum()) if len(w) else float('nan'))

def group(data,key):
    return pd.DataFrame({k:metrics(g) for k,g in data.groupby(key,observed=True)}).T.rename_axis(key)

def prepare(data):
    d=data.loc[data.outcome!='Open'].copy()
    d['month']=d.closed.dt.strftime('%Y-%m')
    d['quarter']=d.closed.dt.to_period('Q').astype(str)
    d['duration']=pd.cut(d.cycle_days,[0,30,60,90,999],labels=['1–30','31–60','61–90','91+'])
    return d

if __name__=='__main__':
    raw=read()
    d=prepare(raw)
    out=ROOT/'data/processed'
    print(metrics(raw))
    pd.DataFrame([metrics(raw)]).to_csv(out/'kpis.csv',index=False)
    for key in ['competitor','industry','region','month','quarter','position','band','quality','relationship','duration','factor','theme','service','segment']:
        table=group(d,key)
        table.to_csv(out/(key+'.csv'))
        if key in ['competitor','industry','position','band','duration','factor']:
            print(table[['decisions','win','premium','margin']].round(2))
    print(d.groupby(['outcome','reason']).size())
