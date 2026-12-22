
import numpy as np
import calendar


class SalesReport:

    def __init__(self, records):
        self.records = records

    # Calculate total sales revenue
    def total_revenue(self):

        total = 0

        for record in self.records:
            total += record["revenue"]

        return round(total, 2)

    # Calculate revenue by category, city or product
    def revenue_by(self, field):

        if field not in ["category", "city", "product"]:
            raise ValueError("Invalid field name")

        result = {}

        for record in self.records:

            name = record[field]
            revenue = record["revenue"]

            if name in result:
                result[name] += revenue
            else:
                result[name] = revenue

        for name in result:
            result[name] = round(result[name], 2)

        return result

    # Find the top selling products by revenue
    def top_products(self, n=5):

        if not isinstance(n, int) or n <= 0:
            raise ValueError("n must be a positive integer")

        product_sales = self.revenue_by("product")

        sorted_products = sorted(
            product_sales.items(),
            key=lambda item: item[1],
            reverse=True
        )

        return sorted_products[:n]

    # Calculate revenue for all 12 months
    def monthly_trend(self):

        monthly_sales = np.zeros(12)

        for record in self.records:

            month = int(record["date"].split("-")[1])

            monthly_sales[month - 1] += record["revenue"]

        return np.round(monthly_sales, 2)

    # Find the month with the highest revenue
    def best_month(self):

        if not self.records:
            return None, 0.0

        monthly_sales = self.monthly_trend()

        month_index = int(np.argmax(monthly_sales))

        month_name = calendar.month_name[month_index + 1]

        revenue = float(monthly_sales[month_index])

        return month_name, revenue

    # Calculate average revenue per order
    def average_order_value(self):

        if len(self.records) == 0:
            return 0.0

        average = self.total_revenue() / len(self.records)

        return round(average, 2)


# Test the SalesReport class
if __name__ == "__main__":

    from loader import load_sales
    from pathlib import Path

    folder = Path(__file__).resolve().parent
    file_path = folder / "data" / "sales_2025.csv"

    valid, rejected = load_sales(file_path)

    report = SalesReport(valid)

    print("RETAIL SALES ANALYSIS")
    print("------------------------------")

    print("Valid Records:", len(valid))
    print("Rejected Records:", len(rejected))

    print("\nTotal Revenue:")
    print(report.total_revenue())

    print("\nRevenue by Category:")
    print(report.revenue_by("category"))

    print("\nRevenue by City:")
    print(report.revenue_by("city"))

    print("\nTop 5 Products:")
    print(report.top_products(5))

    print("\nMonthly Sales Trend:")
    print(report.monthly_trend())

    print("\nBest Month:")
    print(report.best_month())

    print("\nAverage Order Value:")
    print(report.average_order_value())
