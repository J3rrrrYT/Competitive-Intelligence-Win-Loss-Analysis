"""Preserve missing quotes and structural nulls. Reject inconsistent records."""
import pandas as pd
import numpy as np

def clean():
    d=pd.read_csv('data/raw/opportunities.csv',parse_dates=['created','closed'])
    s=pd.read_csv('data/surveys/interviews.csv')
    print('Duplicate rows and IDs',d.duplicated().sum(),d.opportunity_id.duplicated().sum())
    print(d.isna().sum())
    assert len(d)==10000 and d.opportunity_id.is_unique and set(d.outcome)=={'Won','Lost','Open'}
    opened=d.outcome.eq('Open')
    for field in ['closed','cycle_days','feedback','reason']:
        assert d[field].isna().equals(opened)
    assert not d.drop(columns=['closed','cycle_days','feedback','reason','competitor_price']).isna().any().any()
    assert (d.closed-d.created).dt.days.equals(d.cycle_days)
    assert d.created.min()>=pd.Timestamp('2024-12-01') and d.closed.max()<=pd.Timestamp('2026-11-30')
    assert np.allclose(d.price,np.rint(d.original*(1-d.discount/100)))
    assert np.allclose(d.margin,100*(1-d.cost/d.price),atol=.000051)
    assert d.competitor_price.dropna().gt(0).all()
    assert len(s)==300 and s.opportunity_id.is_unique and s.opportunity_id.isin(d.loc[~opened,'opportunity_id']).all()
    for col in ['cycle_days','competitor_price']:
        d[col]=d[col].astype('Int64')
    d['premium']=((d.price/d.competitor_price-1)*100).round(6)
    d['band']=pd.cut(d.discount,[0,5,10,15,101],right=False,labels=['<5','5 to <10','10 to <15','15+'])
    d['position']=np.select([d.premium.isna(),d.premium.lt(-5).fillna(False),d.premium.le(5).fillna(False)],
                            ['Unknown','Below','Parity'],'Above')
    keywords={'fee':'Price','demo':'Expertise','team':'Trust','rollout':'Speed','support':'Support'}
    d['theme']=d.feedback.str.extract('('+'|'.join(keywords)+')',expand=False).map(keywords)
    assert d.theme.isna().equals(opened)
    d.to_csv('data/processed/deals.csv',index=False)

if __name__=='__main__':
    clean()
