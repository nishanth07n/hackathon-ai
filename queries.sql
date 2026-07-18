-- 1. Total sales by product category

SELECT 
    Product_Category,
    SUM(Sales_Volume) AS Total_Sales
FROM sales_data
GROUP BY Product_Category
ORDER BY Total_Sales DESC;


-- 2. Promotion effectiveness analysis

SELECT
    Promotion,
    AVG(Sales_Volume) AS Average_Sales
FROM sales_data
GROUP BY Promotion;


-- 3. Sales by store location

SELECT
    Store_Location,
    SUM(Sales_Volume) AS Total_Sales
FROM sales_data
GROUP BY Store_Location
ORDER BY Total_Sales DESC;


-- 4. Inventory analysis

SELECT
    Product_Category,
    AVG(Stock_Level) AS Average_Stock
FROM sales_data
GROUP BY Product_Category
ORDER BY Average_Stock DESC;


-- 5. Low stock identification

SELECT
    Product_Category,
    Stock_Level
FROM sales_data
WHERE Stock_Level < 100;