SELECT Top 5 *
From Sales.SalesOrderHeader;

-- Viktiga kolumner: SalesOrderID, OrderDate, CustomerID, TerritoryID, (SubTotal, OnlineOrderFlag)

SELECT Top 5 *
From Sales.SalesOrderDetail;

-- Viktiga kolumner: SalesOrderID, SalesOrderDetailID, ProductID, LineTotal

SELECT Top 5 *
From Sales.SalesTerritory;

-- Viktiga kolumner: TerritoryID, Name, Group, (SalesYTD)

SELECT Top 5 *
From Production.Product;

-- Viktiga kolumner: ProductID, Name, ProductSubcategoryID

SELECT Top 5 *
From Production.ProductCategory;

-- Viktiga kolumner: ProductCategoryID, Name

SELECT Top 5 *
From Production.ProductSubcategory;

-- Viktiga kolumner: ProductCategoryID, ProductSubcategoryID, Name



SELECT
    MIN(h.OrderDate) AS FirstOrderDate,
    MAX(h.OrderDate) AS LastOrderDate
FROM Sales.SalesOrderHeader AS h;

-- Visar 'minsta' och 'högsta' datum från SalesOrderHeader



SELECT
    COALESCE(pc.Name, N'Saknar kategori') AS Category,
    SUM(sod.LineTotal) AS SalesAmount
FROM Sales.SalesOrderDetail AS sod
LEFT JOIN Production.Product AS p
    ON sod.ProductID = p.ProductID
LEFT JOIN Production.ProductSubcategory AS psc
    ON p.ProductSubcategoryID = psc.ProductSubcategoryID
LEFT JOIN Production.ProductCategory AS pc
    ON psc.ProductCategoryID = pc.ProductCategoryID
GROUP BY
    COALESCE(pc.Name, N'Saknar kategori')
ORDER BY
    SalesAmount DESC;

-- Från SalesOrderDetail lägger vi till dom 3 produkttabellerna för att kunna gruppera på kategori  
-- COALESCE fungerar som fillna('Saknar kategori) hade gjort i pandas för att ta bort Null resultat
-- N står för NVARCHAR och behövs om det är specialtecken som å,ä,ö 
-- Sorterar efter SalesAmount och visar Kategori och totalsumma


SELECT
    YEAR(h.OrderDate)  AS OrderYear,
    MONTH(h.OrderDate) AS OrderMonth,
    SUM(d.LineTotal)   AS SalesAmount
FROM Sales.SalesOrderDetail AS d
INNER JOIN Sales.SalesOrderHeader AS h
    ON d.SalesOrderID = h.SalesOrderID
GROUP BY YEAR(h.OrderDate), MONTH(h.OrderDate)
ORDER BY OrderYear, OrderMonth;

-- Från SalesOrderDetail (LineTotal) lägger vi till SalesOrderHeader (OrderDate)
-- INNER JOIN för att inte få med ordrar utan orderdatum
-- Grupperas och sorteras efter år och månad, visar år, månad och totalsumma



SELECT
    COALESCE(st.Name, N'Saknar region') AS Region,
    SUM(sod.LineTotal) AS SalesAmount,
    COUNT(DISTINCT soh.CustomerID) AS CustomerCount
FROM Sales.SalesOrderHeader AS soh
INNER JOIN Sales.SalesOrderDetail AS sod
    ON soh.SalesOrderID = sod.SalesOrderID
LEFT JOIN Sales.SalesTerritory AS st
    ON soh.TerritoryID = st.TerritoryID
GROUP BY COALESCE(st.Name, N'Saknar region')
ORDER BY SalesAmount DESC;

-- Från SalesOrderHeader lägger vi till SalesOrderDetail med INNER JOIN för att få med ordrar som har orderdetaljer för att kunna använda LineTotal
-- Vi lägger till SalesTerritory med LEFT JOIN för att få med ordrar som eventuellt saknar region
-- Grupperas av regionsnamnet och sorteras efter SalesAmount
-- Visar Region, Totalsumma och antal unika kunder.



SELECT SUM(LineTotal) AS TotalSales
FROM Sales.SalesOrderDetail;

-- Kontroll av totalförsäljningen via SalesOrderDetail för att kunna kontrollmäta mot summorna vi får i pyhton aggregering



SELECT
    COUNT(*) AS OrderRowCount,
    COUNT(DISTINCT soh.CustomerID) AS CustomerCount
FROM Sales.SalesOrderHeader AS soh
INNER JOIN Sales.SalesOrderDetail AS sod
    ON soh.SalesOrderID = sod.SalesOrderID
INNER JOIN Sales.SalesTerritory AS st
    ON soh.TerritoryID = st.TerritoryID
WHERE st.Name = 'Southwest';

-- Från SalesOrderHeader lägger vi till SalesOrderID och SalesTerritory för att kunna räkna fram unika rader
-- Filtrerar på regionsnamnet 'Southwest' för att kontrollräkna resultat på kunder
-- Visar totalt antal rader som OrderRowCount och antal unika kunder.

