
import numpy as np
import csv
from pathlib import Path

# Create a random generator with a fixed seed
rng = np.random.default_rng(42)

total_orders = 2000

# Set the file location
folder = Path(__file__).resolve().parent
data_folder = folder / "data"
data_folder.mkdir(exist_ok=True)

# Product categories and their prices
products = {
    "Electronics": {
        "TV": 25000,
        "Laptop": 45000,
        "Mobile": 18000
    },
    "Clothing": {
        "Shirt": 800,
        "Jeans": 1500,
        "T-Shirt": 500
    },
    "Furniture": {
        "Chair": 2500,
        "Table": 5000,
        "Sofa": 22000
    },
    "Grocery": {
        "Rice": 500,
        "Sugar": 250,
        "Oil": 150
    },
    "Stationery": {
        "Pen": 20,
        "Notebook": 80,
        "Pencil": 10
    }
}

# List of cities
cities = [
    "Mumbai", "Pune", "Nashik", "Nagpur",
    "Thane", "Delhi", "Bangalore", "Hyderabad"
]

categories = list(products.keys())

# Generate order IDs and quantities
order_ids = np.arange(1, total_orders + 1)
quantities = rng.integers(1, 11, size=total_orders)

# Generate random dates for 2025
start_date = np.datetime64("2025-01-01")
random_days = rng.integers(0, 365, size=total_orders)
dates = start_date + random_days.astype("timedelta64[D]")

# Store all sales records in a list
sales_data = []

for i in range(total_orders):

    category = str(rng.choice(categories))

    product_names = list(products[category].keys())
    product = str(rng.choice(product_names))

    city = str(rng.choice(cities))

    # Generate a price close to the original price
    original_price = products[category][product]
    price = round(original_price * rng.uniform(0.9, 1.1), 2)

    # Create one sales record
    order = {
        "order_id": int(order_ids[i]),
        "date": str(dates[i]),
        "product": product,
        "category": category,
        "city": city,
        "quantity": int(quantities[i]),
        "price": price
    }

    sales_data.append(order)

# Add 2% invalid records for testing
invalid_count = int(total_orders * 0.02)

invalid_rows = rng.choice(
    total_orders,
    size=invalid_count,
    replace=False
)

for i, row in enumerate(invalid_rows):

    if i % 4 == 0:
        sales_data[row]["quantity"] = -5

    elif i % 4 == 1:
        sales_data[row]["price"] = -100

    elif i % 4 == 2:
        sales_data[row]["city"] = ""

    else:
        sales_data[row]["date"] = "invalid-date"

# Save all records in a CSV file
file_path = data_folder / "sales_2025.csv"

columns = [
    "order_id", "date", "product",
    "category", "city", "quantity", "price"
]

with open(file_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=columns)

    writer.writeheader()
    writer.writerows(sales_data)

# Display dataset information
print("Sales data generated successfully!")
print("-------------------------------")
print("Total Orders:", total_orders)
print("Valid Orders:", total_orders - invalid_count)
print("Invalid Orders:", invalid_count)
print("File Location:", file_path)
