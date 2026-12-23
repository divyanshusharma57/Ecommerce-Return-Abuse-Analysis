Create Database  Sales_db;
use Sales_db;

SELECT
    COUNT(*)                                                AS total_orders,
    COUNT(DISTINCT customer_id)                             AS unique_customers,
    COUNT(*) - COUNT(DISTINCT customer_id)                  AS repeat_order_volume,
    ROUND(
        (COUNT(*) - COUNT(DISTINCT customer_id)) * 100.0 / COUNT(*),
        2
    )                                                       AS repeat_order_pct,
    ROUND(AVG(age), 1)                                      AS avg_customer_age,
    ROUND(AVG(account_age_days), 1)                         AS avg_account_age_days
FROM Sales;




#Ques-2How many total orders come from each customer loyalty segment (New, Bronze, Silver, Gold, Platinum), and which segment generates the highest share of orders?

SELECT
    customer_segment,
    COUNT(*) AS total_orders,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Sales), 2) AS pct_share
FROM Sales
GROUP BY customer_segment
ORDER BY total_orders DESC;








#Which product categories generate the most orders, and what percentage of total order volume does each category represent?
SELECT
    product_category,
    COUNT(*) AS total_orders,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Sales), 2) AS pct_share
FROM Sales
GROUP BY product_category
ORDER BY total_orders DESC; 


#Ques-5   Which payment methods are most frequently used by customers, and what percentage of total orders does each payment method account for? 



SELECT
    payment_method,
    COUNT(*) AS total_orders,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Sales), 2) AS pct_share
FROM Sales
GROUP BY payment_method
ORDER BY total_orders DESC;

#Which shopping platform (Mobile App, Tablet App, Web Browser) and device type combination drives the highest number of orders?



SELECT
    platform,
    device_type,
    COUNT(*) AS total_orders,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Sales), 2) AS pct_share
FROM Sales
GROUP BY platform, device_type
ORDER BY total_orders DESC;




#How are orders distributed across different customer age brackets (18-25, 26-35, 36-45, 46-55, 56-70), and which age group places the most orders?

#Ques -7How are orders distributed across different account tenure cohorts (New (0-6m), Growing (6m-2y), Established (2-4y), Loyal (4y+)), 
#and do newer or longer-tenured accounts drive more order volume?  
USE Sales_db;

SELECT
    CASE
        WHEN account_age_days <= 180  THEN 'New (0-6m)'
        WHEN account_age_days <= 730  THEN 'Growing (6m-2y)'
        WHEN account_age_days <= 1460 THEN 'Established (2-4y)'
        ELSE 'Loyal (4y+)'
    END AS tenure_group,
    COUNT(*) AS total_orders,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Sales), 2) AS pct_share
FROM Sales
GROUP BY tenure_group
ORDER BY total_orders DESC;  



#What is the average customer age and average account age (in days) for each country, and which country has the oldest vs. newest average customer accounts?  
 

SELECT
    country,
    COUNT(*)                        AS total_orders,
    ROUND(AVG(age), 1)              AS avg_customer_age,
    ROUND(AVG(account_age_days), 1) AS avg_account_age_days,
    MIN(account_age_days)           AS min_account_age_days,
    MAX(account_age_days)           AS max_account_age_days
FROM Sales
GROUP BY country
ORDER BY avg_account_age_days DESC;
 
 
 
 #What percentage of orders in each country use high-risk or alternative payment methods
 #(Crypto, Gift Card, or Buy Now Pay Later) compared to standard payment methods (Credit Card, Debit Card, PayPal)
 

SELECT
    country,
    COUNT(*) AS total_orders,
    SUM(
        CASE
            WHEN payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1
            ELSE 0
        END
    ) AS high_risk_orders,
    ROUND(
        SUM(
            CASE
                WHEN payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS high_risk_pct
FROM Sales
GROUP BY country
ORDER BY high_risk_pct DESC;
 
 #Do repeat customers (2+ orders) use high-risk or alternative payment methods (Crypto, Gift Card, Buy Now Pay Later) at a higher rate than one-time customers? 

WITH customer_order_counts AS (
    SELECT
        customer_id,
        COUNT(*) AS total_customer_orders,
        CASE
            WHEN COUNT(*) > 1 THEN 'Repeat Customer'
            ELSE 'One-Time Customer'
        END AS customer_type
    FROM Sales
    GROUP BY customer_id
)
SELECT
    c.customer_type,
    COUNT(s.order_id) AS total_orders,
    SUM(
        CASE
            WHEN s.payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1
            ELSE 0
        END
    ) AS high_risk_orders,
    ROUND(
        SUM(
            CASE
                WHEN s.payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(s.order_id),
        2
    ) AS high_risk_pct
FROM Sales s
JOIN customer_order_counts c
    ON s.customer_id = c.customer_id
GROUP BY c.customer_type
ORDER BY high_risk_pct DESC;
 
 
 #Ques-11   Within each customer_segment (New, Bronze, Silver, Gold, Platinum), what is the minimum, average, and maximum account_age_days? 
 #Are there accounts labeled as New that actually have very old account ages—a potential segmentation or data-quality anomaly?
 
 

SELECT
    customer_segment,
    COUNT(*)                        AS total_orders,
    MIN(account_age_days)           AS min_account_age_days,
    ROUND(AVG(account_age_days), 1) AS avg_account_age_days,
    MAX(account_age_days)           AS max_account_age_days,
    SUM(CASE WHEN account_age_days > 365 THEN 1 ELSE 0 END) AS orders_over_1yr_old
FROM Sales
GROUP BY customer_segment
ORDER BY avg_account_age_days ASC;






#Which repeat customers (2+ orders) place orders using multiple different devices,
# payment methods, or countries—a key behavioral signal for account sharing, credential stuffing, or return abuse?  




SELECT
    customer_id,
    COUNT(*)                        AS total_orders,
    COUNT(DISTINCT device_type)     AS distinct_devices,
    COUNT(DISTINCT platform)        AS distinct_platforms,
    COUNT(DISTINCT payment_method)  AS distinct_payments,
    COUNT(DISTINCT country)         AS distinct_countries
FROM Sales
GROUP BY customer_id
HAVING COUNT(*) >= 2
   AND (
       COUNT(DISTINCT device_type) > 1
       OR COUNT(DISTINCT payment_method) > 1
       OR COUNT(DISTINCT country) > 1
   )
ORDER BY total_orders DESC, distinct_countries DESC, distinct_payments DESC
LIMIT 25;



##Ques -13  How does payment method usage shift across customer age brackets (18-25, 26-35, 36-45, 46-55, 56-70)
#—do younger customers rely more on BNPL and Crypto compared to older age groups?




SELECT
    CASE
        WHEN age BETWEEN 18 AND 25 THEN '18-25'
        WHEN age BETWEEN 26 AND 35 THEN '26-35'
        WHEN age BETWEEN 36 AND 45 THEN '36-45'
        WHEN age BETWEEN 46 AND 55 THEN '46-55'
        ELSE '56-70'
    END AS age_group,
    COUNT(*) AS total_orders,
    ROUND(SUM(CASE WHEN payment_method = 'Credit Card' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)       AS credit_card_pct,
    ROUND(SUM(CASE WHEN payment_method = 'Debit Card' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)        AS debit_card_pct,
    ROUND(SUM(CASE WHEN payment_method = 'PayPal' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)            AS paypal_pct,
    ROUND(SUM(CASE WHEN payment_method = 'Buy Now Pay Later' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS bnpl_pct,
    ROUND(SUM(CASE WHEN payment_method = 'Gift Card' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)         AS gift_card_pct,
    ROUND(SUM(CASE WHEN payment_method = 'Crypto' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)            AS crypto_pct
FROM Sales
GROUP BY age_group
ORDER BY age_group;





#Which product categories have the highest percentage of orders paid with high-risk or alternative payment methods 
#(Crypto, Gift Card, Buy Now Pay Later), and how does each category compare against the overall store average? 

WITH overall_avg AS (
    SELECT
        ROUND(
            SUM(CASE WHEN payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1 ELSE 0 END) * 100.0
            / COUNT(*),
            2
        ) AS store_high_risk_pct
    FROM Sales
)
SELECT
    s.product_category,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN s.payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1 ELSE 0 END) AS high_risk_orders,
    ROUND(
        SUM(CASE WHEN s.payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS category_high_risk_pct,
    o.store_high_risk_pct,
    ROUND(
        (SUM(CASE WHEN s.payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1 ELSE 0 END) * 100.0 / COUNT(*))
        - o.store_high_risk_pct,
        2
    ) AS variance_vs_avg
FROM Sales s
CROSS JOIN overall_avg o
GROUP BY s.product_category, o.store_high_risk_pct
ORDER BY variance_vs_avg DESC;



##Which combinations of platform and device_type have the highest share of orders using high-risk or 
##alternative payment methods (Crypto, Gift Card, Buy Now Pay Later), and how many total orders does each pairing contribute?



SELECT
    platform,
    device_type,
    COUNT(*) AS total_orders,
    SUM(
        CASE
            WHEN payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1
            ELSE 0
        END
    ) AS high_risk_orders,
    ROUND(
        SUM(
            CASE
                WHEN payment_method IN ('Crypto', 'Gift Card', 'Buy Now Pay Later') THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS high_risk_pct
FROM Sales
GROUP BY platform, device_type
ORDER BY high_risk_pct DESC, total_orders DESC;