"""Synthetic opportunity and buyer simulation. Run from the repository root."""
import numpy as np
import pandas as pd

def generate():
    rng = np.random.default_rng(501)
    n = 10000
    def pick(items, probs=None, size=n):
        return rng.choice(items.split('|'), size, p=probs)
    client = rng.integers(0, 3800, n)
    industry = pick('Banking|Retail|Manufacturing|Healthcare|Technology|Logistics', size=3800)[client]
    region = pick('North|West|South|East', [.26,.29,.31,.14],3800)[client]
    segment = pick('SMB|Mid-market|Enterprise',[.3,.44,.26],3800)[client]
    service = pick('Cloud|Analytics|Security|ERP|Automation')
    rival = pick('PineArc|CobaltGrid|MeridianLoop|QuartzLake|OrbitVale',[.26,.21,.2,.18,.15])
    enterprise = segment=='Enterprise'
    created = pd.Timestamp('2024-12-01') + pd.to_timedelta(rng.integers(0,730,n),unit='D')
    cycle = (rng.gamma(3,13,n)+enterprise*30+(service=='ERP')*18).astype(int).clip(4,220)
    end = created + pd.to_timedelta(cycle,unit='D')
    pending = end > '2026-11-30'
    base = rng.lognormal(14.4,.52,n)*np.select([enterprise,segment=='SMB'],[3,.45],1)*(1+.6*(service=='ERP'))
    pressure = rng.normal(size=n)
    discount = np.round((7+enterprise*2+pressure*3+rng.normal(0,4,n)).clip(0,24),2)
    original = np.rint(base*rng.normal(1.12,.06,n)).astype(int)
    price = np.rint(original*(1-discount/100)).astype(int)
    benchmark = np.rint(base*(np.select([rival==x for x in ['PineArc','CobaltGrid','MeridianLoop','QuartzLake']],[.91,1.08,.99,1.04],.96)+rng.normal(0,.08,n))).astype(int)
    cost = np.rint(original*rng.normal(.665,.065,n).clip(.47,.88)).astype(int)
    quality = np.rint(rng.normal(7,1.55,n)).clip(1,10).astype(int)
    trust = np.rint(rng.normal(6,1.8,n)).clip(1,10).astype(int)
    labels = np.array(['Price','Expertise','Trust','Speed','Support'])
    factor = pick('|'.join(labels),[.31,.25,.18,.14,.12])
    edge = np.select([rival==x for x in ['PineArc','CobaltGrid','MeridianLoop','QuartzLake']],labels[:4],labels[4])
    gap = price/benchmark-1
    score = (-.22+.32*(quality-7)+.24*(trust-6)-gap*(3+6*(factor=='Price'))
             -.32*pressure-.58*(edge==factor)+.43*(industry=='Banking')+.24*(industry=='Technology')
             -.23*(industry=='Retail')+.0006*(created-pd.Timestamp('2024-12-01')).days.to_numpy())
    won = rng.random(n)<1/(1+np.exp(-score))
    # Code the most salient issue with noise, allowing exceptions to buyer priorities.
    weights = rng.gumbel(size=(n,5))+1.65*(factor[:,None]==labels)
    sign = np.where(won,1,-1)
    weights[:,0] -= sign*gap*7
    weights[:,1] += sign*(quality-7)*.45
    weights[:,2] += sign*(trust-6)*.36
    weights -= sign[:,None]*(edge[:,None]==labels)*.85
    k = weights.argmax(1)
    reason = np.where(won,np.array(['Value for money','Technical fit','Established trust','Fast delivery','Support plan'])[k],
                      np.array(['Higher price','Capability gap','Weak relationship','Slow rollout','Support concerns'])[k])
    comments = [['The fee fit our budget','The demo matched our workflow','We knew the team','The rollout was quick','The support plan was clear'],
                ['The fee exceeded our budget','The demo missed our workflow','We barely knew the team','The rollout took too long','The support plan lacked detail']]
    feedback = np.where(won,np.array(comments[0])[k],np.array(comments[1])[k])
    visible = rng.random(n)<(.68+.12*enterprise-.09*won)
    df = pd.DataFrame(dict(opportunity_id=[f'S{i:05}' for i in range(n)],client_id=[f'C{i:04}' for i in client],
        industry=industry,region=region,segment=segment,service=service,created=created,closed=end.where(~pending),
        cycle_days=pd.array(np.where(pending,np.nan,cycle),dtype='Int64'),competitor=rival,original=original,price=price,
        competitor_price=pd.array(np.where(visible,benchmark,np.nan),dtype='Int64'),discount=discount,cost=cost,
        margin=np.round(100*(1-cost/price),4),outcome=np.select([pending,won],['Open','Won'],'Lost'),
        reason=np.where(pending,'',reason),factor=factor,quality=quality,relationship=trust,team=pick('Alpha|Bravo|Delta|Echo'),
        feedback=np.where(pending,'',feedback),source='Synthetic'))
    df.to_csv('data/raw/opportunities.csv',index=False)
    sample = df[~pending].sample(300,random_state=501)
    idx = sample.index
    survey = sample[['opportunity_id','source']].copy()
    survey['pricing'] = np.select([gap[idx]>.07,gap[idx]<-.05],['Above alternatives','Below alternatives'],'Similar')
    survey['service_rating'] = np.rint(quality[idx]/2+rng.normal(0,.8,300)).clip(1,5).astype(int)
    survey['advantage'] = np.where(rng.random(300)<.55,edge[idx],factor[idx])
    survey['expectation'] = pd.Series(factor[idx]).map(dict(zip(labels,['Itemise fees','Show sector references','Name a sponsor','Commit to milestones','Define escalation times']))).values
    survey['response'] = sample.feedback + '. ' + survey.expectation + '.'
    survey.to_csv('data/surveys/interviews.csv',index=False)

if __name__=='__main__':
    generate()
