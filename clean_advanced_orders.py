
from pathlib import Path
import pandas as pd

# ============================================================
# ADVANCED PANDAS DATA CLEANING AND VALIDATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ORDERS_FILE = DATA_DIR / "orders.csv"
CUSTOMERS_FILE = DATA_DIR / "customers.csv"
PRODUCTS_FILE = DATA_DIR / "products.csv"

# ------------------------------------------------------------
# 1. LOAD DATA
# ------------------------------------------------------------

orders = pd.read_csv(ORDERS_FILE)
customers = pd.read_csv(CUSTOMERS_FILE)
products = pd.read_csv(PRODUCTS_FILE)

print("=" * 60)
print("ADVANCED ORDER DATA CLEANING")
print("=" * 60)

original_count = len(orders)
print(f"\nOriginal order records: {original_count}")

# ------------------------------------------------------------
# 2. STANDARDIZE COLUMN NAMES
# ------------------------------------------------------------

for df in [orders, customers, products]:
    df.columns = df.columns.str.strip().str.lower()

# Accept either product_name or product as the product name.
if "product_name" in products.columns:
    products = products.rename(
        columns={"product_name": "product"}
    )
elif "name" in products.columns:
    products = products.rename(
        columns={"name": "product"}
    )

# Check required columns.
required_order_columns = [
    "order_id", "order_date", "product_id",
    "customer_id", "quantity", "unit_price",
    "discount", "status"
]

required_customer_columns = [
    "customer_id", "region", "customer_type"
]

required_product_columns = [
    "product_id", "product", "category"
]

for column in required_order_columns:
    if column not in orders.columns:
        raise ValueError(f"Missing order column: {column}")

for column in required_customer_columns:
    if column not in customers.columns:
        raise ValueError(f"Missing customer column: {column}")

for column in required_product_columns:
    if column not in products.columns:
        raise ValueError(
            f"Missing product column: {column}. "
            f"Available columns: {products.columns.tolist()}"
        )

# ------------------------------------------------------------
# 3. REMOVE EXACT DUPLICATES
# ------------------------------------------------------------

duplicate_count = orders.duplicated().sum()

orders = orders.drop_duplicates().copy()

print(f"Exact duplicates removed: {duplicate_count}")

# ------------------------------------------------------------
# 4. STANDARDIZE DATA TYPES
# ------------------------------------------------------------

orders["order_id"] = pd.to_numeric(
    orders["order_id"], errors="coerce"
)

orders["quantity"] = pd.to_numeric(
    orders["quantity"], errors="coerce"
)

orders["unit_price"] = pd.to_numeric(
    orders["unit_price"], errors="coerce"
)

orders["discount"] = pd.to_numeric(
    orders["discount"], errors="coerce"
)

orders["status"] = (
    orders["status"].astype("string").str.strip().str.title()
)

# Parse both ISO dates and day-first slash dates.
orders["order_date"] = orders["order_date"].astype("string").str.strip()

orders["parsed_date"] = pd.NaT

iso_mask = orders["order_date"].str.contains(
    "-", na=False
)

slash_mask = orders["order_date"].str.contains(
    "/", na=False
)

orders.loc[iso_mask, "parsed_date"] = pd.to_datetime(
    orders.loc[iso_mask, "order_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

orders.loc[slash_mask, "parsed_date"] = pd.to_datetime(
    orders.loc[slash_mask, "order_date"],
    format="%d/%m/%Y",
    errors="coerce"
)

# ------------------------------------------------------------
# 5. IDENTIFY INVALID AND REVIEW RECORDS
# ------------------------------------------------------------

orders["cleaning_status"] = "valid"
orders["cleaning_reason"] = ""

def flag_records(mask, status, reason):
    """Apply a cleaning status and record the reason."""
    mask = mask.fillna(False)

    current = orders.loc[mask, "cleaning_status"]

    # Preserve an existing quarantine decision.
    if status == "review":
        mask = mask & (current == "valid")

    orders.loc[mask, "cleaning_status"] = status

    existing = orders.loc[mask, "cleaning_reason"]

    orders.loc[mask, "cleaning_reason"] = existing.apply(
        lambda value: reason if not value
        else value + "; " + reason
    )

# Invalid order IDs.
flag_records(
    orders["order_id"].isna(),
    "quarantine",
    "Missing or invalid order ID"
)

# Missing quantity: Order 3006.
flag_records(
    orders["quantity"].isna(),
    "quarantine",
    "Missing quantity - investigation required"
)

# Negative or zero quantity.
flag_records(
    orders["quantity"].notna() & (orders["quantity"] <= 0),
    "quarantine",
    "Quantity must be positive"
)

# Invalid unit price.
flag_records(
    orders["unit_price"].isna() | (orders["unit_price"] <= 0),
    "quarantine",
    "Missing or nonpositive unit price"
)

# Missing discount: Order 3007.
# Do not silently assume a zero discount.
flag_records(
    orders["discount"].isna(),
    "review",
    "Missing discount - business review required"
)

# Discount outside the valid range.
flag_records(
    orders["discount"].notna()
    & (
        (orders["discount"] < 0)
        | (orders["discount"] > 1)
    ),
    "quarantine",
    "Discount outside valid range of 0 to 1"
)

# Invalid dates.
flag_records(
    orders["parsed_date"].isna(),
    "quarantine",
    "Invalid or unparseable order date"
)

# Duplicate order IDs that are not exact duplicate rows.
duplicate_ids = (
    orders["order_id"].notna()
    & orders["order_id"].duplicated(keep="first")
)

flag_records(
    duplicate_ids,
    "quarantine",
    "Duplicate order ID"
)

# ------------------------------------------------------------
# 6. MERGE CUSTOMER AND PRODUCT INFORMATION
# ------------------------------------------------------------

customers = customers.drop_duplicates(
    subset=["customer_id"]
)

products = products.drop_duplicates(
    subset=["product_id"]
)

merged = orders.merge(
    customers,
    on="customer_id",
    how="left",
    indicator="customer_match",
    validate="many_to_one"
)

merged = merged.merge(
    products[["product_id", "product", "category"]],
    on="product_id",
    how="left",
    indicator="product_match",
    validate="many_to_one"
)

merged["customer_match"] = (
    merged["customer_match"] == "both"
)

merged["product_match"] = (
    merged["product_match"] == "both"
)

# ------------------------------------------------------------
# 7. CALCULATE VALIDATED REVENUE
# ------------------------------------------------------------

merged["gross_revenue"] = (
    merged["quantity"] * merged["unit_price"]
)

merged["net_revenue"] = (
    merged["gross_revenue"] * (1 - merged["discount"])
)

# Only valid completed transactions count as validated sales.
merged["revenue_status"] = "excluded"

valid_completed = (
    (merged["cleaning_status"] == "valid")
    & (merged["status"] == "Completed")
)

merged.loc[
    valid_completed,
    "revenue_status"
] = "included"

# Cancelled and returned orders are not included in
# completed-sales revenue in this exercise.
merged.loc[
    (merged["cleaning_status"] == "valid")
    & (merged["status"] == "Cancelled"),
    "revenue_status"
] = "cancelled"

merged.loc[
    (merged["cleaning_status"] == "valid")
    & (merged["status"] == "Returned"),
    "revenue_status"
] = "returned"

# ------------------------------------------------------------
# 8. CREATE OUTPUT DATASETS
# ------------------------------------------------------------

clean_orders = merged[
    merged["cleaning_status"] == "valid"
].copy()

quarantined_orders = merged[
    merged["cleaning_status"] == "quarantine"
].copy()

review_orders = merged[
    merged["cleaning_status"] == "review"
].copy()

# Overall sales: unknown product/customer references are
# retained if the transaction itself is otherwise valid.
overall_sales = merged[
    merged["revenue_status"] == "included"
].copy()

# Product reporting requires a matched product.
product_sales = overall_sales[
    overall_sales["product_match"]
].copy()

# Regional reporting requires a matched customer.
regional_sales = overall_sales[
    overall_sales["customer_match"]
].copy()

# ------------------------------------------------------------
# 9. CREATE BUSINESS SUMMARIES
# ------------------------------------------------------------

product_summary = (
    product_sales
    .groupby(["product", "category"], as_index=False)
    .agg(
        total_quantity=("quantity", "sum"),
        total_revenue=("net_revenue", "sum"),
        order_count=("order_id", "count")
    )
    .sort_values("total_revenue", ascending=False)
)

regional_summary = (
    regional_sales
    .groupby("region", as_index=False)
    .agg(
        total_revenue=("net_revenue", "sum"),
        order_count=("order_id", "count")
    )
    .sort_values("total_revenue", ascending=False)
)

# ------------------------------------------------------------
# 10. CREATE AUDIT LOG
# ------------------------------------------------------------

audit_log = merged[
    [
        "order_id",
        "cleaning_status",
        "cleaning_reason",
        "customer_match",
        "product_match",
        "revenue_status"
    ]
].copy()

# ------------------------------------------------------------
# 11. EXPORT RESULTS
# ------------------------------------------------------------

outputs = {
    "cleaned_orders.csv": clean_orders,
    "quarantined_orders.csv": quarantined_orders,
    "review_orders.csv": review_orders,
    "overall_sales.csv": overall_sales,
    "product_sales.csv": product_sales,
    "regional_sales.csv": regional_sales,
    "product_summary.csv": product_summary,
    "regional_summary.csv": regional_summary,
    "audit_log.csv": audit_log
}
for filename, dataframe in outputs.items():
    dataframe.to_csv(
        OUTPUT_DIR / filename,
        index=False
    )

# ------------------------------------------------------------
# 12. PRINT FINAL REPORT
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATA CLEANING SUMMARY")
print("=" * 60)

print(f"Original records: {original_count}")
print(f"Exact duplicates removed: {duplicate_count}")
print(f"Records after duplicate removal: {len(orders)}")

print(f"\nValid records: {len(clean_orders)}")
print(f"Quarantined records: {len(quarantined_orders)}")
print(f"Records requiring review: {len(review_orders)}")

print(
    "\nValidated completed sales records:",
    len(overall_sales)
)

print(
    "Overall validated revenue: $"
    f"{overall_sales['net_revenue'].sum():,.2f}"
)

print(
    "Product-reporting revenue: $"
    f"{product_sales['net_revenue'].sum():,.2f}"
)

print(
    "Regional-reporting revenue: $"
    f"{regional_sales['net_revenue'].sum():,.2f}"
)

print("\nProduct summary:")
print(product_summary.to_string(index=False))

print("\nRegional summary:")
print(regional_summary.to_string(index=False))

print("\nExported files:")
for filename in outputs:
    print(f"- output/{filename}")

print("\nAdvanced data cleaning completed successfully.")
