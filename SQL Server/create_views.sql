CREATE OR ALTER VIEW v_XPO_Quarterly_Comparison AS
WITH QuarterlyData AS (
    SELECT 
        -- تحويل النص إلى تاريخ حقيقي (Date) لضمان الترتيب الزمني الصحيح
        CAST(Period AS DATE) AS Period_Date,
        SUM(CASE WHEN CashFlow_Item='Operating Cash Flow' THEN Amount ELSE 0 END) AS Current_OpCF,
        SUM(CASE WHEN CashFlow_Item='Free Cash Flow' THEN Amount ELSE 0 END) AS Current_FCF
    FROM cashflow
    GROUP BY Period
)
SELECT 
    Period_Date,
    Current_OpCF,
    --   SQL ترتيب البيانات زمنياً قبل الربع السابق
    LAG(Current_OpCF) OVER (ORDER BY Period_Date) AS Previous_OpCF,
    
    (Current_OpCF - LAG(Current_OpCF) OVER (ORDER BY Period_Date)) AS OpCF_Change,
    
    CAST(((Current_OpCF - LAG(Current_OpCF) OVER (ORDER BY Period_Date)) / 
    NULLIF(LAG(Current_OpCF) OVER (ORDER BY Period_Date), 0)) * 100 AS DECIMAL(10,2)) AS Growth_Rate_Pct
FROM QuarterlyData;

SELECT * FROM v_XPO_Quarterly_Comparison;