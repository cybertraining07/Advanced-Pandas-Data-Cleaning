
from pathlib import Path
import pandas as pd

# ============================================================
# ADVANCED PANDAS - AUTOMATED DATA QUALITY TESTS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"

# ------------------------------------------------------------
# 1. LOAD OUTPUT FILES
# ------------------------------------------------------------

required_files = [
    "cleaned_orders.csv",
    "quarantined_orders.csv",
    "review_orders.csv",
    "overall_sales.csv",
    "product_sales.csv",
    "regional_sales.csv",
    "product_summary.csv",
    "regional_summary.csv",
    "audit_log.csv"
]

for filename in required_files:
    file_path = OUTPUT_DIR / filename
    assert file_path.exists(), f"Missing output file: {filename}"

cleaned = pd.read_csv(OUTPUT_DIR / "cleaned_orders.csv")
quarantined = pd.read_csv(OUTPUT_DIR / "quarantined_orders.csv")
review = pd.read_csv(OUTPUT_DIR / "review_orders.csv")
overall = pd.read_csv(OUTPUT_DIR / "overall_sales.csv")
product_sales = pd.read_csv(OUTPUT_DIR / "product_sales.csv")
regional_sales = pd.read_csv(OUTPUT_DIR / "regional_sales.csv")
product_summary = pd.read_csv(OUTPUT_DIR / "product_summary.csv")
regional_summary = pd.read_csv(OUTPUT_DIR / "regional_summary.csv")
audit = pd.read_csv(OUTPUT_DIR / "audit_log.csv")

passed = 0

def check(condition, message):
    """Run a test and report its result."""
    global passed

    assert condition, f"FAILED: {message}"

    passed += 1
    print(f"PASS: {message}")


print("=" * 60)
print("AUTOMATED DATA QUALITY TESTS")
print("=" * 60)

# ------------------------------------------------------------
# 2. VERIFY OUTPUT FILES
# ------------------------------------------------------------

check(
    all((OUTPUT_DIR / name).exists() for name in required_files),
    "All expected output files exist"
)

# ------------------------------------------------------------
# 3. VERIFY RECORD COUNTS
# ------------------------------------------------------------

check(len(cleaned) == 14, "Valid record count is 14")

check(len(quarantined) == 4, "Quarantined record count is 4")

check(len(review) == 1, "Review record count is 1")

check(len(audit) == 19, "Audit log contains 19 records")

# ------------------------------------------------------------
# 4. VERIFY MISSING QUANTITY
# ------------------------------------------------------------

check(
    3006 in quarantined["order_id"].values,
    "Order 3006 quarantined because quantity is missing"
)

# ------------------------------------------------------------
# 5. VERIFY MISSING DISCOUNT
# ------------------------------------------------------------

check(
    3007 in review["order_id"].values,
    "Order 3007 flagged for review"
)

# ------------------------------------------------------------
# 6. VERIFY UNKNOWN PRODUCT
# ------------------------------------------------------------

check(
    3013 in overall["order_id"].values,
    "Order 3013 retained in overall sales"
)

check(
    3013 not in product_sales["order_id"].values,
    "Order 3013 excluded from product reporting"
)

order_3013 = audit.loc[
    audit["order_id"] == 3013
].iloc[0]

check(
    not bool(order_3013["product_match"]),
    "Order 3013 correctly identified as unmatched product"
)

# ------------------------------------------------------------
# 7. VERIFY UNKNOWN CUSTOMER
# ------------------------------------------------------------

check(
    3014 in overall["order_id"].values,
    "Order 3014 retained in overall sales"
)

check(
    3014 not in regional_sales["order_id"].values,
    "Order 3014 excluded from regional reporting"
)

order_3014 = audit.loc[
    audit["order_id"] == 3014
].iloc[0]

check(
    not bool(order_3014["customer_match"]),
    "Order 3014 correctly identified as unmatched customer"
)

# ------------------------------------------------------------
# 8. VERIFY INVALID RECORDS
# ------------------------------------------------------------

for order_id in [3015, 3016, 3017]:
    check(
        order_id in quarantined["order_id"].values,
        f"Order {order_id} quarantined correctly"
    )

# ------------------------------------------------------------
# 9. VERIFY DUPLICATE REMOVAL
# ------------------------------------------------------------

check(
    (audit["order_id"] == 3018).sum() == 1,
    "Duplicate order 3018 appears only once"
)

# ------------------------------------------------------------
# 10. VERIFY SALES EXCLUSIONS
# ------------------------------------------------------------

excluded_orders = [3006, 3007, 3015, 3016, 3017]

for order_id in excluded_orders:
    check(
        order_id not in overall["order_id"].values,
        f"Order {order_id} excluded from validated sales"
    )

# ------------------------------------------------------------
# 11. VERIFY CANCELLED AND RETURNED ORDERS
# ------------------------------------------------------------

check(
    3004 not in overall["order_id"].values,
    "Cancelled order 3004 excluded from completed sales"
)

check(
    3011 not in overall["order_id"].values,
    "Returned order 3011 excluded from completed sales"
)

# ------------------------------------------------------------
# 12. VERIFY FINANCIAL CALCULATIONS
# ------------------------------------------------------------

calculated_revenue = overall["net_revenue"].sum()

check(
    abs(calculated_revenue - 12462.50) < 0.01,
    "Overall validated revenue equals $12,462.50"
)

product_revenue = product_sales["net_revenue"].sum()

check(
    abs(product_revenue - 11462.50) < 0.01,
    "Product reporting revenue equals $11,462.50"
)

regional_revenue = regional_sales["net_revenue"].sum()

check(
    abs(regional_revenue - 12177.50) < 0.01,
    "Regional reporting revenue equals $12,177.50"
)

# ------------------------------------------------------------
# 13. VERIFY SUMMARY TABLES
# ------------------------------------------------------------

check(
    not product_summary.empty,
    "Product summary contains data"
)

check(
    not regional_summary.empty,
    "Regional summary contains data"
)

# ------------------------------------------------------------
# 14. VERIFY NO DUPLICATE ORDER IDs IN OUTPUTS
# ------------------------------------------------------------

check(
    not overall["order_id"].duplicated().any(),
    "Overall sales contains no duplicate order IDs"
)

check(
    not product_sales["order_id"].duplicated().any(),
    "Product sales contains no duplicate order IDs"
)

check(
    not regional_sales["order_id"].duplicated().any(),
    "Regional sales contains no duplicate order IDs"
)

# ------------------------------------------------------------
# 15. FINAL TEST REPORT
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("AUTOMATED TEST RESULTS")
print("=" * 60)

print(f"Tests passed: {passed}")
print("All automated data quality tests completed successfully.")

print("=" * 60)
