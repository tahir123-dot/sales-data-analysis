import pandas as pd

# -----------------------------
# Load the dataset
# -----------------------------
salesData = pd.read_csv("Ecommerce Purchase.csv")

# Display top 10 rows of the Data


print("Ecommerce Purchase Data first 10 rows \n", salesData.head(10))
print("Ecommerce Purchase Data last 10 rows \n", salesData.tail(10))

print("Check Data type \n", salesData.dtypes)
print("Check Null Values \n", salesData.isnull().sum())
print("Check length of the columns \n", len(salesData.columns))

#find French People data with language
french = len(salesData[salesData['Language']=="fr"])

print("french data \n", french)


# find row who contain engineers

Engineers = salesData[salesData['Job'].str.contains('engineer', case=False)]

print("\n All Engineers \n", Engineers)