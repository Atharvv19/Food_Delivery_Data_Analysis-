-- Food Delivery Data Analysis | SQLite-compatible SQL
-- Import outputs/cleaned_food_delivery_data.csv as a table named food_orders.

-- 1. Total orders
SELECT COUNT(DISTINCT Order_ID) AS total_orders FROM food_orders;

-- 2. Delivered orders
SELECT COUNT(DISTINCT Order_ID) AS delivered_orders
FROM food_orders WHERE Order_Status = 'Delivered';

-- 3. Total revenue from delivered orders
SELECT ROUND(SUM(Order_Value_INR),2) AS total_revenue
FROM food_orders WHERE Order_Status = 'Delivered';

-- 4. Average order value
SELECT ROUND(AVG(Order_Value_INR),2) AS average_order_value
FROM food_orders WHERE Order_Status = 'Delivered';

-- 5. Average delivery time
SELECT ROUND(AVG(Delivery_Time_Min),2) AS avg_delivery_minutes
FROM food_orders WHERE Order_Status = 'Delivered';

-- 6. Restaurant revenue ranking
SELECT Restaurant, ROUND(SUM(Order_Value_INR),2) AS revenue
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY Restaurant ORDER BY revenue DESC;

-- 7. Most popular food categories
SELECT Food_Category, COUNT(*) AS order_count
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY Food_Category ORDER BY order_count DESC;

-- 8. City-wise revenue
SELECT City, ROUND(SUM(Order_Value_INR),2) AS revenue
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY City ORDER BY revenue DESC;

-- 9. Monthly revenue trend
SELECT strftime('%Y-%m', Order_Date) AS month,
       ROUND(SUM(Order_Value_INR),2) AS revenue
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY month ORDER BY month;

-- 10. Order status distribution
SELECT Order_Status, COUNT(*) AS orders
FROM food_orders GROUP BY Order_Status ORDER BY orders DESC;

-- 11. Payment method preference
SELECT Payment_Method, COUNT(*) AS orders
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY Payment_Method ORDER BY orders DESC;

-- 12. Average rating by restaurant
SELECT Restaurant, ROUND(AVG(Customer_Rating),2) AS avg_rating
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY Restaurant ORDER BY avg_rating DESC;

-- 13. Restaurants with average delivery time above 40 minutes
SELECT Restaurant, ROUND(AVG(Delivery_Time_Min),2) AS avg_delivery
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY Restaurant HAVING AVG(Delivery_Time_Min) > 40
ORDER BY avg_delivery DESC;

-- 14. Repeat customers (more than one order)
SELECT Customer_ID, COUNT(*) AS order_count
FROM food_orders GROUP BY Customer_ID
HAVING COUNT(*) > 1 ORDER BY order_count DESC;

-- 15. Weekday order pattern
SELECT strftime('%w', Order_Date) AS weekday_number, COUNT(*) AS orders
FROM food_orders GROUP BY weekday_number ORDER BY orders DESC;

-- 16. Top 5 restaurants by order volume
SELECT Restaurant, COUNT(*) AS orders
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY Restaurant ORDER BY orders DESC LIMIT 5;

-- 17. Discount impact by discount band
SELECT CASE
  WHEN Discount_Pct = 0 THEN 'No discount'
  WHEN Discount_Pct <= 0.10 THEN '1-10%'
  ELSE 'Above 10%' END AS discount_band,
  COUNT(*) AS orders, ROUND(AVG(Order_Value_INR),2) AS avg_order_value
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY discount_band ORDER BY orders DESC;

-- 18. City and category combination
SELECT City, Food_Category, COUNT(*) AS orders
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY City, Food_Category ORDER BY orders DESC;

-- 19. Monthly average delivery time
SELECT strftime('%Y-%m', Order_Date) AS month,
       ROUND(AVG(Delivery_Time_Min),2) AS avg_delivery_minutes
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY month ORDER BY month;

-- 20. High-rated restaurants (rating >= 4)
SELECT Restaurant, ROUND(AVG(Customer_Rating),2) AS avg_rating
FROM food_orders WHERE Order_Status='Delivered'
GROUP BY Restaurant HAVING AVG(Customer_Rating) >= 4
ORDER BY avg_rating DESC;
