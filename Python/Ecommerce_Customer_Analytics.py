# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 13:43:18 2026

@author: HP
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns



# 1. Load data
df = pd.read_csv('-file-directory')

# 2. Quick check
print(df.info())
#print(df.isnull().sum())  
print(df.isnull().sum())
print(df.describe())
print(df.nunique()) # %% Step 3: Text Cleaning & Feature Engineering
# 1. Trim whitespace on text columns
text_cols = df.select_dtypes(include=['object', 'str']).columns
for col in text_cols:
    df[col] = df[col].str.strip()


# 2. Age brackets
df['age_group'] = pd.cut(
    df['age'],
    bins=[17, 25, 35, 45, 55, 70],
    labels=['18-25', '26-35', '36-45', '46-55', '56-70']
)

# 3. Account tenure buckets
df['tenure_group'] = pd.cut(
    df['account_age_days'],
    bins=[0, 180, 730, 1500, 2500],
    labels=['New (0-6m)', 'Growing (6m-2y)', 'Established (2-4y)', 'Loyal (4y+)']
)

# 4. Customer order count & repeat-buyer flag
df['customer_order_count'] = df.groupby('customer_id')['order_id'].transform('count')
df['is_repeat_customer'] = df['customer_order_count'] > 1

print("New shape:", df.shape)
print(df[['order_id', 'customer_id', 'age_group', 'tenure_group', 'customer_order_count', 'is_repeat_customer']].head())


text_cols = df.select_dtypes(include=['object', 'str']).columns

print("--- 1. Orders by Country ---")
print(df['country'].value_counts())



# Q1. What is the Total Number of Orders and Unique Customers?

# 1. Total Orders
total_orders = df['order_id'].nunique()

# 2. Unique Customers
unique_customers = df['customer_id'].nunique()
repeat_customers = (
    df.groupby('customer_id')['order_id']
    .nunique()
    .gt(1)
    .sum()
)

print("Total Orders:", total_orders)
print("Unique Customers:", unique_customers)
print("Repeat Customers:", repeat_customers)



# Q2: Orders by Customer Segment

segment_orders =(
    df.groupby('customer_segment')['order_id'].count().sort_values(ascending =False)
    
    
    )

print("Orders by Customer Segment:")
print(segment_orders)

segment_orders.plot(
    kind='bar',
    figsize=(9,5),
    title='Orders by Customer Segment'
)

plt.xlabel('Customer Segment')
plt.ylabel('Total Orders')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()





#Q3. What is the Average Age of Customers in Each Segment?

Average_ages = df.groupby('customer_segment')['age'].mean().sort_values(ascending = False)
print('Average Age of Customer')
print(Average_ages);


#Q4. Which Customer Segment Has the Oldest Accounts?
oldest_acc = df.groupby('customer_segment')['account_age_days'].mean().round(2).sort_values(ascending = False)
print('Oldest Account of Person')
print(oldest_acc)     






#Q5. What Is the Distribution of Customers by Age Group?
# Q5: Customer Distribution by Age Group

bins = [0, 25, 35, 45, 55, 100]

labels = ['Below 25', '25-35', '36-45', '46-55', 'Above 55']


df['age_group'] = pd.cut(
    df['age'],
    bins=bins,
    labels=labels,
    right=True
)

age_distribution = df['age_group'].value_counts().sort_index()

print("Customer Distribution by Age Group:")
print(age_distribution)


##Question 6: How many Repeat Customers are Present?


  
customer_orders = df.groupby('customer_id')['order_id'].nunique()
repeat_customers = (customer_orders > 1).sum()
one_time_customers = (customer_orders == 1).sum()
# Calculate percentages
total_customers = df['customer_id'].nunique()

repeat_percentage = (repeat_customers / total_customers) * 100
one_time_percentage = (one_time_customers / total_customers) * 100

# Display results
print("Total Unique Customers:", total_customers)

print("Repeat Customers:", repeat_customers)
print("Repeat Customers (%):", round(repeat_percentage, 2))

print("One-Time Customers:", one_time_customers)
print("One-Time Customers (%):", round(one_time_percentage, 2))

customer_types = pd.Series({
    'Repeat Customers': repeat_customers,
    'One-Time Customers': one_time_customers
})

plt.figure(figsize=(7, 7))

plt.pie(
    customer_types,
    labels=customer_types.index,
    autopct='%1.1f%%',
    startangle=90,
    wedgeprops={'width': 0.4}
)

plt.title('Repeat vs One-Time Customers')
plt.tight_layout()
plt.show()  


#Question 7: Which Country Generates the Highest Number of Orders

country_orders =(
    df.groupby('country')['order_id'].nunique().sort_values(ascending = False) 
)    ##Calculate percentge contribution 

country_percentange = (country_orders/country_orders.sum()
)*100


# Display results
country_analysis = pd.DataFrame({
    'Total_Orders': country_orders,
    'Percentage': country_percentange.round(2)
})
print(country_analysis)

plt.figure(figsize=(10, 6))

country_orders.sort_values().plot(
    kind='barh',
    title='Total Orders by Country'
)

plt.xlabel('Number of Orders')
plt.ylabel('Country')
plt.tight_layout()
plt.show()



##Contribution Percentage of country 


# Calculate total orders country-wise
country_orders = df.groupby('country')['order_id'].nunique()

# Calculate total orders
total_orders = df['order_id'].nunique()

# Calculate percentage contribution
country_contribution = (
    country_orders / total_orders
) * 100

# Create summary table
country_analysis = pd.DataFrame({
    'Total_Orders': country_orders,
    'Contribution_Percentage': country_contribution.round(2)
})

country_analysis = country_analysis.sort_values(
    by='Contribution_Percentage',
    ascending=False
)

print(country_analysis)

plt.figure(figsize=(10, 4))

plt.barh(
    ['Total Orders'],
    [100],
    color='lightgray'
)

left = 0

for country, percentage in country_analysis['Contribution_Percentage'].items():
    plt.barh(
        ['Total Orders'],
        [percentage],
        left=left,
        label=country
    )
    left += percentage

plt.xlabel('Percentage Contribution')
plt.title('Country-wise Order Contribution')
plt.legend(
    title='Country',
    bbox_to_anchor=(1.05, 1),
    loc='upper left'
)

plt.xlim(0, 100)
plt.tight_layout()
plt.show()





# Count orders by country and customer segment
country_segment = pd.crosstab(
    df['country'],
    df['customer_segment']
)

print("Country-wise Customer Segment Distribution:")
print(country_segment)

# Identify the dominant segment in each country
dominant_segment = country_segment.idxmax(axis=1)

# Create summary
dominant_analysis = pd.DataFrame({
    'Dominant_Segment': dominant_segment,
    'Order_Count': country_segment.max(axis=1)
})

print("\nDominant Customer Segment by Country:")
print(dominant_analysis)

country_segment.plot(
    kind='bar',
    stacked=True,
    figsize=(12, 6),
    colormap='tab20'
)

plt.title('Customer Segment Distribution by Country')
plt.xlabel('Country')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)
plt.legend(title='Customer Segment', bbox_to_anchor=(1.02, 1))
plt.tight_layout()
plt.show()



##Question 10: Which Country Has the Highest Average Customer Account Age?

# Calculate average account age country-wise
country_account_age = (
    df.groupby('country')['account_age_days']
    .mean()
    .sort_values(ascending=False)
)

# Round results to 2 decimal places
print("Average Customer Account Age by Country:")
print(country_account_age.round(2))

# Identify country with highest average account age
print("\nCountry with Highest Average Account Age:")
print(country_account_age.idxmax())

print("Average Account Age:",
      round(country_account_age.max(), 2), "days")
plt.figure(figsize=(10, 6))

data = country_account_age.sort_values()

plt.hlines(
    y=data.index,
    xmin=0,
    xmax=data.values
)

plt.plot(
    data.values,
    data.index,
    'o',
    markersize=9
)

plt.title('Average Customer Account Age by Country')
plt.xlabel('Average Account Age (Days)')
plt.ylabel('Country')

plt.tight_layout()
plt.show()






###Question 11: Which Platform Generates the Highest Number of Orders? 



# Count orders by platform
platform_orders = (
    df.groupby('platform')['order_id']
    .nunique()
    .sort_values(ascending=False)
)

# Calculate percentage contribution
platform_percentage = (
    platform_orders / platform_orders.sum()
) * 100

# Create summary table
platform_analysis = pd.DataFrame({
    'Total_Orders': platform_orders,
    'Percentage': platform_percentage.round(2)
})

print("Platform-wise Order Analysis:")
print(platform_analysis)


plt.figure(figsize=(7, 7))

plt.pie(
    platform_orders,
    labels=platform_orders.index,
    autopct='%1.1f%%',
    startangle=90,
    wedgeprops={'width': 0.4}
)

plt.title('Orders Distribution by Platform')
plt.tight_layout()
plt.show()


##Question 12: Which Device Type Is Most Frequently Used by Customers? 
# Count orders by device type
device_orders = (
    df.groupby('device_type')['order_id']
    .nunique()
    .sort_values(ascending=False)
)

# Calculate percentage contribution
device_percentage = (
    device_orders / device_orders.sum()
) * 100

# Create summary table
device_analysis = pd.DataFrame({
    'Total_Orders': device_orders,
    'Percentage': device_percentage.round(2)
})

print("Device-wise Order Analysis:")
print(device_analysis)



plt.figure(figsize=(8, 6))

plt.pie(
    device_orders,
    labels=device_orders.index,
    autopct='%1.1f%%',
    startangle=90,
    explode=[0.05] * len(device_orders)
)

plt.title('Order Distribution by Device Type')
plt.tight_layout()
plt.show()




###Question 13: Which Payment Method Is Most Popular Among Customers?
# Count orders by payment method
payment_orders = (
    df.groupby('payment_method')['order_id']
    .nunique()
    .sort_values(ascending=False)
)

# Calculate percentage contribution
payment_percentage = (
    payment_orders / payment_orders.sum()
) * 100

# Create summary table
payment_analysis = pd.DataFrame({
    'Total_Orders': payment_orders,
    'Percentage': payment_percentage.round(2)
})

print("Payment Method Analysis:")
print(payment_analysis)
plt.figure(figsize=(10, 6))

payment_orders.sort_values().plot(
    kind='barh',
    title='Orders by Payment Method'
)

plt.xlabel('Total Orders')
plt.ylabel('Payment Method')
plt.tight_layout()
plt.show()  


# Q14. Which Platform Has the Highest Preference for Buy Now Pay Later?

# Filter Buy Now Pay Later orders
bnpl_data = df[df['payment_method'] == 'Buy Now Pay Later']

# Count orders by platform
bnpl_platform = (
    bnpl_data.groupby('platform')['order_id']
    .nunique()
    .sort_values(ascending=False)
)

# Calculate percentage
bnpl_percentage = (bnpl_platform / bnpl_platform.sum()) * 100

# Create summary
bnpl_analysis = pd.DataFrame({
    'Total_Orders': bnpl_platform,
    'Percentage': bnpl_percentage.round(2)
})

print("Buy Now Pay Later Platform Analysis:")
print(bnpl_analysis)  


plt.figure(figsize=(9, 5))

bars = plt.bar(
    bnpl_analysis.index,
    bnpl_analysis['Total_Orders']
)

plt.bar_label(bars, fmt='%.0f', padding=4)

plt.title('Buy Now Pay Later Orders by Platform')
plt.xlabel('Platform')
plt.ylabel('Total Orders')

plt.tight_layout()
plt.show()




plt.figure(figsize=(9, 5))

bars = plt.bar(
    bnpl_analysis.index,
    bnpl_analysis['Total_Orders']
)

plt.bar_label(bars, fmt='%.0f', padding=4)

plt.title('Buy Now Pay Later Orders by Platform')
plt.xlabel('Platform')
plt.ylabel('Total Orders')
plt.tight_layout()
plt.show()   



#Q15. Which Device-Platform Combination Generates the Highest Orders?

# Device vs Platform Analysis

device_platform = pd.crosstab(
    df['device_type'],
    df['platform']
)

print("Device vs Platform Order Analysis:")
print(device_platform)  





plt.figure(figsize=(10, 6))

ax = sns.heatmap(
    device_platform,
    annot=True,
    fmt=',d',
    cmap='YlGnBu',
    linewidths=0.5
)

plt.title('Device vs Platform Order Analysis')
plt.xlabel('Platform')
plt.ylabel('Device Type')

plt.tight_layout()
plt.show()  

##Q16. Which Product Category Generates the Highest Number of Orders?  

# Q16: Product Category Order Analysis

category_analysis = df['product_category'].value_counts()

print("Product Category Order Analysis:")
print(category_analysis)

# Calculate percentage contribution
category_percentage = (
    df['product_category'].value_counts(normalize=True) * 100
).round(2)

print("\nCategory-wise Order Percentage:")
print(category_percentage)






plt.figure(figsize=(10, 6))

bars = plt.barh(
    category_analysis.index,
    category_analysis.values
)

plt.bar_label(bars, fmt='%.0f', padding=4)

plt.title('Total Orders by Product Category')
plt.xlabel('Total Orders')
plt.ylabel('Product Category')

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()


##What is the percentage contribution of each product category to total orders? 



# Q17: Product Category Percentage Contribution

category_share = (
    df['product_category']
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("Product Category Contribution (%):")
print(category_share)  

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 8))

wedges, texts, autotexts = plt.pie(
    category_share.values,
    labels=category_share.index,
    autopct='%1.1f%%',
    startangle=90,
    pctdistance=0.80,
    wedgeprops={'width': 0.40, 'edgecolor': 'white'}
)

plt.title('Product Category Contribution to Total Orders')

plt.tight_layout() 

# Q18: Customer Segment vs Product Category

segment_category = pd.crosstab(
    df['product_category'],
    df['customer_segment']
)

print("Customer Segment vs Product Category:")
print(segment_category)


ax = segment_category.plot(
    kind='bar',
    stacked=True,
    figsize=(13, 7)
)

# Add data labels
for container in ax.containers:
    ax.bar_label(
        container,
        label_type='center',
        fmt='%d',
        fontsize=8
    )

plt.title('Customer Segment vs Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Orders')
plt.xticks(rotation=45, ha='right')
plt.legend(title='Customer Segment')

plt.tight_layout()
plt.show()  

##Q19. Which Customer Segment Generates the Highest Orders in Each Country?  
# Q19: Country vs Customer Segment

country_segment = pd.crosstab(
    df['country'],
    df['customer_segment']
)

print("Country vs Customer Segment:")
print(country_segment)

print("\nDominant Customer Segment in Each Country:")

print(country_segment.idxmax(axis=1))  

ax = country_segment.plot(
    kind='bar',
    figsize=(12, 7),
    width=0.8
)

for container in ax.containers:
    ax.bar_label(
        container,
        fmt='%d',
        fontsize=7,
        padding=2
    )

plt.title('Customer Segment Orders Across Countries')
plt.xlabel('Country')
plt.ylabel('Total Orders')
plt.xticks(rotation=0)
plt.legend(title='Customer Segment')

plt.tight_layout()
plt.show()

# Q20: Country vs Product Category

country_category = pd.crosstab(
    df['country'],
    df['product_category']
)

print("Country vs Product Category:")
print(country_category)

print("\nMost Popular Product Category in Each Country:")

print(country_category.idxmax(axis=1))
plt.figure(figsize=(15, 7))

sns.heatmap(
    country_category,
    annot=True,
    fmt=',d',
    cmap='YlGnBu',
    linewidths=0.5
)

plt.title('Product Category Popularity Across Countries')
plt.xlabel('Product Category')
plt.ylabel('Country')

plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.show()



##Q21. Which Country Has the Highest Average Customer Age?
# Q21: Average Customer Age by Country

country_age = df.groupby('country')['age'].mean().sort_values(ascending=False)

print("Average Customer Age by Country:")
print(country_age.round(2))

plt.figure(figsize=(10, 6))

bars = plt.barh(
    country_age.index,
    country_age.values
)

plt.bar_label(bars, fmt='%.2f', padding=4)

plt.title('Average Customer Age Across Countries')
plt.xlabel('Average Age')
plt.ylabel('Country')

plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()


# Q22: Average Account Age by Country

country_account_age = (
    df.groupby('country')['account_age_days']
    .mean()
    .sort_values(ascending=False)
)

print("Average Account Age by Country:")
print(country_account_age.round(2)) 

plt.figure(figsize=(10, 6))

plt.hlines(
    y=country_account_age.index,
    xmin=0,
    xmax=country_account_age.values
)

plt.plot(
    country_account_age.values,
    country_account_age.index,
    'o',
    markersize=8
)

for country, value in country_account_age.items():
    plt.text(value + 2, country, f'{value:.2f}', va='center')

plt.title('Average Customer Account Age by Country')
plt.xlabel('Average Account Age (Days)')
plt.ylabel('Country')

plt.tight_layout()
plt.show() 


##Q23. Which Customer Segment Has the Highest Average Account Age?

# Q23: Average Account Age by Customer Segment

segment_account_age = (
    df.groupby('customer_segment')['account_age_days']
    .mean()
    .sort_values(ascending=False)
)

print("Average Account Age by Customer Segment:")
print(segment_account_age.round(2))  

plt.figure(figsize=(10, 6))

plt.hlines(
    y=segment_account_age.index,
    xmin=0,
    xmax=segment_account_age.values
)

plt.plot(
    segment_account_age.values,
    segment_account_age.index,
    'o',
    markersize=9
)

for segment, value in segment_account_age.items():
    plt.text(value + 5, segment, f'{value:.2f}', va='center')

plt.title('Average Account Age by Customer Segment')
plt.xlabel('Average Account Age (Days)')
plt.ylabel('Customer Segment')




plt.figure(figsize=(10, 6))

plt.hlines(
    y=segment_account_age.index,
    xmin=0,
    xmax=segment_account_age.values
)

plt.plot(
    segment_account_age.values,
    segment_account_age.index,
    'o',
    markersize=9
)

for segment, value in segment_account_age.items():
    plt.text(value + 5, segment, f'{value:.2f}', va='center')

plt.title('Average Account Age by Customer Segment')
plt.xlabel('Average Account Age (Days)')
plt.ylabel('Customer Segment')

plt.tight_layout()
plt.show()

plt.tight_layout()
plt.show()


###Q24. Which Customer Segment Has the Highest Average Age?

# Q24: Average Age by Customer Segment

segment_age = (
    df.groupby('customer_segment')['age']
    .mean()
    .sort_values(ascending=False)
)

print("Average Age by Customer Segment:")
print(segment_age.round(2))  


plt.figure(figsize=(10, 6))

bars = plt.bar(
    segment_age.index,
    segment_age.values
)

plt.bar_label(bars, fmt='%.2f', padding=4)

plt.title('Average Customer Age by Segment')
plt.xlabel('Customer Segment')
plt.ylabel('Average Age (Years)')

plt.tight_layout()
plt.show()  

### Q25: Unique Customers by Country

country_customers = (
    df.groupby('country')['customer_id']
    .nunique()
    .sort_values(ascending=False)
)

print("Unique Customers by Country:")
print(country_customers)

print("\nPercentage Contribution:")

country_percentage = (
    country_customers / country_customers.sum() * 100
)

print(country_percentage.round(2))

plt.figure(figsize=(10, 6))

bars = plt.barh(
    country_customers.index,
    country_customers.values
)

plt.bar_label(bars, fmt='%d', padding=4)

plt.title('Unique Customers Distribution by Country')
plt.xlabel('Number of Unique Customers')
plt.ylabel('Country')

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()

##Q26. Which Customer Segment Has the Highest Number of Unique Customers?  

# Q26: Unique Customers by Customer Segment

segment_customers = (
    df.groupby('customer_segment')['customer_id']
    .nunique()
    .sort_values(ascending=False)
)

print("Unique Customers by Segment:")
print(segment_customers)

print("\nPercentage Contribution:")

segment_percentage = (
    segment_customers / segment_customers.sum() * 100
)

print(segment_percentage.round(2))


plt.figure(figsize=(10, 6))

bars = plt.barh(
    segment_customers.index,
    segment_customers.values
)

plt.bar_label(bars, fmt='%d', padding=4)

plt.title('Unique Customers by Customer Segment')
plt.xlabel('Number of Unique Customers')
plt.ylabel('Customer Segment')

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()



#Q27. Which Payment Method Is Preferred by Each Customer Segment?  

# Q27: Payment Method vs Customer Segment

payment_segment = pd.crosstab(
    df['customer_segment'],
    df['payment_method']
)

print("Payment Method by Customer Segment:")
print(payment_segment)

print("\nMost Preferred Payment Method:")
print(payment_segment.idxmax(axis=1))

plt.figure(figsize=(12, 6))

sns.heatmap(
    payment_segment,
    annot=True,
    fmt=',d',
    cmap='YlGnBu'
)

plt.title('Payment Method Preference by Customer Segment')
plt.xlabel('Payment Method')
plt.ylabel('Customer Segment')

plt.tight_layout()
plt.show()


# Q28. Which Payment Method Generates the Highest Orders in Each Country?
# Q28: Payment Method by Country

country_payment = pd.crosstab(
    df['country'],
    df['payment_method']
)

print("Country vs Payment Method:")
print(country_payment)

print("\nMost Preferred Payment Method by Country:")
print(country_payment.idxmax(axis=1))



country_payment.plot(
    kind='bar',
    figsize=(13, 7),
    width=0.8
)

plt.title('Payment Method Preference Across Countries')
plt.xlabel('Country')
plt.ylabel('Number of Orders')
plt.xticks(rotation=0)
plt.legend(title='Payment Method')

plt.tight_layout()
plt.show()

# Q29. Which Country Has the Highest Average Number of Orders per Customer?
# Q29: Average Orders per Customer by Country

country_orders = (
    df.groupby('country')
    .agg(
        Total_Orders=('order_id', 'nunique'),
        Unique_Customers=('customer_id', 'nunique')
    )
)

country_orders['Orders_Per_Customer'] = (
    country_orders['Total_Orders'] /
    country_orders['Unique_Customers']
)

country_orders = country_orders.sort_values(
    by='Orders_Per_Customer',
    ascending=False
)

print("Orders per Customer by Country:")
print(country_orders.round(2)) 


plt.figure(figsize=(10, 6))

plt.hlines(
    y=country_orders.index,
    xmin=0,
    xmax=country_orders['Orders_Per_Customer']
)

plt.scatter(
    country_orders['Orders_Per_Customer'],
    country_orders.index,
    s=100
)

for country, value in country_orders['Orders_Per_Customer'].items():
    plt.text(value + 0.002, country, f'{value:.2f}', va='center')

plt.title('Average Orders per Customer by Country')
plt.xlabel('Orders per Customer')
plt.ylabel('Country')

plt.tight_layout()
plt.show()





# Q30. Which Customer Segment Has the Highest Average Orders per Customer?
# Q30: Average Orders per Customer by Segment

segment_orders = (
    df.groupby('customer_segment')
    .agg(
        Total_Orders=('order_id', 'nunique'),
        Unique_Customers=('customer_id', 'nunique')
    )
)

segment_orders['Orders_Per_Customer'] = (
    segment_orders['Total_Orders'] /
    segment_orders['Unique_Customers']
)

segment_orders = segment_orders.sort_values(
    by='Orders_Per_Customer',
    ascending=False
)

print("Orders per Customer by Segment:")
print(segment_orders.round(2)) 
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))

bars = plt.bar(
    segment_orders.index,
    segment_orders['Orders_Per_Customer']
)

plt.bar_label(bars, fmt='%.2f', padding=4)

plt.title('Average Orders per Customer by Segment')
plt.xlabel('Customer Segment')
plt.ylabel('Orders per Customer')

plt.tight_layout()
plt.show() 













































