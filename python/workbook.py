"""Build the formula workbook with cached results for preview readers."""
from analysis import *
import xlsxwriter as xl
from xlsxwriter.utility import xl_col_to_name as letter

data=read()
d=prepare(data)
s=pd.read_csv('data/surveys/interviews.csv')
m=metrics(data)
definitions=[
'Unique bid identifier','Account key, may repeat','Client sector','Indian sales territory','Account size tier','Proposed technology service',
'Bid creation date','Decision date, blank when open','Calendar days from creation to decision','Principal alternative supplier',
'List proposal INR','Final Avelin quote INR','Like-for-like alternative INR when known','Reduction from original, percentage points',
'Estimated delivery expense INR','Potential gross margin at quote, percentage points','Won, Lost or Open','Primary coded outcome explanation',
'Buyer priority recorded during pursuit','Proposal assessment, 1 low to 10 high','Account familiarity, 1 low to 10 high','Pursuit team',
'Simulated decision comment','Synthetic data flag','Avelin premium in percentage points on known pairs','Discount interval in percent, lower inclusive',
'Below -5%, parity within 5%, above +5% or unknown','Keyword topic assigned to feedback']
dictionary=list(zip(data.columns,definitions))+list(zip(s.columns[2:],['Perceived price versus alternative','Perceived bid service, 1 low to 5 high','Perceived rival edge','Requested improvement','Simulated survey comment']))
Path('documentation/data_dictionary.md').write_text('# Synthetic data dictionary\n\nOne row per bid. Raw fields end at source. Surveys reuse opportunity_id and source and add the last five fields. Dates use ISO format. Blank means unavailable.\n\nField | Meaning\n---|---\n'+'\n'.join(f'{a} | {b}' for a,b in dictionary)+'\n')
book=xl.Workbook('excel/Competitive_Intelligence_Report.xlsx',{'nan_inf_to_errors':True})
navy='#153454'
teal='#007F78'
title=book.add_format(dict(bg_color=navy,font_color='white',bold=True,font_size=16,valign='vcenter'))
sub=book.add_format(dict(font_color=teal,bold=True))
date=book.add_format({'num_format':'yyyy-mm-dd'})
formats=[book.add_format({'num_format':f}) for f in ['#,##0','0.00%','#,##0.00','0.00"%"']]
def sheet(name,caption):
    sh=book.add_worksheet(name)
    sh.hide_gridlines(2)
    sh.set_tab_color(teal)
    sh.set_row(0,34)
    sh.merge_range('A1:H1','  AVELIN    /    '+name,title)
    sh.merge_range('A2:H2','  Synthetic   •   INR   /   '+caption,sub)
    sh.freeze_panes(4,1)
    sh.set_column('A:H',17)
    sh.set_column('A:A',26)
    sh.set_landscape()
    sh.fit_to_pages(1,0)
    return sh
def table(sh,name,heads,n):
    sh.add_table(3,0,n+3,len(heads)-1,{'name':name,'style':'Table Style Medium 2','columns':[{'header':h} for h in heads]})
def rows(sh,name,frame):
    for j,col in enumerate(frame):
        sh.set_column(j,j,min(85,max(16,len(col)+5,int(frame[col].astype(str).str.len().max())+3)))
    for row,values in enumerate(frame.itertuples(index=False,name=None),4):
        for j,x in enumerate(values):
            if pd.isna(x): continue
            if isinstance(x,pd.Timestamp): sh.write_datetime(row,j,x.to_pydatetime(),date)
            else: sh.write(row,j,x)
    table(sh,name,list(frame),len(frame))
summary=sheet('Executive Summary','Commercial decision brief   •   Dec 2024 to Nov 2026')
dash=sheet('KPI Dashboard','Closed performance except total opportunities')
clean=sheet('Cleaned Data','One row per opportunity   •   percentages stored as points')
rows(clean,'Deals',data)
clean.conditional_format('P5:P10004',{'type':'data_bar','bar_color':teal})
def chart(sh,name,n,cols,anchor,kind='bar'):
    c=book.add_chart({'type':kind})
    for col,color in zip(cols,[teal,navy]):
        c.add_series({'name':[sh.name,3,col],'categories':[sh.name,4,0,n+3,0],'values':[sh.name,4,col,n+3,col],
                      'fill':{'color':color},'line':{'color':color}})
    c.set_title({'name':name})
    c.set_legend({'position':'bottom'})
    c.set_size({'width':620,'height':322})
    sh.insert_chart(anchor,c)
for name,key,labels in [
    ('Competitor Analysis','competitor',sorted(d.competitor.unique())),
    ('Pricing Analysis','band',['<5','5 to <10','10 to <15','15+']),
    ('Win-Loss Analysis','industry',sorted(d.industry.unique())),
    ('Monthly Trend','month',sorted(d.month.unique()))]:
    sh=sheet(name,'Win rates exclude opens   •   gross margin uses won value')
    sh.set_column('F:G',21)
    for idx,label in enumerate(labels,4):
        sh.write(idx,0,label)
        g=metrics(d[d[key]==label])
        row=idx+1
        criteria=f'Deals[{key}],"="&A{row}'
        if label=='<5': criteria='Deals[discount],"<5"'
        if key=='month':
            criteria=f'Deals[closed],">="&DATE(LEFT(A{row},4),RIGHT(A{row},2),1),Deals[closed],"<"&DATE(LEFT(A{row},4),RIGHT(A{row},2)+1,1)'
        for col,(formula,value,fmt) in enumerate([
            (f'COUNTIFS({criteria},Deals[outcome],"Won")',g['wins'],0),
            (f'COUNTIFS({criteria},Deals[outcome],"Lost")',g['losses'],0),
            (f'B{row}+C{row}',g['decisions'],0),
            (f'B{row}/D{row}',g['win']/100,1),
            (f'SUMIFS(Deals[price],{criteria},Deals[outcome],"Won")',g['bookings'],0),
            (f'1-SUMIFS(Deals[cost],{criteria},Deals[outcome],"Won")/F{row}',g['margin']/100,1),
            (f'AVERAGEIFS(Deals[premium],{criteria},Deals[outcome],"<>Open",Deals[competitor_price],">0")',g['premium'],3)],1):
            sh.write_formula(idx,col,'='+formula,formats[fmt],float(value))
    table(sh,key+'Results',[key,'Won','Lost','Closed','Win rate','Won INR','Gross margin','Premium'],len(labels))
    sh.conditional_format(4,4,len(labels)+3,4,{'type':'data_bar','bar_color':teal})
    chart(sh,'Win rate and gross margin',len(labels),[4,6],'J4','line' if key=='month' else 'column')
    chart(sh,'Decision volume',len(labels),[1,2],'J22')
feedback=sheet('Customer Feedback','300 linked buyer interviews')
rows(feedback,'Buyers',s)
dictionary_sheet=sheet('Data Dictionary','Last five fields belong to the interview sample')
rows(dictionary_sheet,'Glossary',pd.DataFrame(dictionary,columns=['Field','Definition']))
items=[
('Opportunities','total','ROWS(Deals[outcome])',0),('Closed','decisions','B7+B8',0),
('Won','wins','COUNTIF(Deals[outcome],"Won")',0),('Lost','losses','COUNTIF(Deals[outcome],"Lost")',0),
('Win rate','win','B7/B6',1),('Loss rate','loss','B8/B6',1),
('Won INR','bookings','SUMIF(Deals[outcome],"Won",Deals[price])',0),
('Lost INR','lost_value','SUMIF(Deals[outcome],"Lost",Deals[price])',0),
('Mean won INR','avg_size','B11/B7',2),('Cycle days','days','AVERAGE(Deals[cycle_days])',2),
('Discount','discount','AVERAGEIF(Deals[outcome],"<>Open",Deals[discount])',3),
('Quote pairs','matched','COUNTIFS(Deals[outcome],"<>Open",Deals[competitor_price],">0")',0),
('Price premium','premium','AVERAGEIFS(Deals[premium],Deals[outcome],"<>Open",Deals[competitor_price],">0")',3),
('Gross margin','margin','1-SUMIF(Deals[outcome],"Won",Deals[cost])/B11',1)]
dash.set_column('B:B',24)
for j,(label,key,formula,fmt) in enumerate(items,4):
    dash.write(j,0,label)
    dash.write_formula(j,1,'='+formula,formats[fmt],float(m[key])/(100 if fmt==1 else 1))
table(dash,'Scorecard',['Metric','Value'],len(items))
pie=book.add_chart({'type':'doughnut'})
pie.add_series({'categories':[dash.name,6,0,7,0],'values':[dash.name,6,1,7,1],'points':[{'fill':{'color':c}} for c in [teal,navy]],'data_labels':{'percentage':True}})
pie.set_title({'name':'Closed decisions'})
dash.insert_chart('D4',pie)
for i,(heading,body) in enumerate([
 ('01    Protect price','PineArc wins most head-to-head bids. Offer a narrower scope before cutting fees.'),
 ('02    Prove delivery','Lead with sector references. Review the proposed solution before submission.'),
 ('03    Monitor margin','Compare gross profit per assigned bid in a controlled sales pilot.'),
 ('04    Read the data','Open bids have no outcome reasons. Pricing comparisons require a rival quote.'),
 ('05    Explore','Use the KPI Dashboard and analysis tabs. Table filters affect visible rows only.')]):
    summary.merge_range(4+i*4,0,4+i*4,7,heading,sub)
    summary.merge_range(5+i*4,0,5+i*4,7,body)
book.close()
