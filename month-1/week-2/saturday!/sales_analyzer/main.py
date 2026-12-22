
import json
import calendar
from pathlib import Path

from loader import load_sales
from report import SalesReport


def main():

    # Set input and output file locations
    folder = Path(__file__).resolve().parent

    data_file = folder / "data" / "sales_2025.csv"

    output_folder = folder / "output"
    output_folder.mkdir(exist_ok=True)

    # Load and clean sales data
    valid, rejected = load_sales(data_file)

    # Create SalesReport object
    report = SalesReport(valid)

    # Calculate sales results
    total_revenue = report.total_revenue()

    category_sales = report.revenue_by("category")

    city_sales = report.revenue_by("city")

    top_products = report.top_products(5)

    monthly_sales = report.monthly_trend()

    best_month, best_month_revenue = report.best_month()

    average_order = report.average_order_value()

    # Create monthly revenue dictionary
    monthly_revenue = {}

    for i in range(12):

        month = calendar.month_name[i + 1]

        monthly_revenue[month] = float(monthly_sales[i])

    # Prepare summary data
    summary = {
        "year": 2025,
        "total_records": len(valid) + len(rejected),
        "valid_records": len(valid),
        "rejected_records": len(rejected),
        "total_revenue": total_revenue,
        "revenue_by_category": category_sales,
        "revenue_by_city": city_sales,
        "top_products": dict(top_products),
        "monthly_revenue": monthly_revenue,
        "best_month": best_month,
        "best_month_revenue": best_month_revenue,
        "average_order_value": average_order
    }

    # Save JSON report
    json_file = output_folder / "summary.json"

    with open(json_file, "w", encoding="utf-8") as file:

        json.dump(summary, file, indent=4)

    # Create a readable text report
    lines = []

    lines.append("=" * 50)
    lines.append("RETAIL SALES ANALYSIS REPORT - 2025")
    lines.append("=" * 50)

    lines.append("\nDATA SUMMARY")
    lines.append(f"Total Records: {len(valid) + len(rejected)}")
    lines.append(f"Valid Records: {len(valid)}")
    lines.append(f"Rejected Records: {len(rejected)}")

    lines.append("\nSALES SUMMARY")
    lines.append(f"Total Revenue: INR {total_revenue:,.2f}")
    lines.append(f"Average Order Value: INR {average_order:,.2f}")

    lines.append("\nREVENUE BY CATEGORY")

    for category, revenue in category_sales.items():

        lines.append(f"{category}: INR {revenue:,.2f}")

    lines.append("\nREVENUE BY CITY")

    for city, revenue in city_sales.items():

        lines.append(f"{city}: INR {revenue:,.2f}")

    lines.append("\nTOP 5 PRODUCTS")

    for i, (product, revenue) in enumerate(top_products, start=1):

        lines.append(f"{i}. {product}: INR {revenue:,.2f}")

    lines.append("\nMONTHLY SALES TREND")

    for month, revenue in monthly_revenue.items():

        lines.append(f"{month}: INR {revenue:,.2f}")

    lines.append("\nBEST PERFORMING MONTH")
    lines.append(f"Month: {best_month}")
    lines.append(f"Revenue: INR {best_month_revenue:,.2f}")

    lines.append("\n" + "=" * 50)
    lines.append("End of Report")
    lines.append("=" * 50)

    # Combine all report lines
    report_text = "\n".join(lines)

    # Save text report
    text_file = output_folder / "report.txt"

    with open(text_file, "w", encoding="utf-8") as file:

        file.write(report_text)

    # Display report in terminal
    print(report_text)

    print("\nReports generated successfully!")
    print("JSON Report:", json_file)
    print("Text Report:", text_file)


# Run the main program
if __name__ == "__main__":

    try:
        main()

    except FileNotFoundError as error:
        print("File not found:", error)

    except PermissionError as error:
        print("Permission denied:", error)

    except OSError as error:
        print("File error:", error)

    except ValueError as error:
        print("Data error:", error)
