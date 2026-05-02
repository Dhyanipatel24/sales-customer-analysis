import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('data/train.csv')

# Convert date column
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

# Total Sales
print("Total Sales:", df['Sales'].sum())

# Top Customers
top_customers = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head()
print("\nTop Customers:\n", top_customers)

# Sales by Region
region_sales = df.groupby('Region')['Sales'].sum()
print("\nSales by Region:\n", region_sales)

# Monthly Sales
df['Month'] = df['Order Date'].dt.month
monthly_sales = df.groupby('Month')['Sales'].sum()
print("\nMonthly Sales:\n", monthly_sales)

# Plot
monthly_sales.plot(kind='bar')
plt.title("Monthly Sales")

# Save graph
plt.savefig('outputs/monthly_sales.png')

plt.show()