
import csv
import math
from datetime import datetime
from pathlib import Path


def load_sales(file_path):

    # Lists for valid and rejected records
    valid_records = []
    rejected_records = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:
                # Convert values into correct data types
                order_id = int(row["order_id"])
                quantity = int(row["quantity"])
                price = float(row["price"])

                date = datetime.strptime(
                    row["date"], "%Y-%m-%d"
                )

                # Validate order ID
                if order_id <= 0:
                    raise ValueError("Invalid order ID")

                # Validate date
                if date.year != 2025:
                    raise ValueError("Invalid year")

                # Validate product
                if not row["product"].strip():
                    raise ValueError("Product is missing")

                # Validate category
                if not row["category"].strip():
                    raise ValueError("Category is missing")

                # Validate city
                if not row["city"].strip():
                    raise ValueError("City is missing")

                # Validate quantity
                if quantity < 1 or quantity > 10:
                    raise ValueError("Invalid quantity")

                # Validate price
                if not math.isfinite(price) or price <= 0:
                    raise ValueError("Invalid price")

                # Create a clean sales record
                record = {
                    "order_id": order_id,
                    "date": date.strftime("%Y-%m-%d"),
                    "product": row["product"].strip(),
                    "category": row["category"].strip(),
                    "city": row["city"].strip(),
                    "quantity": quantity,
                    "price": price,
                    "revenue": round(quantity * price, 2)
                }

                valid_records.append(record)

            except (ValueError, KeyError, TypeError, AttributeError) as error:

                # Store invalid records with rejection reason
                rejected_records.append({
                    "record": row,
                    "reason": str(error)
                })

    return valid_records, rejected_records


# Test the loader
if __name__ == "__main__":

    folder = Path(__file__).resolve().parent
    file_path = folder / "data" / "sales_2025.csv"

    try:
        valid, rejected = load_sales(file_path)

        print("Data loaded successfully!")
        print("--------------------------")
        print("Total Records:", len(valid) + len(rejected))
        print("Valid Records:", len(valid))
        print("Rejected Records:", len(rejected))

        print("\nSample Valid Record:")
        if valid:
            print(valid[0])

        print("\nSample Rejected Record:")
        if rejected:
            print(rejected[0])

    except OSError as error:
        print("Unable to read sales file:", error)
