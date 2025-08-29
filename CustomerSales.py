import pandas as pd


# -----------------------------
# Load the dataset
# -----------------------------

data = pd.read_csv('sales_data_100.csv')
orginal = data
print("\nOriginal Data:\n", data)

# -----------------------------
# Data Cleaning & Type Conversion
# -----------------------------

print("\nChecking for Null Values:\n", data.isnull().sum())
print("\nChecking for Duplicates:\n", data.duplicated().sum())


# Convert data types
data['Date'] = pd.to_datetime(data['Date'])
data['Product'] = data['Product'].astype('string')
data['Category'] = data['Category'].astype('string')
data['PaymentMethod'] = data['PaymentMethod'].astype("string")



# Map fixed prices
fixed_prices = {
    "Tablet": 100,
    "Monitor": 200,
    "Mobile": 150,
    "Laptop": 300,
    "Headphones": 80
}

data["UnitPrice"] = data["Product"].map(fixed_prices)

# Calculate Total Amount per transaction
data["TotalAmount"] = data["Quantity"] * data["UnitPrice"]

print("\nData after Cleaning & TotalAmount Calculation:\n", data)

AfterCleaning = data


# -----------------------------
# Descriptive Statistics
# -----------------------------
descriptive_stats = {
    "Total Sales (Rs)": data['TotalAmount'].sum(),
    "Average Sales (Rs)": data['TotalAmount'].mean(),
    "Maximum Sale (Rs)": data['TotalAmount'].max(),
    "Minimum Sale (Rs)": data['TotalAmount'].min(),
    "Total Quantity Sold": data['Quantity'].sum(),
    "Average Quantity per Sale": data['Quantity'].mean()
}

descriptive_df = pd.DataFrame([descriptive_stats])
print("\nDescriptive Statistics:\n", descriptive_df)

# -----------------------------
# Monthly Sales Analysis
# -----------------------------

data["Month"] = data["Date"].dt.to_period("M")
monthly_sales = data.groupby("Month")["TotalAmount"].sum().reset_index()
monthly_sales.columns = ['Month', 'Monthly Sales']
print("\nMonthly Sales:\n", monthly_sales)


# -----------------------------
# Product Analysis
# -----------------------------
product_summary = data.groupby("Product").agg(
    Total_Quantity=('Quantity', 'sum'),
    Unit_Price=('UnitPrice', 'first')  # price is fixed per product
)


product_summary["Total_Sale_Rs"] = product_summary["Total_Quantity"] * product_summary["Unit_Price"]

top_5_products = product_summary.sort_values(by="Total_Sale_Rs", ascending=False).head(5)

max_quantity_product = product_summary["Total_Quantity"].idxmax()
max_quantity_value = product_summary["Total_Quantity"].max()

max_price_product = product_summary["Unit_Price"].idxmax()
max_price_value = product_summary["Unit_Price"].max()


print("\nProduct Summary:\n", product_summary)
print("\nTop 5 Products by Revenue:\n", top_5_products)
print(f"\nProduct with Max Quantity Sold: {max_quantity_product} ({max_quantity_value} units)")
print(f"Product with Highest Unit Price: {max_price_product} (Rs {max_price_value})")


# -----------------------------
# Export All Results to Excel
# -----------------------------


with pd.ExcelWriter('Sales_Analysis_Report.xlsx') as writer:
    orginal.to_excel(writer, sheet_name='Original Data', index=False)
    AfterCleaning.to_excel(writer, sheet_name="After Clean", index=False)
    descriptive_df.to_excel(writer, sheet_name='Descriptive_Stats', index=False)
    monthly_sales.to_excel(writer, sheet_name='Monthly_Sales', index=False)
    product_summary.to_excel(writer, sheet_name='Product_Analysis', index=True)
    top_5_products.to_excel(writer, sheet_name='Top_5_Products', index=True)

print("\n✅ All results exported to 'Sales_Analysis_Report.xlsx'")
