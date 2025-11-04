import pandas as pd

data  =  {
    "Product": ["Apples", "Bananas", "Oranges", "Grapes", "Mangoes"],
    "Quantity": [120, 150, 90, 110, 80],
    "Unit_Price": [1.20, 0.80, 1.00, 2.50, 1.75]
}

df = pd.DataFrame(data)
df["Total_sales"] = df["Quantity"] * df["Unit_Price"]

print("==== Sales Sumarry ====")
print(df)
print("\nTop 3 products by sales:")
print(df.nlargest(3, "Total_sales"))