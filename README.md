# Food Delivery Data Analysis

A portfolio practice project demonstrating an end-to-end food delivery analytics workflow using **Excel, SQL, Python and an interactive dashboard**.

> **Dataset transparency:** This project uses synthetic sample data generated for learning. It does not represent a real food delivery platform, restaurant, or customer.

## Business questions
- How many orders were placed, delivered, cancelled, or returned?
- What is the delivered order revenue and average order value?
- Which restaurants and food categories perform best?
- Which cities contribute the most revenue?
- What are average delivery time and customer ratings?
- Which payment methods are most commonly used?

## Tools
- Microsoft Excel — inspect, filter and review data
- SQL (SQLite-compatible) — 20 business analysis queries
- Python, Pandas and Matplotlib — data cleaning, aggregation and charts
- Plotly HTML — interactive dashboard
- Power BI — native dashboard build guide and DAX measures

## Run the analysis
```bash
pip install -r requirements.txt
python src/analysis.py
```
Open `outputs/interactive_dashboard.html` in a browser. Internet access may be needed for the Plotly library loaded from its CDN.

## Main folders
- `data/` raw CSV and Excel source
- `src/analysis.py` reproducible cleaning and analysis
- `sql/food_delivery_analysis_queries.sql` 20 SQL questions
- `outputs/` cleaned dataset, summaries, Excel workbook, charts and interactive dashboard
- `docs/` report and Power BI instructions

## Resume description (use after you have reviewed and can explain the work)
**Food Delivery Data Analysis | Excel, SQL, Power BI**
- Analyzed a 1,800+ row synthetic food delivery dataset to explore order trends, customer preferences and restaurant performance.
- Cleaned duplicate records and handled missing values to prepare analysis-ready data.
- Used SQL queries to analyze order volume, revenue, average order value, delivery time and restaurant performance.
- Created an interactive dashboard to visualize KPIs, category trends, city performance and order status.
- Summarized findings to demonstrate data-driven business analysis.

Only list Power BI as a tool you personally used after you recreate the dashboard in Power BI Desktop using the included guide. The supplied interactive HTML dashboard is not a `.pbix` file.
