# AI Business Insight Copilot

An interactive **AI + Data Analytics + Business Intelligence** portfolio project. Users upload a CSV file and instantly receive KPIs, charts, data-quality checks, business insights, natural-language answers and a downloadable insight report.

## Live Demo

Open the GitHub Pages link from the repository About section, then click **Load Sample Sales Data** or upload your own CSV. Uploaded files are processed locally in the browser and are not sent to a server.

## Key Features

- Drag-and-drop CSV upload
- Automatic column and data-type detection
- KPI generation for revenue, profit, customers, discounts and ratings
- Revenue-by-group and monthly trend charts
- Data-quality score, missing-value and duplicate detection
- Rule-based natural-language question answering over detected columns
- Business insight and recommendation generation
- Downloadable text insight report
- Reusable Python insight engine and SQL analysis queries

## Business Value

The copilot reduces manual spreadsheet exploration by turning raw business data into decision-ready KPIs, visual patterns, quality warnings and recommendations within seconds.

## Tools & Skills

JavaScript, HTML/CSS, Python, Pandas, SQL, data cleaning, KPI design, exploratory data analysis, business intelligence, natural-language interfaces and dashboard development.

## Sample Data

`data/sample_sales.csv` contains 3,000 synthetic retail orders created for learning and portfolio use. No real client data is included.

## How to Run Locally

```bash
python -m http.server 8000
```

Open `http://localhost:8000`, load the sample data, and ask questions such as:

- Which region has highest profit?
- Total revenue by category
- Average discount
- How many orders?

Run the Python engine:

```bash
pip install -r requirements.txt
python src/insight_engine.py data/sample_sales.csv
```

## Project Structure

```text
ai-business-insight-copilot/
├── index.html                    # interactive live application
├── dashboard.html                # application copy
├── data/sample_sales.csv         # synthetic sample dataset
├── src/insight_engine.py         # reusable Python analytics engine
├── sql/queries.sql               # business SQL queries
├── reports/sample_insights.md    # sample generated insights
├── docs/project_report.md        # problem, method and recommendations
├── docs/interview_questions.md   # interview preparation
├── docs/resume_bullets.md        # resume-ready lines
└── tests/test_insight_engine.py  # validation checks
```

## Resume Value

This project demonstrates an end-to-end analytics product: data ingestion, quality validation, KPI modelling, visualisation, natural-language interaction, insight generation and live deployment.
