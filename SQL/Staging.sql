-- Top 5 selling products
SELECT TOP 5 ProductID, SUM(Quantity) AS TotalSold
FROM OrderDetails
GROUP BY ProductID
ORDER BY TotalSold DESC;

-- Customer lifetime value
SELECT CustomerID, SUM(TotalAmount) AS LifetimeValue
FROM Orders
GROUP BY CustomerID
ORDER BY LifetimeValue DESC;

-- Stock alerts (< 20 units)
SELECT ProductID, ProductName, StockQuantity
FROM Products
WHERE StockQuantity < 20;

--Top N products by Revenue
SELECT P.ProductID, P.ProductName, SUM(OD.Quantity * OD.UnitPrice) AS TotalRevenue
FROM OrderDetails OD
JOIN Products P ON OD.ProductID = P.ProductID
GROUP BY P.ProductID, P.ProductName
ORDER BY TotalRevenue DESC;

--Monthly Sales Trend
SELECT 
    FORMAT(O.OrderDate, 'yyyy-MM') AS Month,
    SUM(O.TotalAmount) AS MonthlyRevenue,
    COUNT(DISTINCT O.OrderID) AS TotalOrders
FROM Orders O
GROUP BY FORMAT(O.OrderDate, 'yyyy-MM')
ORDER BY Month;

--Customer Lifetime Value
SELECT 
    C.CustomerID, 
    C.Name,
    COUNT(DISTINCT O.OrderID) AS TotalOrders,
    SUM(O.TotalAmount) AS LifetimeValue,
    AVG(O.TotalAmount) AS AvgOrderValue
FROM Customers C
LEFT JOIN Orders O ON C.CustomerID = O.CustomerID
GROUP BY C.CustomerID, C.Name
ORDER BY LifetimeValue DESC;

--Inventory Alerts and Restock Recommendation
SELECT 
    P.ProductID, 
    P.ProductName, 
    P.StockQuantity,
    CASE 
        WHEN P.StockQuantity < 10 THEN 'URGENT'
        WHEN P.StockQuantity BETWEEN 10 AND 20 THEN 'LOW'
        ELSE 'OK'
    END AS StockStatus
FROM Products P
ORDER BY StockQuantity ASC;

--Top 3 customers by Total Purchase per Month  
WITH MonthlySales AS (
    SELECT 
        C.CustomerID, 
        C.Name, 
        FORMAT(O.OrderDate, 'yyyy-MM') AS Month,
        SUM(O.TotalAmount) AS MonthlyRevenue
    FROM Orders O
    JOIN Customers C ON O.CustomerID = C.CustomerID
    GROUP BY C.CustomerID, C.Name, FORMAT(O.OrderDate, 'yyyy-MM')
)
SELECT Month, CustomerID, Name, MonthlyRevenue
FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY Month ORDER BY MonthlyRevenue DESC) AS rn
    FROM MonthlySales
) AS ranked
WHERE rn <= 3;

--Daily Sales Volume
SELECT 
    CAST(O.OrderDate AS DATE) AS SaleDate,
    COUNT(O.OrderID) AS TotalOrders,
    SUM(O.TotalAmount) AS DailyRevenue
FROM Orders O
GROUP BY CAST(O.OrderDate AS DATE)
ORDER BY SaleDate;