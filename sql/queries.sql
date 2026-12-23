-- Revenue and profit by category
SELECT category, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(profit),2) AS profit
FROM orders GROUP BY category ORDER BY revenue DESC;

-- Regional performance
SELECT region, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue, ROUND(AVG(rating),2) AS avg_rating
FROM orders GROUP BY region ORDER BY revenue DESC;
