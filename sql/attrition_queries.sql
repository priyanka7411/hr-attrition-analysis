-- HR ATTRITION ANALYSIS - SQL QUERIES
-- Purpose: Queries for HR team to extract attrition insights from database
-- ============================================================================

-- Query 1: Overall Attrition Statistics
-- Shows current attrition rate and counts
SELECT 
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS employees_stayed,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_rate
FROM employees;


-- Query 2: Attrition by Department
-- Identifies which departments have highest turnover
SELECT 
    Department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS left,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_rate,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 15000 AS cost
FROM employees
GROUP BY Department
ORDER BY attrition_rate DESC;


-- Query 3: High-Risk Employees (Low Salary + Overtime)
-- Employees most likely to leave based on risk factors
SELECT 
    EmployeeNumber,
    Age,
    Department,
    JobRole,
    MonthlyIncome,
    YearsAtCompany,
    OverTime,
    JobSatisfaction,
    WorkLifeBalance
FROM employees
WHERE MonthlyIncome < 3000 
    AND OverTime = 'Yes'
    AND Attrition = 'No'  -- Still with company
ORDER BY MonthlyIncome ASC, YearsAtCompany ASC;


-- Query 4: Salary Analysis by Attrition
-- Compare compensation between leavers and stayers
SELECT 
    Attrition,
    COUNT(*) AS employee_count,
    ROUND(AVG(MonthlyIncome), 2) AS avg_monthly_income,
    ROUND(AVG(MonthlyIncome) * 12, 2) AS avg_annual_income,
    MIN(MonthlyIncome) AS min_income,
    MAX(MonthlyIncome) AS max_income
FROM employees
GROUP BY Attrition;


-- Query 5: New Employees at Risk
-- Employees with <2 years tenure (high attrition group)
SELECT 
    EmployeeNumber,
    Age,
    Department,
    JobRole,
    MonthlyIncome,
    YearsAtCompany,
    JobSatisfaction,
    OverTime
FROM employees
WHERE YearsAtCompany <= 2
    AND Attrition = 'No'
ORDER BY YearsAtCompany ASC, MonthlyIncome ASC;


-- Query 6: Overtime Impact Analysis
-- Compare attrition rates with and without overtime
SELECT 
    OverTime,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS left,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_rate
FROM employees
GROUP BY OverTime;


-- Query 7: Job Satisfaction vs Attrition
-- Identify if low satisfaction predicts leaving
SELECT 
    JobSatisfaction,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS left,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_rate
FROM employees
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;


-- Query 8: Entry-Level Employees Analysis
-- Job Level 1 has highest attrition - identify at-risk
SELECT 
    EmployeeNumber,
    Age,
    Department,
    JobRole,
    MonthlyIncome,
    YearsAtCompany,
    JobSatisfaction,
    OverTime,
    WorkLifeBalance
FROM employees
WHERE JobLevel = 1
    AND Attrition = 'No'
    AND (MonthlyIncome < 3500 OR OverTime = 'Yes' OR JobSatisfaction <= 2)
ORDER BY MonthlyIncome ASC;


-- Query 9: Monthly Cost of Attrition
-- Calculate ongoing attrition costs
SELECT 
    STRFTIME('%Y-%m', hire_date) AS month,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 15000 AS monthly_cost
FROM employees
GROUP BY month
ORDER BY month DESC
LIMIT 12;


-- Query 10: Retention Success Metrics
-- Track employees who stayed despite risk factors
SELECT 
    Department,
    COUNT(*) AS stayed_despite_risk,
    ROUND(AVG(MonthlyIncome), 2) AS avg_income,
    ROUND(AVG(JobSatisfaction), 2) AS avg_satisfaction
FROM employees
WHERE Attrition = 'No'
    AND (OverTime = 'Yes' OR MonthlyIncome < 3500)
GROUP BY Department;