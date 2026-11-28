
import pandas as pd

orders = pd.read_csv("data/orders.csv")

# Parse ISO dates separately
iso_mask = orders["order_date"].str.contains("-", na=False)

orders["parsed_date"] = pd.NaT

orders.loc[iso_mask, "parsed_date"] = pd.to_datetime(
    orders.loc[iso_mask, "order_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Parse slash-separated dates as day/month/year
slash_mask = orders["order_date"].str.contains("/", na=False)

orders.loc[slash_mask, "parsed_date"] = pd.to_datetime(
    orders.loc[slash_mask, "order_date"],
    format="%d/%m/%Y",
    errors="coerce"
)

print("DATE CONVERSION RESULTS")
print("=" * 60)

print(
    orders[["order_date", "parsed_date"]].to_string(index=False)
)

print("\nUnparseable dates:", orders["parsed_date"].isna().sum())

print("\nMonthly date counts:")
print(
    orders["parsed_date"]
    .dt.to_period("M")
    .value_counts()
    .sort_index()
)
