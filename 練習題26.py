import pandas as pd

df = pd.read_csv('Grocery_Inventory_and_Sales_Dataset.csv')

df['Unit_Price'] = df['Unit_Price'].astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False).astype(float)
df['Stock_Quantity'] = pd.to_numeric(df['Stock_Quantity'], errors='coerce').fillna(0)
df['Sales_Volume'] = pd.to_numeric(df['Sales_Volume'], errors='coerce').fillna(0)

df['Total_Inventory_Value'] = df['Stock_Quantity'] * df['Unit_Price']
print("=== 1. Total Inventory Value per Product (Top 10) ===")
print(df[['Product_ID', 'Product_Name', 'Stock_Quantity', 'Unit_Price', 'Total_Inventory_Value']].head(10).to_string(index=False))

best_selling = df.loc[df['Sales_Volume'].idxmax()]
print("\n=== 2. Best-Selling Product ===")
print(f"Product ID: {best_selling['Product_ID']}")
print(f"Product Name: {best_selling['Product_Name']}")
print(f"Sales Volume: {best_selling['Sales_Volume']}")

df['Discounted_Revenue'] = (df['Sales_Volume'] * df['Unit_Price']) * 0.9
total_discounted_revenue = df['Discounted_Revenue'].sum()
print("\n=== 3. 10% Discounted Revenue (Top 10) ===")
print(df[['Product_ID', 'Product_Name', 'Sales_Volume', 'Unit_Price', 'Discounted_Revenue']].head(10).to_string(index=False))
print(f"\nTotal 10% Discounted Revenue (All Products): ${total_discounted_revenue:,.2f}")
