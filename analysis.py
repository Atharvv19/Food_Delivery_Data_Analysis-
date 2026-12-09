from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "food_delivery_orders_raw.csv"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"
CHARTS.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df = df.drop_duplicates(subset=["Order_ID"])
for col in ["City", "Payment_Method"]:
    df[col] = df[col].fillna("Unknown")
df = df.dropna(subset=["Order_Date", "Order_Value_INR", "Order_Status"])
df = df[df["Items_Count"] > 0]
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
delivered = df[df["Order_Status"] == "Delivered"].copy()

kpis = pd.DataFrame({
    "Metric": ["Total Orders", "Delivered Orders", "Cancelled Orders", "Total Revenue (INR)",
               "Average Order Value (INR)", "Average Delivery Time (min)", "Unique Customers",
               "Average Customer Rating"],
    "Value": [df["Order_ID"].nunique(), delivered["Order_ID"].nunique(),
              df.loc[df["Order_Status"]=="Cancelled","Order_ID"].nunique(),
              round(delivered["Order_Value_INR"].sum(),2),
              round(delivered["Order_Value_INR"].mean(),2),
              round(delivered["Delivery_Time_Min"].mean(),2),
              df["Customer_ID"].nunique(), round(delivered["Customer_Rating"].mean(),2)]
})
monthly = delivered.groupby("Month",as_index=False).agg(
    Revenue_INR=("Order_Value_INR","sum"), Orders=("Order_ID","nunique"),
    Avg_Delivery_Min=("Delivery_Time_Min","mean"))
restaurant = delivered.groupby("Restaurant",as_index=False).agg(
    Revenue_INR=("Order_Value_INR","sum"), Orders=("Order_ID","nunique"),
    Avg_Rating=("Customer_Rating","mean"), Avg_Delivery_Min=("Delivery_Time_Min","mean")
).sort_values("Revenue_INR",ascending=False)
category = delivered.groupby("Food_Category",as_index=False).agg(
    Revenue_INR=("Order_Value_INR","sum"), Orders=("Order_ID","nunique")
).sort_values("Orders",ascending=False)
city = delivered.groupby("City",as_index=False).agg(
    Revenue_INR=("Order_Value_INR","sum"), Orders=("Order_ID","nunique"),
    Avg_Delivery_Min=("Delivery_Time_Min","mean")
).sort_values("Revenue_INR",ascending=False)
status = df.groupby("Order_Status",as_index=False).agg(Orders=("Order_ID","nunique"))
payment = delivered.groupby("Payment_Method",as_index=False).agg(
    Orders=("Order_ID","nunique"), Revenue_INR=("Order_Value_INR","sum")
).sort_values("Orders",ascending=False)

df.to_csv(OUT/"cleaned_food_delivery_data.csv",index=False)
for name,table in [("kpi_summary",kpis),("monthly_performance",monthly),
                   ("restaurant_performance",restaurant),("category_performance",category),
                   ("city_performance",city),("order_status_summary",status),
                   ("payment_method_summary",payment)]:
    table.to_csv(OUT/f"{name}.csv",index=False)

# Charts
plt.figure(figsize=(10,5)); plt.plot(monthly["Month"],monthly["Revenue_INR"],marker="o")
plt.title("Monthly Food Delivery Revenue"); plt.xlabel("Month"); plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45); plt.tight_layout(); plt.savefig(CHARTS/"monthly_revenue.png",dpi=160); plt.close()

top=restaurant.head(10).sort_values("Revenue_INR")
plt.figure(figsize=(9,5)); plt.barh(top["Restaurant"],top["Revenue_INR"])
plt.title("Top Restaurants by Revenue"); plt.xlabel("Revenue (INR)")
plt.tight_layout(); plt.savefig(CHARTS/"restaurant_revenue.png",dpi=160); plt.close()

plt.figure(figsize=(9,5)); plt.bar(category["Food_Category"],category["Orders"])
plt.title("Orders by Food Category"); plt.ylabel("Orders"); plt.xticks(rotation=35)
plt.tight_layout(); plt.savefig(CHARTS/"category_orders.png",dpi=160); plt.close()

plt.figure(figsize=(8,5)); plt.bar(city["City"],city["Revenue_INR"])
plt.title("Revenue by City"); plt.ylabel("Revenue (INR)")
plt.tight_layout(); plt.savefig(CHARTS/"city_revenue.png",dpi=160); plt.close()

print("Food delivery analysis completed. See outputs/ for summaries and charts.")
