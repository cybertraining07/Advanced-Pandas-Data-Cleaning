
import pandas as pd

# Load datasets
orders = pd.read_csv("data/orders.csv")
customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")

datasets = {
    "ORDERS": orders,
    "CUSTOMERS": customers,
    "PRODUCTS": products
}

for name, df in datasets.items():

    print("\n" + "=" * 60)
    print(f"                 {name} DATASET")
    print("=" * 60)

    print("\n1. DATASET DIMENSIONS")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("\n2. COLUMN NAMES")
    print(df.columns.tolist())

    print("\n3. DATA TYPES")
    print(df.dtypes)

    print("\n4. MISSING VALUES")
    print(df.isnull().sum())

    print("\n5. DUPLICATE RECORDS")
    print("Exact duplicate rows:", df.duplicated().sum())

    print("\n6. SAMPLE RECORDS")
    print(df.head())

# -----------------------------------------
# Additional order-specific investigation
# -----------------------------------------

print("\n" + "=" * 60)
print("             ORDER DATA INVESTIGATION")
print("=" * 60)

print("\n7. DUPLICATE ORDER IDs")
print(
    orders[orders.duplicated("order_id", keep=False)]
)

print("\n8. ORDER STATUS COUNTS")
print(orders["status"].value_counts(dropna=False))

print("\n9. NUMERIC DATA SUMMARY")
print(
    orders[["quantity", "unit_price", "discount"]]
    .describe()
)

print("\n10. INVALID NUMERIC VALUES")

print(
    "Non-positive quantities:",
    ((orders["quantity"] <= 0) | orders["quantity"].isna()).sum()
)

print(
    "Non-positive prices:",
    ((orders["unit_price"] <= 0) | orders["unit_price"].isna()).sum()
)

print(
    "Discounts outside 0 to 1:",
    (
        (orders["discount"] < 0)
        | (orders["discount"] > 1)
        | orders["discount"].isna()
    ).sum()
)

print("\n11. ORDER DATE VALUES")
print(orders["order_date"].to_string(index=False))

print("\nInspection completed.")
