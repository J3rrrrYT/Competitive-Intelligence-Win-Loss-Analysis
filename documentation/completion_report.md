# Project validation and demonstration guide

**Competitive Intelligence & Win-Loss Analysis** · 17 December 2026 · Business Case Study | Synthetic Data

## Deliverables

- A fictional Indian consulting case, five opponents, 10,000 bid records, 300 simulated buyer interviews, cleaned BI sources, KPI totals and grouped extracts.
- A Python 3.13 environment, dependency lock, repeatable scripts, executed Jupyter notebook and four MySQL scripts with three views and 22 business questions.
- A [four-view Streamlit dashboard](../dashboard/app.py), six filters, interactive price scenario and [four Chrome captures](../screenshots).
- A [nine-sheet Excel workbook](../excel/Competitive_Intelligence_Report.xlsx) including the eight requested sheets and a monthly trend sheet. Its analysis tables use formulas with cached values. Filtering source rows changes visible rows only.
- A five-slide [editable PowerPoint](../case_study/Executive_Case_Study.pptx), [matching PDF](../case_study/Executive_Case_Study.pdf) and [five competitor cards](../battle_cards/Competitor_Battle_Cards.pdf). Chart bars are editable shapes. Rebuild to refresh source values.
- [Power BI](../powerbi/implementation_guide.md) and [Tableau](../tableau/dashboard_guide.md) implementation packages with shared CSVs. The [README](../README.md) links the methodology, recommendations, dictionary and interview practice.

## Checks performed

Area | Result
---|---
Environment | Created an isolated Python 3.13 environment, installed dependencies and ran pip check. No broken requirements
Data | Unique bid IDs, calendar checks, linked sample, structural blanks, quote arithmetic and margins passed. All 18 CSV checksums matched after a second build
MySQL | Ran setup, import, three views and 22 queries on an isolated local MySQL 26.10 instance. Verified 300 interviews and reconciled all 14 portfolio metrics to SQL rounding. Temporary server shut down
Dashboard | Chrome rendered four pages. AppTest exercised each filter against Python metrics, all page choices and zero recovery. Screenshots were inspected and margins corrected
Notebook | Kernel executed all code cells. Automated test checked embedded chart outputs and absence of errors
Excel | Reopened with openpyxl. Verified nine sheets, formula presence and cached KPI and grouped values against Python
Presentation | Parsed five slides, compared text with the PDF, checked slide bounds and estimated text geometry. Rendered all ten PDF pages and checked text boxes for overlaps and clipping
Tests | The full pytest suite passed. PyMuPDF emitted non-failing binding deprecation warnings

## Remaining manual checks

PowerPoint and Excel for Mac were unavailable. Open the workbook in Excel, recalculate and check that the KPI Dashboard shows 43.18% conversion, 27.47% margin and 6,327 pairs. Check the discount band below 5% has 2,825 decisions. Review the deck in Slide Show mode for font substitution. PDF and file-level checks cannot certify native Office rendering.

Power BI Desktop was unavailable. No PBIX was created. The Tableau and Power BI guides are build specifications, with no native report testing. Use their guides if native reports are wanted. The Streamlit app is ready independently.

## Run locally

Run commands from the repository root. If you have already installed the full environment, launch the app and open `http://127.0.0.1:8515`.

```bash
source .venv/bin/activate
python -m streamlit run dashboard/app.py --server.address 127.0.0.1 --server.port 8515
```

For tests in another Terminal window use the following commands.

```bash
source .venv/bin/activate
python -m pytest -q
```

For a fresh checkout on macOS, create the environment before activating it and install the lock. The app reads the included data directly.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.lock
bash rebuild.sh
```

The rebuild replaces generated outputs. The [README](../README.md) covers the Community Cloud configuration and gives separate commands for MySQL, Chrome captures and interactive notebook review.

## Upload through GitHub Desktop when ready

1. Select File → Add Local Repository and choose the repository root.
2. In Changes, inspect the files. Keep the data, screenshots and finished reports. Check that .venv, .cache and local configuration secrets are absent. The Streamlit theme is safe to include.
3. Enter a summary such as “Build synthetic competitive intelligence and pricing case study” and choose Commit to main.
4. Choose Publish repository only when ready. Review owner, name and visibility. Keep it private until you intend to share it publicly.
5. Review the rendered README on GitHub. Test the PDF, workbook and screenshot links before adding the URL to a CV. A localhost link works only on the machine running the app.

## Three-minute recruiter demonstration

- **0:00–0:35** Open the overview. Explain the synthetic scenario, 9,368 decisions and exclusion of open bids.
- **0:35–1:15** Select PineArc on Competitive intelligence. Explain 33.68% conversion and a 14.64% premium. Switch to CobaltGrid to show why seller responses should differ.
- **1:15–2:00** Restore All. On Pricing compare discount bands. Set recovery to 3% and concession to 5%, then increase the concession to show lost gross profit. Emphasise that ₹4.33 crore is hypothetical.
- **2:00–2:35** On Customer insights show higher-price losses and the interview requests for sector proof. Explain why survey evidence needs independent validation.
- **2:35–3:00** Close with slide five and the pilot guardrails. Offer the SQL queries and notebook if asked how you validated the figures.
