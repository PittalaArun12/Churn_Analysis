-- Import data/telco_churn.csv as a table named telco (SQLite or MySQL)

-- 1. Overall churn rate
SELECT ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS churn_pct FROM telco;

-- 2. Churn by contract
SELECT Contract, COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS churn_pct
FROM telco GROUP BY Contract ORDER BY churn_pct DESC;

-- 3. Churn by tenure group
SELECT CASE WHEN tenure <= 12 THEN '0-12' WHEN tenure <= 24 THEN '13-24'
            WHEN tenure <= 48 THEN '25-48' ELSE '49-72' END AS tenure_group,
       ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS churn_pct
FROM telco GROUP BY 1 ORDER BY 1;

-- 4. Monthly revenue lost to churn
SELECT ROUND(SUM(MonthlyCharges), 0) AS lost_monthly_revenue FROM telco WHERE Churn='Yes';
