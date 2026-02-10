create database db5;
use db5;
-- Sales table
CREATE TABLE Sales (
    prod_id INT,
    prod_desc VARCHAR(50),
    qty INT,
    customer_id VARCHAR(10)
);

-- Customer table
CREATE TABLE Customer (
    customer_id VARCHAR(10),
    customer_address VARCHAR(50),
    date_loc DATE
);

INSERT INTO Sales VALUES
(1, 'Vodafone', 10, 'A10256'),
(2, 'Apple', 15, 'A20561'),
(3, 'Samsung', 20, 'B10231'),
(4, 'Redmi', 25, 'C10456');

INSERT INTO Customer VALUES
('A10256', 'Los Angeles', '2024-01-01'),
('A10256', 'San Diego', '2020-01-04'),
('A20561', 'San Diego', '2020-01-04'),
('A20561', 'Coronado', '2024-01-01'),
('B10231', 'Long Beach', '2020-01-04'),
('B10231', 'Palm Desert', '2024-01-01'),
('B10231', 'Los Angeles', '2023-01-04'),
('C10456', 'Long Beach', '2020-01-04'),
('C10456', 'Palm Desert', '2024-01-01');

-- Question 1
-- "Write a query to find the latest customer address.Using the tables Sales and customer
-- (these two tables can be joined using customer_id).
SELECT s.customer_id,
       c.customer_address,
       c.date_loc
FROM Sales s
JOIN (
    SELECT customer_id,
           customer_address,
           date_loc,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY date_loc DESC) AS rn
    FROM Customer
) c
ON s.customer_id = c.customer_id
WHERE c.rn = 1;

-- Question 2
-- "Create  a query to read the data from  sales_transaction with below requirement:
-- 1.To filter out records which has source as desktop
-- 2.to filter out if the records has source as  mainframe and desc start with 'DE'"
CREATE TABLE sales_transaction (
    sale_id INT,
    source VARCHAR(20),
    `desc` VARCHAR(50),
    amount INT,
    sale_date DATE
);

INSERT INTO sales_transaction (sale_id, source, `desc`, amount, sale_date) VALUES
(1, 'mainframe', 'DS1234', 500, '2025-01-01'),
(2, 'mainframe', 'PS5678', 300, '2025-01-02'),
(3, 'mobile', 'DS9876', 150, '2025-01-03'),
(4, 'web', 'OnlineSale', 1200, '2025-01-04'),
(5, 'mainframe', 'PS4321', 450, '2025-01-05'),
(6, 'mobile', 'MobileSale', 200, '2025-01-06'),
(7, 'web', 'DS8901', 350, '2025-01-07'),
(8, 'desktop', 'DesktopSale', 800, '2025-01-08'),
(9, 'mainframe', 'DS1235', 600, '2025-01-09'),
(10, 'mobile', 'PS8765', 400, '2025-01-10'),
(11, 'web', 'WebSale', 1100, '2025-01-11'),
(12, 'web', 'DS6789', 900, '2025-01-12'),
(13, 'desktop', 'PCSale', 700, '2025-01-13'),
(14, 'mobile', 'MobileDiscount', 180, '2025-01-14'),
(15, 'mainframe', 'PS5432', 250, '2025-01-15'),
(16, 'mobile', 'DS5432', 650, '2025-01-16'),
(17, 'web', 'DS2345', 500, '2025-01-17'),
(18, 'desktop', 'TabletSale', 300, '2025-01-18'),
(19, 'mobile', 'MobileUpgrade', 220, '2025-01-19'),
(20, 'web', 'DS1111', 150, '2025-01-20'),
(21, 'mainframe', 'DE1235', 600, '2025-01-09'),
(22, 'mainframe', NULL, 100, '2025-01-09'),
(23, 'mainframe', 'DE1235', 200, '2025-01-10');

SELECT *
FROM sales_transaction
WHERE source = 'desktop'
  or (
        source = 'mainframe'
        and `desc` LIKE 'DE%'
      );

-- Question 3
-- "Use Same table created for 100MB 7z file and write SQL script for below, 
-- 1. Please get the total revenue and total profit w.r.t. region and country. 
-- 2. Please get the monthly order for the item types. 
-- 3. Please get the highest priority item type that is ordered both online and offline.
-- 4. Every Delivery should take 30 days of ETA. Please get the item details which exceeds ETA."
CREATE TABLE sales_data (
    order_id        BIGINT,
    order_date      DATE,
    ship_date       DATE,
    region          VARCHAR(50),
    country         VARCHAR(50),
    item_type       VARCHAR(50),
    sales_channel   VARCHAR(20),     -- Online / Offline
    order_priority  CHAR(1),         -- H, M, L, C
    units_sold      INT,
    unit_price      DECIMAL(10,2),
    unit_cost       DECIMAL(10,2),
    total_revenue   DECIMAL(15,2),
    total_cost      DECIMAL(15,2),
    total_profit    DECIMAL(15,2)
);

INSERT INTO sales_data (
    order_id,
    order_date,
    ship_date,
    region,
    country,
    item_type,
    sales_channel,
    order_priority,
    units_sold,
    unit_price,
    unit_cost,
    total_revenue,
    total_cost,
    total_profit
) VALUES
(100001, '2024-01-05', '2024-02-10', 'Asia', 'India', 'Electronics', 'Online', 'H', 50, 300.00, 220.00, 15000.00, 11000.00, 4000.00),
(100002, '2024-01-15', '2024-02-20', 'Asia', 'India', 'Electronics', 'Offline', 'H', 40, 300.00, 220.00, 12000.00, 8800.00, 3200.00),
(100003, '2024-02-01', '2024-02-25', 'Europe', 'Germany', 'Clothes', 'Online', 'M', 100, 45.00, 30.00, 4500.00, 3000.00, 1500.00),
(100004, '2024-02-10', '2024-03-20', 'Europe', 'France', 'Clothes', 'Offline', 'H', 80, 50.00, 35.00, 4000.00, 2800.00, 1200.00),
(100005, '2024-03-05', '2024-04-10', 'North America', 'USA', 'Household', 'Online', 'L', 60, 120.00, 90.00, 7200.00, 5400.00, 1800.00),
(100006, '2024-03-18', '2024-05-05', 'North America', 'USA', 'Household', 'Offline', 'H', 70, 120.00, 90.00, 8400.00, 6300.00, 2100.00),
(100007, '2024-04-01', '2024-05-20', 'Middle East', 'UAE', 'Cosmetics', 'Online', 'C', 90, 25.00, 15.00, 2250.00, 1350.00, 900.00),
(100008, '2024-04-12', '2024-06-01', 'Middle East', 'UAE', 'Cosmetics', 'Offline', 'H', 120, 25.00, 15.00, 3000.00, 1800.00, 1200.00),
(100009, '2024-05-02', '2024-06-25', 'Africa', 'Kenya', 'Beverages', 'Online', 'M', 200, 10.00, 6.50, 2000.00, 1300.00, 700.00),
(100010, '2024-05-15', '2024-07-20', 'Africa', 'Kenya', 'Beverages', 'Offline', 'H', 180, 10.00, 6.50, 1800.00, 1170.00, 630.00);

-- Que 1
SELECT
    region,
    country,
    SUM(total_revenue) AS total_revenue,
    SUM(total_profit) AS total_profit
FROM sales_data
GROUP BY region, country
ORDER BY region, country;

-- Que 2
SELECT
    item_type,
    YEAR(order_date) AS order_year,
    MONTH(order_date) AS order_month,
    COUNT(order_id) AS monthly_orders
FROM sales_data
GROUP BY item_type, YEAR(order_date), MONTH(order_date)
ORDER BY item_type, order_year, order_month;

-- Que 3
SELECT item_type
FROM sales_data
WHERE order_priority = 'H'
GROUP BY item_type
HAVING
    COUNT(DISTINCT CASE WHEN sales_channel = 'Online' THEN 1 END) > 0
AND COUNT(DISTINCT CASE WHEN sales_channel = 'Offline' THEN 1 END) > 0;


-- Que 4
SELECT
    order_id,
    item_type,
    order_date,
    ship_date,
    DATEDIFF(ship_date, order_date) AS delivery_days
FROM sales_data
WHERE DATEDIFF(ship_date, order_date) > 30;


-- Question 4
-- Write a single query to calculate the sum of all positive values of x 
-- and the sum of all negative values of x
CREATE TABLE A (
    x INT
);
INSERT INTO A (x) VALUES
(2),
(-2),
(4),
(-4),
(-3),
(0),
(2);
SELECT
    SUM(CASE WHEN x > 0 THEN x ELSE 0 END) AS sum_positive,
    SUM(CASE WHEN x < 0 THEN x ELSE 0 END) AS sum_negative
FROM A;


