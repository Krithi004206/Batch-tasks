create database tasks;
use tasks;
-- Task 6 --
-- Fetch employee names and salaries even if the salary value is not present for the employee.
CREATE TABLE Employee (
    EmployeeID INT PRIMARY KEY,
    EmployeeName VARCHAR(50)
);
CREATE TABLE Salary (
    EmployeeID INT,
    SalaryAmount INT
);
INSERT INTO Employee VALUES
(1, 'Arun'),
(2, 'Bala'),
(3, 'Chitra'),
(4, 'Deepak');
INSERT INTO Salary VALUES
(1, 50000),
(2, 60000),
(4, 55000);
SELECT
    e.EmployeeName,
    s.SalaryAmount
FROM Employee e
LEFT JOIN Salary s
    ON e.EmployeeID = s.EmployeeID;
 
-- Task 7 --
-- "You have been provided with two tables with identical columns for two different states. 
-- The tables will contain columns for customer ID, state and cities with respect to the state 
-- and the number of cutomers. Frame a query to retrieve the data where the company has customers 
-- from both states and the total number of customers."
CREATE TABLE state_a_customers (
    customer_id INT,
    company_name VARCHAR(50),
    state VARCHAR(50),
    city VARCHAR(50),
    no_of_customers INT
);
 
CREATE TABLE state_b_customers (
    customer_id INT,
    company_name VARCHAR(50),
    state VARCHAR(50),
    city VARCHAR(50),
    no_of_customers INT
);
INSERT INTO state_a_customers VALUES
(1, 'ABC Corp', 'Tamil Nadu', 'Chennai', 120),
(2, 'XYZ Ltd', 'Tamil Nadu', 'Coimbatore', 80),
(3, 'PQR Inc', 'Tamil Nadu', 'Madurai', 60);
INSERT INTO state_b_customers VALUES
(10, 'ABC Corp', 'Karnataka', 'Bangalore', 150),
(11, 'LMN Pvt', 'Karnataka', 'Mysore', 70),
(12, 'XYZ Ltd', 'Karnataka', 'Hubli', 90);
SELECT
    a.company_name,
    SUM(a.no_of_customers + b.no_of_customers) AS total_customers
FROM state_a_customers a
JOIN state_b_customers b
    ON a.company_name = b.company_name
GROUP BY a.company_name;
 
-- Task 8 --
-- Write a query to find employees with more than 5 absences in a month, 
-- Considering a table EmployeeAttendance with columns – AttendanceID, EmployeeID, Date, Status 
-- and the output should contain EmployeeID, No.of.Days Absent and No.of.Days Present in a month.
CREATE TABLE EmployeeAttendance (
    AttendanceID INT PRIMARY KEY,
    EmployeeID INT,
    Date DATE,
    Status VARCHAR(10)
);
INSERT INTO EmployeeAttendance VALUES
-- Employee 101
(1, 101, '2025-01-01', 'Present'),
(2, 101, '2025-01-02', 'Absent'),
(3, 101, '2025-01-03', 'Absent'),
(4, 101, '2025-01-04', 'Absent'),
(5, 101, '2025-01-05', 'Absent'),
(6, 101, '2025-01-06', 'Absent'),
(7, 101, '2025-01-07', 'Absent'),
(8, 101, '2025-01-08', 'Present'),
(9, 101, '2025-01-09', 'Present'),
 
-- Employee 102
(10, 102, '2025-01-01', 'Present'),
(11, 102, '2025-01-02', 'Absent'),
(12, 102, '2025-01-03', 'Present'),
(13, 102, '2025-01-04', 'Present'),
(14, 102, '2025-01-05', 'Absent'),
(15, 102, '2025-01-06', 'Present'),
 
-- Employee 103
(16, 103, '2025-01-01', 'Absent'),
(17, 103, '2025-01-02', 'Absent'),
(18, 103, '2025-01-03', 'Absent'),
(19, 103, '2025-01-04', 'Absent'),
(20, 103, '2025-01-05', 'Absent'),
(21, 103, '2025-01-06', 'Absent'),
(22, 103, '2025-01-07', 'Present'),
(23, 103, '2025-01-08', 'Present');
SELECT
    EmployeeID,
    SUM(CASE WHEN Status = 'Absent' THEN 1 ELSE 0 END) AS No_of_Days_Absent,
    SUM(CASE WHEN Status = 'Present' THEN 1 ELSE 0 END) AS No_of_Days_Present
FROM EmployeeAttendance
WHERE Date BETWEEN '2025-01-01' AND '2025-01-31'
GROUP BY EmployeeID
HAVING SUM(CASE WHEN Status = 'Absent' THEN 1 ELSE 0 END) > 5;
 
-- Task 9 --
-- print customer who consume both product a,b
CREATE TABLE CustomerProducts (
    Sno INT PRIMARY KEY,
    customer INT,
    product CHAR(1)
);
INSERT INTO CustomerProducts (Sno, customer, product) VALUES
(1, 1, 'a'),
(2, 1, 'b'),
(3, 1, 'd'),
(4, 1, 'e'),
(5, 2, 'a'),
(6, 2, 'b'),
(7, 2, 'c'),
(8, 2, 'd'),
(9, 3, 'a'),
(10, 3, 'c'),
(11, 3, 'e');
 
SELECT customer
FROM CustomerProducts
WHERE product IN ('a', 'b')
GROUP BY customer
HAVING COUNT(DISTINCT product) = 2;
 

-- Task 10 --
-- You have a table Transactions with columns -TransactionID, AccountID, TransactionDate and Amount. 
-- Write a query to find all transactions that occured 3 months before.
CREATE TABLE Transactions (
    TransactionID INT PRIMARY KEY,
    AccountID INT,
    TransactionDate DATE,
    Amount DECIMAL(10,2)
);
INSERT INTO Transactions VALUES
(1, 101, '2025-01-10', 5000.00),
(2, 102, '2025-02-15', 3000.00),
(3, 101, '2025-03-05', 7000.00),
(4, 103, '2025-04-12', 4500.00),
(5, 102, '2025-04-20', 6000.00),
(6, 104, '2025-05-01', 8000.00);
SELECT *
FROM Transactions
WHERE YEAR(TransactionDate) = YEAR(DATE_SUB('2025-05-01', INTERVAL 3 MONTH))
  AND MONTH(TransactionDate) = MONTH(DATE_SUB('2025-05-01', INTERVAL 3 MONTH));
 
-- Task 11 --
-- Write a query to delete all users whose status is ‘inactive’ and have not logged in for the past 6months. 
-- Considering a table as userslist with columns - userid, username, email, status and lastactive
CREATE TABLE userslist (
    userid INT PRIMARY KEY,
    username VARCHAR(50),
    email VARCHAR(100),
    status VARCHAR(20),
    lastactive DATE
);
INSERT INTO userslist VALUES
(1, 'arun', 'arun@gmail.com', 'active',   '2025-06-01'),
(2, 'bala', 'bala@gmail.com', 'inactive', '2024-12-01'),
(3, 'chitra', 'chitra@gmail.com', 'inactive', '2024-08-15'),
(4, 'deepak', 'deepak@gmail.com', 'inactive', '2025-05-20'),
(5, 'esha', 'esha@gmail.com', 'active',   '2025-07-01');
SELECT *
FROM userslist
WHERE status = 'inactive'
  AND lastactive < DATE_SUB(CURDATE(), INTERVAL 6 MONTH);
SET SQL_SAFE_UPDATES = 0;
DELETE FROM userslist
WHERE status = 'inactive'
  AND lastactive < DATE_SUB(CURDATE(), INTERVAL 6 MONTH);
 
-- Task 12 --
-- "Write a query to display the name and email address of employees who have not been assigned
-- to any project. Considering the below tables 
-- Table -Employees with columns -EmployeeID, Name and Email
-- Table - Projects with columns - EmployeeID, ProjectID and Projectname".
CREATE TABLE Employees (
    EmployeeID INT PRIMARY KEY,
    Name VARCHAR(50),
    Email VARCHAR(100)
);
CREATE TABLE Projects (
    ProjectID INT PRIMARY KEY,
    EmployeeID INT,
    ProjectName VARCHAR(50)
);
INSERT INTO Employees VALUES
(1, 'Arun',   'arun@gmail.com'),
(2, 'Bala',   'bala@gmail.com'),
(3, 'Chitra', 'chitra@gmail.com'),
(4, 'Deepak', 'deepak@gmail.com');
INSERT INTO Projects VALUES
(101, 1, 'HR System'),
(102, 2, 'Billing App'),
(103, 1, 'Payroll'),
(104, 4, 'CRM Tool');
SELECT
    e.Name,
    e.Email
FROM Employees e
LEFT JOIN Projects p
    ON e.EmployeeID = p.EmployeeID
WHERE p.EmployeeID IS NULL;
 
 
 