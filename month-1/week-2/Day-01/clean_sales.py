import csv
import json
from datetime import datetime


def log_message(message):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("run_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(f"[{now}] {message}\n")


def safe_divide(a, b):
    if b == 0:
        log_message("WARNING: Division by zero occurred while calculating average.")
        return None
    return round(a / b, 2)


def read_sales_data(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)
    except FileNotFoundError:
        print(f"Error: '{filename}' not found. Please check the file path.")
        log_message(f"ERROR: File '{filename}' not found.")
        return None


def validate_and_process(records):
    clean_records = []
    rejected_records = []

    for row_num, row in enumerate(records, start=2):
        try:
            if not row["order_id"].strip() or not row["product"].strip() or not row["category"].strip() or not row["city"].strip():
                raise ValueError("Missing text value (city, product, or category is blank)")

            if row["quantity"].strip() == "" or row["unit_price"].strip() == "":
                raise ValueError("Blank quantity or unit_price")

            qty = int(row["quantity"])
            price = float(row["unit_price"])

            if qty <= 0:
                raise ValueError("Quantity must be greater than 0")
            if price <= 0:
                raise ValueError("Unit price cannot be zero or negative")

            revenue = round(qty * price, 2)
            row["quantity"] = qty
            row["unit_price"] = price
            row["revenue"] = revenue
            clean_records.append(row)

        except ValueError as e:
            bad_row = dict(row)
            bad_row["reason"] = f"Row {row_num}: {e}"
            rejected_records.append(bad_row)

    return clean_records, rejected_records


def save_csv_files(clean_records, rejected_records):
    clean_fields = ["order_id", "date", "product", "category", "quantity", "unit_price", "city", "revenue"]
    with open("sales_clean.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=clean_fields)
        writer.writeheader()
        writer.writerows(clean_records)

    rejected_fields = ["order_id", "date", "product", "category", "quantity", "unit_price", "city", "reason"]
    with open("sales_rejected.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rejected_fields)
        writer.writeheader()
        writer.writerows(rejected_records)


def generate_summary(clean_records):
    category_revenue = {}
    city_revenue = {}
    city_order_count = {}

    for row in clean_records:
        cat = row["category"]
        city = row["city"]
        rev = row["revenue"]

        category_revenue[cat] = round(category_revenue.get(cat, 0) + rev, 2)
        city_revenue[city] = round(city_revenue.get(city, 0) + rev, 2)
        city_order_count[city] = city_order_count.get(city, 0) + 1

    city_avg_order_value = {}
    for city, total_rev in city_revenue.items():
        count = city_order_count.get(city, 0)
        city_avg_order_value[city] = safe_divide(total_rev, count)

    summary_data = {
        "total_revenue_by_category": category_revenue,
        "total_revenue_by_city": city_revenue,
        "average_order_value_by_city": city_avg_order_value
    }

    with open("summary.json", "w", encoding="utf-8") as f:
        json.dump(summary_data, f, indent=2)


def main():
    log_message("Program execution started.")
    records = read_sales_data("sales_raw.csv")

    if records is None:
        return

    print(f"Total records read: {len(records)}")
    print("\nFirst 5 records from sales_raw.csv:")
    for rec in records[:5]:
        print(rec)

    clean_records, rejected_records = validate_and_process(records)
    save_csv_files(clean_records, rejected_records)
    generate_summary(clean_records)

    print(f"\nValid records saved to sales_clean.csv: {len(clean_records)}")
    print(f"Invalid records saved to sales_rejected.csv: {len(rejected_records)}")
    print("Summary saved to summary.json")

    log_message(f"Completed successfully. Valid: {len(clean_records)}, Rejected: {len(rejected_records)}.")


if __name__ == "__main__":
    main()
