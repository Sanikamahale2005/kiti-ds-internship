
import pandas as pd
import numpy as np
from pathlib import Path

from loader import load_sales
from report import SalesReport


# Set the CSV file location
folder = Path(__file__).resolve().parent
file_path = folder / "data" / "sales_2025.csv"

# Get results from our SalesReport class
valid, rejected = load_sales(file_path)

report = SalesReport(valid)

# Read the same CSV file using Pandas
df = pd.read_csv(file_path)

# Convert columns into correct data types
df["order_id"] = pd.to_numeric(
    df["order_id"], errors="coerce"
)

df["quantity"] = pd.to_numeric(
    df["quantity"], errors="coerce"
)

df["price"] = pd.to_numeric(
    df["price"], errors="coerce"
)

df["date"] = pd.to_datetime(
    df["date"], format="%Y-%m-%d", errors="coerce"
)

# Remove spaces from text columns
for column in ["product", "category", "city"]:
    df[column] = df[column].astype("string").str.strip()

# Remove invalid records
df = df.dropna(
    subset=[
        "order_id", "date", "product",
        "category", "city", "quantity", "price"
    ]
)

df = df[
    (df["order_id"] > 0) &
    (df["order_id"] % 1 == 0) &
    (df["quantity"] >= 1) &
    (df["quantity"] <= 10) &
    (df["quantity"] % 1 == 0) &
    (df["price"] > 0) &
    (np.isfinite(df["price"])) &
    (df["product"] != "") &
    (df["category"] != "") &
    (df["city"] != "") &
    (df["date"].dt.year == 2025)
].copy()

# Calculate revenue for each order
df["revenue"] = (
    df["quantity"] * df["price"]
).round(2)

# Calculate results using Pandas
total_revenue = round(df["revenue"].sum(), 2)

category_sales = (
    df.groupby("category")["revenue"]
    .sum().round(2).to_dict()
)

city_sales = (
    df.groupby("city")["revenue"]
    .sum().round(2).to_dict()
)

average_order = (
    round(df["revenue"].mean(), 2)
    if not df.empty else 0.0
)

# Calculate monthly sales
df["month"] = df["date"].dt.month

monthly_sales = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .round(2)
    .to_numpy()
)


# Compare two revenue dictionaries
def compare_dict(first, second):

    if first.keys() != second.keys():
        return False

    for key in first:

        if not np.isclose(
            first[key], second[key],
            rtol=0, atol=0.001
        ):
            return False

    return True


# Compare Pandas and SalesReport results
checks = {
    "Total Revenue": np.isclose(
        total_revenue,
        report.total_revenue(),
        rtol=0, atol=0.001
    ),

    "Revenue by Category": compare_dict(
        category_sales,
        report.revenue_by("category")
    ),

    "Revenue by City": compare_dict(
        city_sales,
        report.revenue_by("city")
    ),

    "Average Order Value": np.isclose(
        average_order,
        report.average_order_value(),
        rtol=0, atol=0.001
    ),

    "Monthly Sales Trend": np.allclose(
        monthly_sales,
        report.monthly_trend(),
        rtol=0, atol=0.001
    )
}

# Display verification results
print("PANDAS VERIFICATION REPORT")
print("-" * 40)

print("Pandas Valid Records:", len(df))
print("Loader Valid Records:", len(valid))
print("Rejected Records:", len(rejected))

print()

passed = 0

for name, result in checks.items():

    if result:
        print(name + ": PASS")
        passed += 1

    else:
        print(name + ": FAIL")

print("-" * 40)

print("Tests Passed:", passed, "/", len(checks))

if passed == len(checks) and len(df) == len(valid):
    print("All results verified successfully!")

else:
    print("Some results do not match.")
