# SaaS Product Analytics & A/B Testing

**An interactive product analytics portfolio project for a simulated B2B SaaS business.**

Explore user acquisition, engagement, subscription revenue, product journey events and experimentation across a synthetic dataset configured for 10,000 users. The dashboard calculates its metrics from bundled CSV files rather than hardcoded example results.

**Python · Pandas · NumPy · SciPy · Plotly · Streamlit · MySQL**

**[Launch the live Streamlit dashboard](https://saas-appuct-analytics-vddr9bfsp9gmusrq6cgxo2.streamlit.app/)**

[Quick start](#quick-start) · [Dashboard](#dashboard) · [Data](#dataset) · [SQL analysis](#sql-analysis) · [Experiment notebook](notebooks/ab_testing_analysis.ipynb)

## Dashboard

The Streamlit application provides four views:

| View | What it covers |
| --- | --- |
| Executive dashboard | User counts, subscription revenue and daily engagement |
| Funnel analysis | Unique user counts by product journey event |
| A/B testing | Exploratory comparison of onboarding and pricing experiment groups |
| Metrics health | Engagement, activation, retention and subscription indicators |

[View application source](app/app.py)

**Streamlit Cloud dashboard:** [Open the hosted dashboard](https://saas-appuct-analytics-vddr9bfsp9gmusrq6cgxo2.streamlit.app/). The app may take a moment to wake up.

**Run locally:** Open [http://localhost:8501](http://localhost:8501) after starting Streamlit.

## Quick start

Python 3.11 is a suitable starting environment. Run from the repository root:

```bash
git clone https://github.com/preeteshchoudhary/saas-product-analytics.git
cd saas-product-analytics
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app/app.py
```

On Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1` instead.

The dashboard reads the included CSV files; a running MySQL server is not required for the Streamlit application.

To use GitHub Codespaces, open **Code → Codespaces** and create a codespace if available. The repository includes a [development container configuration](.devcontainer/devcontainer.json).

## Dataset

The [data generator](data_generator.py) is configured to simulate 10,000 users and their activity, experiments and subscriptions. These are **synthetic records**, not actual customer or company data.

| File | Contents |
| --- | --- |
| [users.csv](data/users.csv) | Signup dates, channels, countries and plans |
| [events.csv](data/events.csv) | Product activity events |
| [sessions.csv](data/sessions.csv) | Session timestamps and platforms |
| [subscriptions.csv](data/subscriptions.csv) | Subscription dates and recurring revenue |
| [ab_tests.csv](data/ab_tests.csv) | Experiment assignments |
| [features.csv](data/features.csv) | Feature adoption |

To regenerate the sample data, run `python data_generator.py` from the repository root. This replaces the CSV files; the included data can be used without regeneration.

## SQL analysis

The SQL files demonstrate MySQL 8+ analytics using CTEs, distinct counts, aggregations and date functions.

- [Database schema](data/sql/schema.sql): tables for the six CSV datasets.
- [Product analytics queries](data/sql/product_analytics.sql): event counts, acquisition and conversion analysis, cohort retention, engagement, feature adoption and subscription metrics.

Create the tables in a MySQL database and import the matching CSV files before running the queries. SQL analyses are separate from the Streamlit CSV-based dashboard.

## Experimentation and interpretation

[Statistical testing module](app/ab_testing.py) · [Exploratory notebook](notebooks/ab_testing_analysis.ipynb)

The project illustrates conversion-rate comparisons, absolute lift and chi-square significance testing. Synthetic event generation and experiment assignments have limitations: event coverage is incomplete, event counts need not form a sequential funnel, and simulated outcomes do not establish real-world causal effects or revenue gains.

The notebook is exploratory and has no committed executed outputs. No real business impact, production deployment or specific revenue increase is claimed.

## Repository structure

```text
app/              Streamlit UI, data loading, metrics and visualizations
data/             Synthetic CSV datasets and SQL queries
notebooks/        Exploratory A/B testing notebook
.streamlit/       Dashboard theme
.devcontainer/    Codespaces configuration
data_generator.py Synthetic dataset generation
requirements.txt  Python dependencies
```

## Metric definitions and limitations

- Active MRR sums recurring revenue for subscriptions active on the snapshot date; the monthly chart uses month-end snapshots.
- Daily active users (DAU) counts distinct users with sessions on the latest recorded date. The synthetic dataset has sparse activity near its end, so the last-day count can be unusually low.
- Exact D30 retention counts eligible users with activity exactly 30 days after signup; subscription churn uses the opening subscription cohort in the latest 30-day window.
- The SQL query collection and notebook are exploratory examples; several event-based conversion ratios are not ordered funnels. The legacy SQL revenue query groups subscription starts, not total active MRR.
- The hosted executive dashboard was observed running; end-to-end checks of every hosted view are not yet documented.

