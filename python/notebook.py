"""Create an executed, portable notebook from the analysis narrative."""
import nbformat as nb
from nbclient import NotebookClient

book=nb.v4.new_notebook(metadata={'kernelspec':dict(name='python3',display_name='Python 3',language='python')})
def note(text):
    book.cells.append(nb.v4.new_markdown_cell(text))
def code(text):
    book.cells.append(nb.v4.new_code_cell(text))
note("""# Should Avelin lower its prices?
**Independent synthetic case · India · December 2024 through November 2026**

The commercial director wants a decision before the next bid cycle. Compare closed bids first, then isolate matched quotations and ask which sales practices merit a pilot. All values are INR.""")
code("""from pathlib import Path
import sys
root = Path.cwd()
if root.name == 'notebooks':
    root = root.parent
sys.path.insert(0,str(root/'python'))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from analysis import read, prepare, group, metrics
sns.set_theme(style='whitegrid', palette=['#087F78','#234565','#BB6034'])
raw=pd.read_csv(root/'data/raw/opportunities.csv')
data=read()
d=prepare(data)
survey=pd.read_csv(root/'data/surveys/interviews.csv')
print('Repeated rows / IDs',raw.duplicated().sum(),raw.opportunity_id.duplicated().sum())
assert raw.opportunity_id.is_unique and len(raw)==len(data)==10000
assert np.allclose(d.cycle_days,(d.closed-d.created).dt.days)
display(raw.isna().sum().to_frame('Missing'),d[['price','cycle_days','margin','discount']].describe().round(2))
display(pd.Series(metrics(data)).to_frame('Portfolio').round(2))""")
note("""## Can we trust price comparisons?
The cleaning script checks ID uniqueness, chronology, price arithmetic, margins and interview links. Open bids lack a decision by design. Preserve unknown prices and measure selection before interpreting the gap.""")
code("""print(d.groupby('outcome').competitor_price.agg(['count','size']))
print(d.groupby('outcome').premium.apply(lambda x:x.notna().mean()))
def chart(key,metric,title):
    s=group(d,key)[metric].sort_values()
    s.plot.barh(figsize=(8,3),color='#087F78',title=title,xlabel='Percent')
    plt.show()
chart('competitor','win','Avelin conversion by opponent')
display(group(d,'competitor')[['wins','losses','matched','premium','lost_value']].round(2))""")
note("""Prices are observed more often on losses. The 5.51% premium may overstate the full-book gap. PineArc has both the largest observed premium and lowest conversion. CobaltGrid shows that our relative price can also be lower.

## Is discounting an attractive response?""")
code("""display(group(d,'position')[['decisions','win','margin']].round(2))
bands=group(d,'band').reindex(['<5','5 to <10','10 to <15','15+'])
bands[['win','margin']].plot.bar(rot=0,ylabel='Percent',xlabel='Discount %',title='Conversion and gross margin on wins')
plt.show()
display(bands[['decisions','win','margin']].round(2))""")
note("""At 15% or more, conversion reaches 49.12% while won margin falls to 20.09%. Large or contested bids may attract concessions. These comparisons cannot estimate a causal return to discounting.

## Where should we invest sales time?""")
code("""chart('industry','win','Banking leads on closed bids')
display(group(d,'duration')[['decisions','win','avg_size']].round(2))
display(group(d,'segment')[['days','win','discount']].round(2))
group(d,'month').win.plot(figsize=(10,3),marker='o',ylabel='Win %',title='Monthly decisions')
plt.show()
display(group(d,'quarter')[['decisions','bookings','win']].round(2))""")
note("""Banking merits a capacity test. Cycle bands show no steady decline, so compare like-sized clients before setting time limits. The first quarter covers December alone and the last ends in November. The opening month has no inherited pipeline.

## What do buyer comments add?
Classify feedback with a keyword dictionary in data_cleaning.py. The category and reason share a simulated source, so agreement is expected. Interview ratings describe perceived service during the bid.""")
code("""display(pd.crosstab(d.reason,d.outcome),pd.crosstab(d.theme,d.outcome),group(d,'factor')[['decisions','win']])
buyers=survey.merge(d,on='opportunity_id',validate='one_to_one')
display(pd.crosstab(buyers.competitor,buyers.advantage),buyers.expectation.value_counts(),buyers.groupby('outcome').service_rating.mean())
display(buyers[['pricing','response']].head())""")
note("""Higher price accounts for 1,914 losses. Technical fit is close behind value for money among wins. Sector references lead requests in 300 interviews. Check whether stronger proposals are associated with better outcomes within price groups.""")
code("""for field in ['quality','relationship']:
    print(d.outcome.eq('Won').groupby(d[field]>=8).agg(['size','mean']))
grid=d.assign(strong=d.quality>=8,won=d.outcome.eq('Won')).pivot_table(index='position',columns='strong',values='won')
sns.heatmap(grid,annot=True,fmt='.1%',cmap='BuGn',cbar=False)
plt.title('Win rate by price and proposal score of at least 8')
plt.show()""")
note("""## What is a pilot worth?
Test a sector demo and scope options against standard proposals, stratified by rival and segment. Measure incremental gross profit per assigned bid. Hold costs fixed and recover a proportional slice of price losses at 95% of the last quote.""")
code("""pool=d[d.reason=='Higher price']
for share in [.01,.03,.05]:
    bookings=pool.price.sum()*.95*share
    gp=bookings-pool.cost.sum()*share
    print(f'{share:.0%} recovery | INR {bookings/1e7:.2f} crore booked | {gp/1e7:.2f} crore gross profit')""")
note("""The 3% illustration gives ₹17.70 crore of bookings and ₹4.33 crore gross profit. It assumes spare capacity and no erosion on existing wins. Start with PineArc, audit missing comparisons and stop expansion if total contribution per bid declines.""")
NotebookClient(book,timeout=150,kernel_name='python3').execute()
nb.write(book,'notebooks/competitive_intelligence.ipynb')
