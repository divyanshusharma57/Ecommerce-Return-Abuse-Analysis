# E-commerce Customer Analytics – SQL Analysis

## 📌 Project Overview

This folder contains the SQL analysis of the E-commerce Customer Analytics project.

The project uses MySQL to analyse customer demographics, purchasing patterns, customer segmentation, payment preferences, product categories, and potential risk indicators.

SQL queries are designed to extract meaningful business insights and identify unusual customer behaviour patterns that may require further investigation.

## 🎯 Project Objectives

- Analyse overall customer and order statistics.
- Evaluate customer loyalty segments.
- Identify popular product categories.
- Understand payment method preferences.
- Analyse country-wise customer behaviour.
- Examine platform and device combinations.
- Identify repeat customer behaviour.
- Explore alternative payment method patterns.
- Investigate potential behavioural risk indicators.

## 🛠️ Technologies Used

- MySQL 8.0
- MySQL Workbench
- SQL

## 📊 Database Information

| Description | Details |
|---|---|
| Database Name | Sales_db |
| Main Table | Sales |
| Query Language | SQL |
| Database Tool | MySQL 8.0 |

## 🔍 SQL Analysis – Business Questions

The SQL analysis covers the following business areas:

### 1. Customer Overview
- Total orders and unique customers.
- Repeat order volume and percentage.
- Average customer age.
- Average customer account age.

### 2. Customer Segmentation Analysis
- Orders by customer loyalty segment.
- Percentage contribution of each segment.
- Account age analysis by customer segment.
- Identification of potential segmentation anomalies.

### 3. Product Category Analysis
- Orders by product category.
- Percentage contribution of each category.
- Alternative payment usage across product categories.
- Comparison against overall store averages.

### 4. Payment Method Analysis
- Most frequently used payment methods.
- Alternative payment method usage by country.
- Payment preferences across customer age groups.
- Payment method preferences by customer segment.

### 5. Country-wise Analysis
- Customer account age by country.
- Average customer age by country.
- Country-wise order distribution.
- Payment method preferences across countries.

### 6. Platform & Device Analysis
- Orders by platform and device type.
- Platform-device combinations.
- Alternative payment usage across different platforms and devices.

### 7. Customer Behaviour & Risk Analysis
- Repeat customers versus one-time customers.
- Alternative payment usage among repeat customers.
- Customers using multiple devices.
- Customers using multiple payment methods.
- Customers placing orders across multiple countries.

## 💡 SQL Concepts Used

The project demonstrates practical implementation of:

- SELECT Statements
- WHERE Conditions
- GROUP BY
- ORDER BY
- Aggregate Functions (COUNT, AVG, MIN, MAX, SUM)
- DISTINCT
- CASE Statements
- Common Table Expressions (CTEs)
- JOIN Operations
- Subqueries
- Conditional Aggregation
- HAVING Clause
- Percentage Calculations

## ⚙️ How to Run the Project

### Step 1: Install MySQL

Install MySQL Server and MySQL Workbench.

### Step 2: Create the Database

Execute the following SQL commands:

```sql
CREATE DATABASE Sales_db;

USE Sales_db;
```

### Step 3: Import the Dataset

Import the CSV dataset into MySQL and create a table named:

`Sales`

Ensure the table columns match the SQL queries.

### Step 4: Open SQL File

Open:

`Ecommerce_Customer_Analytics.sql`

in MySQL Workbench.

### Step 5: Execute Queries

Execute the queries individually or section by section to explore the business insights.

## 📌 Important Note

The alternative payment category used in this analysis includes Crypto, Gift Card, and Buy Now Pay Later.

These are analytical categories defined for this project and should not independently be treated as evidence of fraudulent activity or return abuse.

## 🏁 Conclusion

This SQL project demonstrates how SQL can be used to analyse large-scale e-commerce customer data, understand purchasing behaviour, evaluate customer segments, and investigate potential behavioural risk indicators.

The analysis supports data-driven business decision-making through structured SQL queries.

---

**Project Category:** Data Analytics

**Database:** MySQL 8.0

**Tools:** MySQL Workbench
