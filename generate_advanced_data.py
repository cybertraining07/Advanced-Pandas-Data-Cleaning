
import pandas as pd
from pathlib import Path

data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

# -----------------------------------------
# ORDERS DATA
# -----------------------------------------

orders = [
    [3001, "2026-07-02", "P01", "C01", 2, 1200, 0.10, "Completed"],
    [3002, "2026-07-04", "P02", "C02", 3, 300, 0.05, "Completed"],
    [3003, "04/07/2026", "P03", "C01", 5, 75, 0, "Completed"],
    [3004, "2026-07-08", "P01", "C03", 1, 1200, 0.15, "Cancelled"],
    [3005, "2026-07-11", "P04", "C02", 4, 25, 0, "Completed"],
    [3006, "2026-07-14", "P02", "C03", None, 300, 0.10, "Completed"],
    [3007, "2026-07-17", "P03", "C01", 6, 75, None, "Completed"],
    [3008, "2026-07-20", "P01", "C04", 2, 1200, 0.05, "Completed"],
    [3009, "2026-08-01", "P02", "C02", 2, 300, 0, "Completed"],
    [3010, "2026-08-03", "P04", "C03", 10, 25, 0.10, "Completed"],
    [3011, "2026-08-05", "P03", "C01", 4, 75, 0.05, "Returned"],
    [3012, "2026-08-09", "P01", "C02", 3, 1200, 0.10, "Completed"],
    [3013, "2026-08-12", "P99", "C03", 2, 500, 0, "Completed"],
    [3014, "2026-08-15", "P02", "C99", 1, 300, 0.05, "Completed"],
    [3015, "2026-08-18", "P04", "C01", -3, 25, 0, "Completed"],
    [3016, "2026-08-21", "P03", "C02", 8, 75, 1.20, "Completed"],
    [3017, "2026-08-24", "P01", "C03", 1, -1200, 0.10, "Completed"],
    [3018, "2026-08-27", "P02", "C04", 4, 300, 0, "Completed"],
    [3018, "2026-08-27", "P02", "C04", 4, 300, 0, "Completed"],
    [3019, "31/08/2026", "P04", "C02", 6, 25, 0.05, "Completed"],
]

orders_df = pd.DataFrame(
    orders,
    columns=[
        "order_id", "order_date", "product_id",
        "customer_id", "quantity", "unit_price",
        "discount", "status"
    ]
)

orders_df.to_csv(data_dir / "orders.csv", index=False)

# -----------------------------------------
# CUSTOMERS DATA
# -----------------------------------------

customers = [
    ["C01", "Ontario", "Business"],
    ["C02", "Quebec", "Individual"],
    ["C03", "Alberta", "Business"],
    ["C04", "British Columbia", "Individual"],
    ["C05", "Manitoba", "Business"],
]

customers_df = pd.DataFrame(
    customers,
    columns=["customer_id", "region", "customer_type"]
)

customers_df.to_csv(data_dir / "customers.csv", index=False)

# -----------------------------------------
# PRODUCTS DATA
# -----------------------------------------

products = [
    ["P01", "Laptop", "Electronics", 1200],
    ["P02", "Monitor", "Electronics", 300],
    ["P03", "Keyboard", "Accessories", 75],
    ["P04", "Mouse", "Accessories", 25],
]

products_df = pd.DataFrame(
    products,
    columns=["product_id", "product_name", "category", "standard_price"]
)

products_df.to_csv(data_dir / "products.csv", index=False)

print("Advanced assessment datasets created.")
print("Orders:", orders_df.shape)
print("Customers:", customers_df.shape)
print("Products:", products_df.shape)
