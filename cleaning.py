import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

print("Original Dataset")
print(df.head())

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Convert Order Date to proper format
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Create Total Amount column
df["Total Amount"] = df["Quantity"] * df["Price"]

# Save cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)

print("Cleaning Completed Successfully!")
print(df.head())