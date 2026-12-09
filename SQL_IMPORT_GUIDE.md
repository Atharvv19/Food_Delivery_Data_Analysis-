# SQL Import Guide (SQLite)
1. Install DB Browser for SQLite or use any SQLite client.
2. Create a database file, e.g. `food_delivery.db`.
3. Import `outputs/cleaned_food_delivery_data.csv` as a table named `food_orders`.
4. Open `sql/food_delivery_analysis_queries.sql`.
5. Run queries one by one and review the results.

The supplied queries use SQLite date functions such as `strftime`. For MySQL or SQL Server, date formatting syntax may need adjustment.
