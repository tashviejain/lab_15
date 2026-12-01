#1: If someone who is not familiar with looks at it for 10 seconds, they will not be able to understand and could probably not state the key finding. The titles and labels need to be more clear.  

#2 Q1: Revenue by Region: Region [X] generated $[Y] in revnue, which is [Z]% above the average regional revenue.
#  Q2: Monthly Revenue Trend: Month [X] generated $[Y] in revenue, which is [Z]% above the average monthly revenue.
#  Q3: Order Size Distribution: The average order size was $[X], while the median order size was $[Y].
## I could not find the values, so I just put in X, Y, and Z.

#3: I think the hard part was choosing the right type of chart.

print("Exercise 1")

import pandas as pd

df = pd.read_csv("cleaned.csv", parse_dates=["order_date"])
print(df.groupby("region")["revenue"].sum().reset_index())
print(df["order_date"].dt.month)
print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"]
print(by_region.sort_values("aov", ascending=False))

by_region = (df.groupby("region")['revenue'].sum().reset_index().sort_values('revenue', ascending=False))

print(by_region)

# Q1: Revenue by Region
# Business Question: Which region generates the most revenue?
plt.figure(figsize=(10, 5))
plt.bar(df['region'], df['revenue'], color='#fbbf24')
plt.title('Revenue by Region')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.savefig("charts/q1_revnue_by_region.png", dpi=150) 
plt.show()

print("Exercise 2")

df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.month

monthly_revenue = df.groupby('month')['revenue'].sum().reindex(range(1, 13), fill_value=0)
# Q2: Monthly Revenue Trend
# Business Question: Which month has the highest revenue?
plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker='o')
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.xticks(range(1, 13))

plt.savefig('charts/q2_monthly_trend.png')
plt.show()

peak_month = monthly_revenue.idxmax()
average = monthly_revenue.mean()
percentage = ((monthly_revenue.max() - average) / average) * 100

print(f"Peak month: {peak_month}")
print(f"Peak month is {percentage:.2f}% above average.")

print("Exercise 3")
# Q3: Order Size Distribution
# Business Question: How are order revenues distributed?
plt.figure(figsize=(10, 5))
plt.hist(df['revenue'], bins=20)
plt.title('Order Size Distribution')
plt.xlabel('Revenue')
plt.ylabel('Frequency')

plt.savefig('charts/q3_order_distribution.png')
plt.show()

print("Median order size:", df['revenue'].median())
print("Mean order size:", df['revenue'].mean())

print("Exercise 4")
# Business question: Which product categories generate the most revenue?

category_revenue = df.groupby('category')['revenue'].sum().sort_values(ascending=False)
# Q4: TotalRevenue by Product Category
# Business Question: Which product categories generate the most revenue?
plt.figure(figsize=(10, 5))
category_revenue.plot(kind='bar')
plt.title('Total Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig('charts/q4_custom.png')
plt.show()

print("Exercise 5")
import seaborn as sns
import matplotlib.pyplot as plt

df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.month

monthly_revenue = df.groupby('month')['revenue'].sum().reindex(range(1, 13), fill_value=0).reset_index()

sns.lineplot(data=monthly_revenue, x='month', y='revenue', marker='o')

plt.title('Monthly Revenue Trend (Seaborn)')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.xticks(range(1, 13))

plt.savefig('charts/q2_monthly_trend.png')
plt.show()

print("Exercise 6")

region_summary = df.groupby('region').agg(
    total_revenue=('revenue', 'sum'),
    order_count=('revenue', 'count')
)

print(region_summary)

region_summary['average_order_value'] = region_summary['total_revenue'] / region_summary['order_count']

most_orders = region_summary['order_count'].idxmax()

highest_avg = region_summary['average_order_value'].idxmax()

print("Region with highest average order value:", highest_avg)

print("Exercise 7")
#done on each of the respective charts
