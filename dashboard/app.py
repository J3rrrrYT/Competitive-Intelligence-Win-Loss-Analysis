"""Run with streamlit run dashboard/app.py."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from analysis import read, metrics, prepare, group, ROOT
import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(page_title='Avelin | Win-loss review',layout='wide')
st.markdown("""<style>
.block-container{padding-top:2.3rem;padding-bottom:2rem}
[data-testid=stMetric]{background:#f3f7fa;border-top:3px solid #12877f;padding:12px 16px}
[data-testid=stMetricValue]{font-size:1.75rem}
h1{font-size:2rem!important;letter-spacing:-1px}
header{background:transparent!important}
</style>""",unsafe_allow_html=True)
navy,teal,rust='#254971','#008479','#BE623D'
@st.cache_data
def load_inputs():
    return read(), pd.read_csv(ROOT/'data/surveys/interviews.csv')

raw, interviews = load_inputs()
with st.sidebar:
    st.markdown('### AVELIN  /  Advisory')
    st.caption('INDIA    •    COMMERCIAL REVIEW')
    st.divider()
    period=st.date_input('Created between',(raw.created.min(),raw.created.max()),format='DD/MM/YYYY')
    data=raw
    if len(period)==2:
        data=data[raw.created.dt.date.between(*period)]
    for field,label in zip(['industry','region','competitor','service','segment'],
                           ['Industry','Region','Competitor','Service category','Client segment']):
        value=st.selectbox(label,['All']+sorted(raw[field].unique()))
        if value!='All':
            data=data[data[field]==value]
    st.caption('Synthetic data  /  INR  /  Through 30 Nov 2026')
pages=['Executive overview','Competitive intelligence','Pricing & profitability','Customer & win-loss']
page=st.radio('Review',pages,horizontal=True,label_visibility='collapsed')
d=prepare(data)
m=metrics(data)
w=d[d.outcome=='Won']
l=d[d.outcome=='Lost']
def pct(x):
    return '—' if pd.isna(x) else f'{x:.1f}%'
def cr(x):
    return f'₹{x/1e7:,.1f} cr'
def cards(labels,values):
    for c,label,value in zip(st.columns(len(labels)),labels,values):
        c.metric(label,value)
def plot(fig,title,height=265):
    fig.update_layout(title=dict(text='<b>'+title+'</b>',font_size=16,x=0),
        height=height,margin=dict(t=52,b=24,r=28,l=125),paper_bgcolor='white',plot_bgcolor='white',
        font=dict(color='#17324f',size=13),legend=dict(orientation='h',y=-.24),bargap=.4)
    fig.update_xaxes(automargin=True,gridcolor='#EDF1F4')
    fig.update_yaxes(automargin=True,gridcolor='#EDF1F4')
    st.plotly_chart(fig,theme=None,config={'displayModeBar':False})
def bars(series,title,color=teal,percent=False):
    s=series.dropna().sort_values()
    if s.empty:
        st.caption(title+' · No observations')
        return
    fig=px.bar(x=s.values,y=s.index.astype(str),orientation='h',color_discrete_sequence=[color],
               text=[pct(i) if percent else f'{i:,.0f}' for i in s])
    fig.update_traces(textposition='outside',cliponaxis=False)
    fig.update_xaxes(title=None,showticklabels=False,showgrid=False,range=[min(0,s.min()*2.8),max(1,s.max()*1.3)])
    fig.update_yaxes(title=None,type='category')
    plot(fig,title)
def counts(frame,key,title,color=navy):
    bars(frame[key].value_counts(),title,color)
if d.empty:
    st.warning(f'{len(data)} selected opportunities. No decisions in this selection.')
    st.stop()
r=group(d,'competitor').sort_values('win')
i=group(d,'industry').sort_values('win')
st.title(['Where are we winning?','Which rivals are hardest to beat?','What does a discount cost?','Why do buyers choose us?'][pages.index(page)])
st.caption(f"{len(data):,} opportunities   /   {len(d):,} closed   /   {len(data)-len(d):,} open excluded from results   /   {m['matched']:,} comparable quotes")
if page==pages[0]:
    cards(['Win rate','Won value','Lost value','Gross margin','Mean cycle'],
          [pct(m['win']),cr(m['bookings']),cr(m['lost_value']),pct(m['margin']),f"{m['days']:.1f} days"])
    a,b=st.columns([1.45,1])
    with a:
        trend=group(d,'month').reset_index()
        fig=px.line(trend,x='month',y='win',markers=True,hover_data=['decisions'],color_discrete_sequence=[teal])
        fig.update_yaxes(ticksuffix='%',title=None)
        fig.update_xaxes(title=None,tickformat='%b %y')
        plot(fig,'Win rate by close month')
    with b:
        fig=px.pie(names=['Won','Lost'],values=[len(w),len(l)],hole=.68,color_discrete_sequence=[teal,navy])
        fig.update_traces(sort=False,texttemplate='%{label}<br>%{value:,}',textposition='inside')
        fig.update_layout(showlegend=False)
        plot(fig,'Closed opportunities')
    st.info(f"{i.index[-1]} leads at {pct(i.win.iloc[-1])} on {int(i.decisions.iloc[-1]):,} decisions. Lowest conversion by rival is {r.index[0]} at {pct(r.win.iloc[0])}.")
    a,b=st.columns([1.45,1])
    with a: bars(i.win,'Win rate by industry',navy,True)
    with b: bars(group(d,'region').win,'Win rate by region',teal,True)
elif page==pages[1]:
    a,b=st.columns(2)
    with a: bars(r.win,'Avelin win rate',navy,True)
    with b: bars(r.premium,'Our mean premium · matched quotes',rust,True)
    st.markdown('#### Head-to-head results · hardest first')
    table=r[['wins','losses','matched','win','premium']].copy()
    table['Most frequent loss']=l.groupby('competitor').reason.agg(lambda x:x.mode()[0])
    table['Most frequent win']=w.groupby('competitor').reason.agg(lambda x:x.mode()[0])
    table.columns=['Won','Lost','Pairs','Win %','Gap %','Rival strength','Rival vulnerability']
    for col in ['Won','Lost','Pairs']:
        table[col]=table[col].astype(int)
    st.dataframe(table, column_config={
        col: st.column_config.NumberColumn(format='%.1f') for col in ['Win %','Gap %']
    })
    st.caption('Strength and vulnerability are inferred from our leading loss and win reasons. Ties use alphabetical order.')
elif page==pages[2]:
    a,b=st.columns(2)
    with a:
        matched=d.dropna(subset=['premium'])
        if len(matched):
            bars(group(matched,'position').win,'Win rate by relative price',navy,True)
        else:
            st.info('No comparable quotes for this selection.')
        st.caption('Parity includes quotes within ±5% of the rival price.')
    with b:
        bands=group(d,'band').reindex(['<5','5 to <10','10 to <15','15+']).dropna(subset=['win'])
        fig=px.bar(bands.reset_index(),x='band',y=['win','margin'],barmode='group',color_discrete_sequence=[teal,navy],labels={'band':'','value':'%','variable':''})
        plot(fig,'Win rate and gross margin by discount %')
    cards(['Mean premium','Mean discount','Won gross margin'],[pct(m[k]) for k in ['premium','discount','margin']])
    st.markdown('#### Recover a share of higher-price losses')
    a,b=st.columns(2)
    share=a.slider('Share recovered (%)',0,20,3)/100
    cut=b.slider('Additional price cut (%)',0,25,5)/100
    pool=l[l.reason=='Higher price']
    sales=pool.price.sum()*share*(1-cut)
    profit=sales-share*pool.cost.sum()
    cards(['Eligible losses','Potential bookings','Potential gross profit'],[len(pool),cr(sales),cr(profit)])
    st.caption('Illustration only. Proportional recovery, fixed delivery costs and no repricing of existing wins. Historical differences may reflect buyer mix.')
else:
    a,b=st.columns(2)
    with a:
        counts(l,'reason','Lost · primary reasons',rust)
        counts(d,'factor','Buyer priorities')
    with b:
        counts(w,'reason','Won · primary reasons',teal)
        fig=px.histogram(d,x='theme',color='outcome',color_discrete_map={'Won':teal,'Lost':navy},labels={'theme':''})
        plot(fig,'Feedback themes by outcome')
    if len(l):
        action={'Higher price':'itemise scope and test tiered offers','Capability gap':'add a sector demo','Slow rollout':'offer phased milestones','Weak relationship':'assign an executive sponsor','Support concerns':'include escalation commitments'}
        st.info('Priority based on the leading loss reason · '+action[l.reason.mode()[0]]+'. Track conversion and gross margin together.')
    st.dataframe(interviews[interviews.opportunity_id.isin(d.opportunity_id)],hide_index=True)
st.caption('Avelin Advisory  /  Business Case Study | Synthetic Data  •  Inspect small samples before acting. Gross margin uses estimated costs.')
