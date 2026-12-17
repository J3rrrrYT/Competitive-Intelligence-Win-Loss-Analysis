"""Run against the local server on port 8515 with Chrome installed."""
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    page=browser.new_page(viewport={'width':1510,'height':1150})
    port = int(os.environ.get('DASHBOARD_PORT', '8515'))
    page.goto(f'http://127.0.0.1:{port}')
    for index,(label,name) in enumerate(zip(['Executive overview','Competitive intelligence','Pricing & profitability','Customer & win-loss'],['overview','rivals','pricing','customers'])):
        page.get_by_text(label,exact=True).first.click(timeout=20000)
        page.wait_for_timeout(2300)
        assert 'Business Case Study | Synthetic Data' in page.locator('body').inner_text()
        print(name,flush=True)
        assert not page.locator('[data-testid=stException]').count()
        assert page.locator('.js-plotly-plot').count()>=2
        page.screenshot(path=f'screenshots/{name}.png',full_page=True)
    browser.close()
