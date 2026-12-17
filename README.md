# Competitive Intelligence & Win-Loss Analysis

**Business Case Study | Synthetic Data** · India · December 2024 to November 2026 · INR

### Should Avelin Advisory cut prices to win more work?

**Test a smaller core offer against PineArc and lead with technical proof against CobaltGrid.** Avelin won 43.18% of 9,368 closed bids. Higher price led its losses, but the evidence varied by rival. On comparable proposals, Avelin quoted 14.64% above PineArc and 3.31% below CobaltGrid. Capability gaps were the leading reason for losses to CobaltGrid.

This independent portfolio project combines Python, MySQL, Streamlit, Plotly and Excel to investigate 10,000 proposals and 300 simulated buyer interviews. All organisations, quotes and responses are fictional. No client commissioned the work.

[Executive brief](case_study/Executive_Case_Study.pdf) · [PowerPoint](case_study/Executive_Case_Study.pptx) · [Excel report](excel/Competitive_Intelligence_Report.xlsx) · [Battle cards](battle_cards/Competitor_Battle_Cards.pdf) · [Executed notebook](notebooks/competitive_intelligence.ipynb) · [Decision memo](documentation/business_recommendations.md)

![Live Streamlit dashboard captured in Chrome with the complete portfolio selected](screenshots/overview.png)

## The decision in numbers

Portfolio | Result | Interpretation
---|---:|---
Opportunities | 10,000 | 632 still open at cutoff
Closed | 9,368 | 4,045 wins and 5,323 losses
Win rate | 43.18% | Wins divided by decisions
Loss rate | 56.82% | Remaining share of decisions
Won contract value | ₹1,303.14 cr | Mean win of ₹32.22 lakh
Lost quote value | ₹1,690.33 cr | Value of unsuccessful proposals
Estimated gross margin | 27.47% | Weighted by winning contract value
Average cycle | 49.18 days | Creation to decision
Mean discount | 7.69% | Across closed bids
Mean price premium | +5.51% | 6,327 matched decisions

One crore is ₹10 million. [Metric definitions and assumptions](documentation/methodology.md) · [MySQL results](documentation/mysql_validation.tsv) · [Python results](data/processed/kpis.csv)

## Where to compete

Rival | Closed bids | Avelin win rate | Mean premium | Sales response to test
---|---:|---:|---:|---
PineArc | 2,432 | 33.68% | +14.64% | Price a core release with optional extras
OrbitVale | 1,355 | 40.81% | +8.62% | Show escalation commitments and service tiers
MeridianLoop | 1,875 | 42.35% | +5.30% | Introduce the delivery sponsor early
QuartzLake | 1,718 | 50.23% | +0.40% | Commit to a phased pilot
CobaltGrid | 1,988 | 51.11% | −3.31% | Demonstrate a buyer workflow

Banking led at **50.24%** conversion across 1,461 decisions. Retail converted at 38.01%. Test incremental banking capacity and track gross profit per sales hour. Value for money led wins with 976 mentions, closely followed by technical fit at 970. Sector references were the most common improvement request in the interview sample.

## What a discount could cost

At discounts below 5%, Avelin won 41.10% with a 31.73% gross margin on wins. At discounts of 15% or more, it won 49.12% with a 20.09% margin. Deal mix and competitive pressure differ across bands. These figures cannot identify the effect of an extra discount.

**Illustrative recovery scenario** · Apply a 3% proportional recovery to 1,914 higher-price losses, invoice 95% of each prior quote and hold delivery cost fixed. The model gives **₹17.70 crore of potential bookings and ₹4.33 crore of gross profit** over the historical pool. A 1% concession across existing wins would consume ₹13.03 crore at unchanged volume. No commercial gain was realised.

Start with price evidence and exception reviews, run a controlled offer test, then assess profit per assigned bid. [90-day plan and impact versus effort matrix](documentation/business_recommendations.md)

## Explore the dashboard

The sidebar selects creation dates, industry, region, competitor, service and segment. The trend groups selected decisions by closing month. Change recovery and concession assumptions separately on the pricing page. All images below were captured from the running app.

<details>
<summary>Competitive intelligence · rank rivals and inspect quote coverage</summary>

![Competitive intelligence](screenshots/rivals.png)
</details>

<details>
<summary>Pricing and profitability · test a recovery scenario</summary>

![Pricing and profitability](screenshots/pricing.png)
</details>

<details>
<summary>Customer evidence · compare reasons and read simulated interviews</summary>

![Buyer insights](screenshots/customers.png)
</details>

## Data and workflow

1. [Generate](python/data_generation.py) 10,000 opportunities for five services and five rivals using NumPy seed 501. Sample [300 buyer responses](data/surveys/interviews.csv) linked to decisions.
2. [Validate](python/data_cleaning.py) dates, unique IDs, discount arithmetic, missing prices and survey links. Classify buyer comments and export [one row per bid](data/processed/deals.csv).
3. [Analyse](python/analysis.py) with Pandas, Matplotlib and Seaborn. Explore industry, relationship, proposal quality, cycle, month and quarter. Reconcile results using [22 MySQL queries](sql/business_queries.sql).
4. Present the trade-offs through Streamlit, Plotly, Excel, PowerPoint and PDF. Recreate the views using [Power BI instructions](powerbi/implementation_guide.md) or [Tableau Public instructions](tableau/dashboard_guide.md).

Directory | Contents
---|---
[data](data) | Synthetic inputs, processed deals, linked interviews and grouped CSVs
[python](python) and [notebooks](notebooks) | Generator, checks, analysis, report builders and executed narrative
[sql](sql) and [tests](tests) | MySQL setup, import, views, queries, reconciliation and browser checks
[dashboard](dashboard) and [screenshots](screenshots) | Local app and Chrome captures
[powerbi](powerbi) and [tableau](tableau) | Shared CSV import specifications, model, calculations and chart guides
[excel](excel), [case_study](case_study) and [battle_cards](battle_cards) | Decision materials and field guides
[documentation](documentation) | [Dictionary](documentation/data_dictionary.md), methodology, recommendations, [interview preparation](documentation/interview_preparation.md) and [validation notes](documentation/completion_report.md)

## Run the dashboard

The app reads two bundled synthetic CSVs. It requires no database connection, secret or API key. From the repository root, run the following commands with Python 3.13 on macOS or Linux.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r dashboard/requirements.txt
python -m streamlit run dashboard/app.py --server.address 127.0.0.1 --server.port 8515
```

Open `http://127.0.0.1:8515` in a browser. Stop the server with Control+C.

### Streamlit Community Cloud

For a future deployment, select branch `main` and enter `dashboard/app.py` as the main file. Select Python 3.13 in Advanced settings. The [app dependencies](dashboard/requirements.txt) sit alongside the entry point, following [Streamlit’s dependency guidance](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies). Leave Secrets empty.

<details>
<summary>Reproduce the analysis, reports and tests</summary>

### Full environment on macOS

Use the environment created above. The lock file includes the analytics, reporting and testing packages used on macOS.

```bash
source .venv/bin/activate
python -m pip install -r requirements.lock
python -m pytest -q
python -m notebook notebooks/competitive_intelligence.ipynb
```

To regenerate the synthetic files, analysis, workbook, deck, PDFs and executed notebook, run `bash rebuild.sh` with the environment active. The fixed case narrative and MySQL snapshot assume the supplied seed. Refresh narrative and control figures after changing inputs. To refresh the screenshots with Chrome installed, keep the server running on 8515 and run `python tests/capture.py`.

### Optional MySQL replay

Use a trusted, fresh local MySQL 8+ instance with LOCAL INFILE allowed by the administrator. Ensure the mysql client is on your PATH. From the project root, enter your database username when prompted. The setup creates p5_avelin and deliberately fails on an existing schema. Run once on a fresh server. No password is stored.

```bash
printf 'MySQL username > '
read -r DBUSER
cat sql/database_setup.sql sql/data_import.sql sql/analytical_views.sql sql/business_queries.sql | mysql --local-infile=1 -u "$DBUSER" -p
```

</details>

## Limits and next steps

Rival prices are visible more often on losses than wins. One assigned rival and one primary reason simplify procurement. Generated comments and survey answers share assumptions with the opportunity data. The first and last quarters are partial. Estimated delivery costs omit overhead and implementation risk.

For real deployment, collect scope-normalised competing quotes with permission, interview buyers independently, link realised delivery margins and track repeat clients. Evaluate the offer using random assignment with adequate follow-up. No native Power BI or Tableau report is included.
