-- Total Sales
SELECT SUM(Sales) FROM sales;

-- Top 5 Customers
SELECT `Customer Name`, SUM(Sales) AS total
FROM sales
GROUP BY `Customer Name`
ORDER BY total DESC
LIMIT 5;

-- Sales by Region
SELECT Region, SUM(Sales)
FROM sales
GROUP BY Region;

-- Sales by Category
SELECT Category, SUM(Sales)
FROM sales
GROUP BY Category;