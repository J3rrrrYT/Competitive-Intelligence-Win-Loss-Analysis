from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from analysis import *
import numpy as np
import pymupdf as fitz
from pptx import Presentation
from openpyxl import load_workbook
from streamlit.testing.v1 import AppTest
import json

raw=read()
d=prepare(raw)
m=metrics(raw)

def test_cohort():
    assert len(raw)==10000 and raw.opportunity_id.is_unique
    assert (len(d),m['wins'],m['losses'])==(9368,4045,5323)
    assert np.isclose(m['win'],100*4045/9368)
    known=d.dropna(subset=['competitor_price'])
    assert len(known)==6327 and np.isclose(m['premium'],100*(known.price/known.competitor_price-1).mean())
    w=d[d.outcome=='Won']
    assert np.isclose(m['margin'],100*(w.price-w.cost).sum()/w.price.sum())
    assert len(pd.read_csv('data/surveys/interviews.csv').merge(d,on='opportunity_id',validate='one_to_one'))==300
    for key in ('quarter','month','industry','competitor','band'):
        table=pd.read_csv('data/processed/'+key+'.csv')
        for field in ['decisions','wins','losses','bookings','lost_value','matched']:
            assert table[field].sum()==m[field]

def test_excel():
    path=next(Path('excel').glob('*.xlsx'))
    wb=load_workbook(path,data_only=True,read_only=True)
    assert len(wb.sheetnames)==9 and wb['Cleaned Data'].max_row==10004
    values=[r[1] for r in wb['KPI Dashboard'].iter_rows(min_row=5,max_row=18,values_only=True)]
    assert np.allclose(values,[m[k]/(100 if k in ('win','loss','margin') else 1) for k in m])
    for sheet,key in zip(['Monthly Trend','Pricing Analysis','Win-Loss Analysis','Competitor Analysis'],['month','band','industry','competitor']):
        for row in wb[sheet].iter_rows(min_row=5,max_col=8,values_only=True):
            g=metrics(d[d[key]==row[0]])
            assert np.allclose(row[1:],[g['wins'],g['losses'],g['decisions'],g['win']/100,g['bookings'],g['margin']/100,g['premium']])
    wb.close()
    wb=load_workbook(path,read_only=True)
    assert wb['KPI Dashboard']['B9'].value=='=B7/B6'
    wb.close()

def test_reports():
    Path('.cache').mkdir(exist_ok=True)
    deck=Presentation(next(Path('case_study').glob('*.pptx')))
    assert len(deck.slides)==5
    for folder in ['case_study','battle_cards']:
        pdf=fitz.open(next(Path(folder).glob('*.pdf')))
        assert len(pdf)==5
        for i,page in enumerate(pdf):
            spans=[fitz.Rect(s['bbox']) for block in page.get_text('dict')['blocks'] for line in block['lines'] for s in line['spans']]
            for j,rect in enumerate(spans):
                assert page.rect.contains(rect)
                assert all((rect & other).get_area()<1 for other in spans[:j]),(i,rect)
            if folder=='case_study':
                text=page.get_text()
                for shape in deck.slides[i].shapes:
                    assert shape.top+shape.height<=deck.slide_height
                    assert shape.left+shape.width<=deck.slide_width
                    if shape.text:
                        assert shape.text in text,shape.text
                if i==0:
                    assert f"{m['win']:.2f}%" in text and f"{m['bookings']/1e7:,.2f}" in text
                if i==4:
                    p=d[d.reason=='Higher price']
                    assert f"{.03*(.95*p.price-p.cost).sum()/1e7:.2f}" in text
            else:
                name=group(d,'competitor').sort_values('win').index[i]
                assert f"{metrics(d[d.competitor==name])['win']:.2f}%" in page.get_text()
            page.get_pixmap(matrix=fitz.Matrix(.8,.8)).save(f'.cache/{folder}{i}.png')

def test_dashboard():
    app=AppTest.from_file(str(ROOT/'dashboard'/'app.py'),default_timeout=40).run()
    assert not app.exception and app.metric[0].value=='43.2%'
    for j,key in enumerate(['industry','region','competitor','service','segment']):
        val=app.selectbox[j].options[1]
        app.selectbox[j].select(val).run()
        assert not app.exception and app.metric[0].value==f"{metrics(raw[raw[key]==val])['win']:.1f}%"
        app.selectbox[j].select('All').run()
    app.date_input[0].set_value((pd.Timestamp('2025-01-01').date(),pd.Timestamp('2025-12-31').date())).run()
    assert app.metric[0].value==f"{metrics(raw[raw.created.dt.year==2025])['win']:.1f}%"
    for page in app.radio[0].options:
        app.radio[0].set_value(page).run()
        assert not app.exception
        if app.slider:
            app.slider[0].set_value(0).run()
            assert app.metric[-1].value=='₹0.0 cr'

def test_notebook():
    cells=json.loads(next(Path('notebooks').glob('*.ipynb')).read_text())['cells']
    outputs=[o for c in cells for o in c.get('outputs',[])]
    assert not any(o['output_type']=='error' for o in outputs)
    assert sum('image/png' in o.get('data',{}) for o in outputs)>=5

def test_mysql_snapshot():
    sql=pd.read_csv('documentation/mysql_validation.tsv',sep='\t').iloc[0]
    np.testing.assert_allclose(sql.to_numpy(),list(m.values()),rtol=0,atol=.000051)

def test_powerpoint_geometry():
    from reportlab.pdfbase.pdfmetrics import stringWidth
    for slide in Presentation(next(Path('case_study').glob('*.pptx'))).slides:
        boxes=[]
        for shape in slide.shapes:
            if not shape.text:
                continue
            font=shape.text_frame.paragraphs[0].font
            width=stringWidth(shape.text,'Helvetica-Bold' if font.bold else 'Helvetica',font.size.pt)
            assert width<=shape.width.pt
            x,y=shape.left.pt,shape.top.pt
            rect=fitz.Rect(x,y,x+width,y+font.size.pt*1.22)
            assert all((rect & prior).get_area()<1 for prior in boxes)
            boxes.append(rect)

def test_public_report_metadata():
    deck = Presentation(next(Path('case_study').glob('*.pptx')))
    assert not deck.core_properties.author
    assert not deck.core_properties.last_modified_by
    workbook = load_workbook(next(Path('excel').glob('*.xlsx')), read_only=True)
    assert not workbook.properties.creator
    assert not workbook.properties.lastModifiedBy
    workbook.close()

def test_public_dashboard():
    app = AppTest.from_file(str(ROOT/'dashboard'/'app.py'), default_timeout=40).run()
    assert any('Business Case Study | Synthetic Data' in item.value for item in app.caption)
    last = raw.created.max().date()
    app.date_input[0].set_value((last, last)).run()
    assert not app.exception and 'No decisions' in app.warning[0].value
