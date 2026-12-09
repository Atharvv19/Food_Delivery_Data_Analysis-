# Power BI Dashboard Build Guide

The project includes an interactive HTML dashboard as a ready-to-view dashboard artifact. This guide lets you recreate it in Power BI Desktop.

## Import
1. Open Power BI Desktop.
2. Home > Get Data > Text/CSV.
3. Select `outputs/cleaned_food_delivery_data.csv`.
4. Choose Transform Data; set Order_Date to Date and numeric columns to Decimal/Whole Number.
5. Close & Apply.

## DAX measures
```DAX
Total Orders = DISTINCTCOUNT(food_orders[Order_ID])
Delivered Orders = CALCULATE([Total Orders], food_orders[Order_Status] = "Delivered")
Cancelled Orders = CALCULATE([Total Orders], food_orders[Order_Status] = "Cancelled")
Total Revenue = CALCULATE(SUM(food_orders[Order_Value_INR]), food_orders[Order_Status] = "Delivered")
Average Order Value = DIVIDE([Total Revenue], [Delivered Orders], 0)
Average Delivery Time = CALCULATE(AVERAGE(food_orders[Delivery_Time_Min]), food_orders[Order_Status] = "Delivered")
Average Rating = CALCULATE(AVERAGE(food_orders[Customer_Rating]), food_orders[Order_Status] = "Delivered")
```

## Recommended one-page layout
- KPI cards: Total Orders, Delivered Orders, Total Revenue, Average Order Value, Average Delivery Time.
- Line chart: Order_Date (month) vs Total Revenue.
- Bar chart: Restaurant vs Total Revenue (Top 10 filter).
- Column chart: Food_Category vs Delivered Orders.
- Bar chart: City vs Total Revenue.
- Donut chart: Order_Status vs order count.
- Slicers: City, Restaurant, Food_Category, Payment_Method, Order_Date.

## Important
Use the cleaned dataset. The data is synthetic and designed for learning. The Power BI dashboard itself must be recreated in Power BI Desktop if you want a native `.pbix` file; the included interactive HTML dashboard is already viewable.
