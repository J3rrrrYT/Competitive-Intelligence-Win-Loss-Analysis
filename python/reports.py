"""Shared point geometry for editable PowerPoint and PDF. Source is the frozen synthetic cohort."""
from analysis import *
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth

d=prepare(read())
survey=pd.read_csv('data/surveys/interviews.csv').merge(d,on='opportunity_id')
rivals=group(d,'competitor').sort_values('win')
loss=d[d.outcome=='Lost']
pool=loss[loss.reason=='Higher price']
m=metrics(d)
navy,teal,light,gray,rust,white='133052','007E75','EDF4F7','476178','B35430','FFFFFF'
ppt=Presentation()
# Replace the template's editor metadata on every rebuild.
ppt.core_properties.author = ''
ppt.core_properties.last_modified_by = ''
ppt.core_properties.title = 'Competitive Intelligence & Win-Loss Analysis'
ppt.core_properties.comments = 'Business Case Study | Synthetic Data'
ppt.core_properties.created = ppt.core_properties.modified = pd.Timestamp('2026-12-17').to_pydatetime()
ppt.slide_width=Pt(960)
ppt.slide_height=Pt(540)
pdf=canvas.Canvas('case_study/Executive_Case_Study.pdf',pagesize=(960,540))
pdf.setTitle('Competitive Intelligence & Win-Loss Analysis')
slide=None

def box(x,y,w,h,c):
    pdf.setFillColor(HexColor('#'+c))
    pdf.rect(x,540-y-h,w,h,fill=1,stroke=0)
    if slide:
        s=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(x),Pt(y),Pt(w),Pt(h))
        s.fill.solid()
        s.fill.fore_color.rgb=RGBColor.from_string(c)
        s.line.fill.background()

def txt(x,y,text,size=15,c=navy,b=False,width=None):
    font='Helvetica-Bold' if b else 'Helvetica'
    width=width or 926-x
    while stringWidth(text,font,size)>width*.96:
        size-=.25
    assert size>=9,(text,size)
    pdf.setFillColor(HexColor('#'+c))
    pdf.setFont(font,size)
    pdf.drawString(x,540-y-size,text)
    if slide:
        f=slide.shapes.add_textbox(Pt(x),Pt(y),Pt(width),Pt(size*1.45)).text_frame
        f.margin_top=f.margin_bottom=f.margin_left=f.margin_right=0
        f.auto_size=None
        f.word_wrap=False
        p=f.paragraphs[0]
        p.text=text
        p.font.name='Arial'
        p.font.size=Pt(size)
        p.font.bold=b
        p.font.color.rgb=RGBColor.from_string(c)

def start(n,section,headline,sub,card=False):
    global slide
    slide=None if card else ppt.slides.add_slide(ppt.slide_layouts[6])
    box(0,0,960,6,teal)
    txt(38,24,'AVELIN ADVISORY    /    '+section.upper(),12,teal,True)
    txt(875,24,f'0{n}   /   05',11,gray,True)
    txt(38,54,headline,28,navy,True)
    txt(38,103,sub,15,gray)
    box(38,494,884,1,light)
    txt(38,504,'Independent synthetic case    /    India    /    Dec 2024 - Nov 2026    /    INR    /    Avelin bids and simulated buyer interviews',10,gray)

def strip(text):
    box(38,424,884,51,navy)
    txt(54,439,text,15,white,True,850)
    pdf.showPage()

def tiles(values):
    for idx,(label,value) in enumerate(values):
        x=38+idx*224
        box(x,148,212,90,light)
        txt(x+15,161,label,12,gray,True,185)
        txt(x+15,183,value,26,teal,True,185)
def line(y,label,value):
    txt(40,y,label,15,teal,True,190)
    txt(236,y,value,15,navy,False,680)
def bars(x,title,series,color):
    txt(x,151,title,16,navy,True,415)
    for i,(label,v) in enumerate(series.items()):
        y=197+i*41
        txt(x,y,label,13,gray,False,141)
        box(x+145,y+3,202,12,light)
        box(x+145,y+3,202*v/max(series),12,color)
        txt(x+357,y-2,f'{v:,}',14,navy,True,62)

start(1,'Decision brief','Target price objections before widening discounts',
      'Avelin sells technology consulting across India. Management wants to win more bids without eroding delivery margins.')
tiles([('CLOSED BIDS',f"{len(d):,}"),('WIN RATE',f"{m['win']:.2f}%"),('WON VALUE',f"{m['bookings']/1e7:,.2f} cr"),('GROSS MARGIN',f"{m['margin']:.2f}%")])
line(269,'Scope','10,000 proposals across five rivals. Exclude 632 open bids from decision metrics.')
line(314,'Evidence','Compare 6,327 matched quotes and review 300 linked buyer interviews.')
line(359,'Diagnosis','Price led 1,914 losses. PineArc alone accounted for 977 of them.')
strip('Decision requested    /    Authorise a 90-day test of tiered proposals against PineArc.')
start(2,'Competition','PineArc is the toughest match at 33.7% conversion',
      'Ranked by Avelin win rate. Premium is our mean percentage above the rival on comparable quotes only.')
for x,h in zip([40,202,310,570,708],['RIVAL','DECISIONS','AVELIN WIN RATE','PREMIUM','BUYER-CITED EDGE']):
    txt(x,156,h,12,gray,True)
for j,(name,r) in enumerate(rivals.iterrows()):
    y=194+j*43
    txt(40,y,name,15,navy,True)
    txt(202,y,f'{r.decisions:,.0f}')
    box(310,y+4,164,13,light)
    box(310,y+4,164*r.win/60,13,rust if j==0 else teal)
    txt(486,y,f'{r.win:.1f}%')
    txt(570,y,f'{r.premium:+.1f}%')
    txt(708,y,survey[survey.competitor==name].advantage.mode()[0])
strip('Against CobaltGrid our quotes average 3.3% lower. Lead with technical proof before conceding on price.')
start(3,'Buyer evidence','Price leads losses, while buyers ask for proof of fit',
      'One primary reason per lost proposal. Each interview records a single improvement request.')
bars(38,'Lost proposals   /   5,323',loss.reason.value_counts(),rust)
bars(500,'Buyer requests   /   300',survey.expectation.value_counts(),teal)
strip('Proposals scoring 8+ won 54.7% versus 36.3% below 8. Test a sector demo in the review process.')
start(4,'Unit economics','Deep discounts coincide with a thinner gross margin',
      'Quotes more than 5% above rivals won 30.6% of decisions, versus 44.8% within the 5% parity range.')
for x,h in [(40,'DISCOUNT'),(180,'CLOSED'),(295,'WIN RATE'),(615,'WON GROSS MARGIN')]:
    txt(x,154,h,12,gray,True)
for j,(band,r) in enumerate(group(d,'band').loc[['<5','5 to <10','10 to <15','15+']].iterrows()):
    y=197+j*49
    txt(40,y,band+'%',15,navy,True)
    txt(180,y,f'{r.decisions:,.0f}')
    for x,v,c in [(295,r.win,teal),(615,r.margin,navy)]:
        box(x,y+2,214,15,light)
        box(x,y+2,v*3.9,15,c)
        txt(x+225,y,f'{v:.1f}%')
txt(40,389,'Bid size and competitive pressure vary by band. These associations do not identify a discount effect.',13,gray)
strip('Require a cost review below 25% projected margin. Track incremental profit per eligible bid.')
start(5,'Action plan','Run a controlled pilot before changing list prices',
      'Proposed milestones and targets. Compare eligible bids with standard offers within the same rival and segment.')
for j,(timing,owner,action,kpi) in enumerate([
 ('01 - 30','Sales operations','Audit comparable scope and log missing quote reasons.','Target 75% quote coverage, up from 67.5%.'),
 ('31 - 60','Sales leads','Randomise tiered scope and sector demos on PineArc bids.','Aim for a 2 percentage point lift in conversion.'),
 ('61 - 90','Finance','Review mature bids and extend follow-up for open cases.','Scale only with higher profit per bid and margin of at least 25%.')]):
    y=149+j*87
    box(38,y,174,76,light)
    txt(51,y+10,'DAYS   '+timing,14,teal,True)
    txt(51,y+37,owner,14,navy)
    txt(233,y+8,action,16,navy,True,680)
    txt(233,y+36,kpi,14,gray)
sales=.03*.95*pool.price.sum()
gp=sales-.03*pool.cost.sum()
strip(f'Illustration    /    Recover 3% of price losses at 95% of quote with fixed costs: {sales/1e7:.2f} cr sales, {gp/1e7:.2f} cr gross profit.')
pdf.save()
ppt.save('case_study/Executive_Case_Study.pptx')
pdf=canvas.Canvas('battle_cards/Competitor_Battle_Cards.pdf',pagesize=(960,540))
plays={
'PineArc':('A low-fee bidder for tightly scoped work','Their quote is lower.','Let us compare migration, testing and support line by line before we remove scope.','Offer a priced core release with optional modules.'),
'CobaltGrid':('A specialist competing on technical depth','Their specialists look stronger.','Bring your hardest use case. Our delivery lead will walk through it with your team.','Pair a sector reference with a working demo.'),
'MeridianLoop':('An account-led incumbent','We know their team already.','Meet the named delivery sponsor and agree on escalation times before signing.','Schedule sponsor introductions early in the pursuit.'),
'QuartzLake':('A rapid implementation provider','They can start sooner.','Which milestone matters most? We can separate pilot acceptance from full rollout.','Bid a time-boxed pilot with explicit dependencies.'),
'OrbitVale':('A support-led managed services firm','Their support looks safer.','Let us agree on response windows, escalation owners and the first service review.','Price service tiers separately and show the handover plan.')}
pdf.setTitle('Competitor Battle Cards | Synthetic Data')
for j,(name,r) in enumerate(rivals.iterrows(),1):
    profile,objection,response,action=plays[name]
    start(j,'Sales field guide',name+'    /    '+profile,'Profile is a scenario assumption. Results below refer to Avelin. Relative prices use matched quotes only.',True)
    tiles([('DECISIONS',f'{r.decisions:,.0f}'),('AVELIN WIN RATE',f'{r.win:.2f}%'),('OUR PREMIUM',f'{r.premium:+.2f}%'),('QUOTE PAIRS',f'{r.matched:,.0f}')])
    sel=d[d.competitor==name]
    a=survey[survey.competitor==name].advantage.value_counts()
    def top(out):
        return ', '.join(f'{k} ({v})' for k,v in sel[sel.outcome==out].reason.value_counts().head(2).items())
    line(252,'Rival strength',f'{a.index[0]} was the preferred rival attribute in {a.iloc[0]} of {a.sum()} interviews.')
    line(284,'Why we lost',top('Lost'))
    line(316,'Where they lost',top('Won'))
    line(348,'Buyer objection',objection)
    line(380,'Suggested reply',response)
    strip('Positioning to test    /    '+action)
pdf.save()
