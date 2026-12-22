
import numpy as np
import json
import unittest
from pathlib import Path

from loader import load_sales
from report import SalesReport


folder = Path(__file__).resolve().parent
file_path = folder / "data" / "sales_2025.csv"


class TestSalesAnalyzer(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.valid, cls.rejected = load_sales(file_path)
        cls.report = SalesReport(cls.valid)

    # Test total number of records
    def test_total_records(self):

        total = len(self.valid) + len(self.rejected)

        self.assertEqual(total, 2000)

    # Test valid records
    def test_valid_records(self):

        self.assertEqual(len(self.valid), 1960)

    # Test rejected records
    def test_rejected_records(self):

        self.assertEqual(len(self.rejected), 40)

    # Test rejection reasons
    def test_rejection_reasons(self):

        for record in self.rejected:
            self.assertTrue(record["reason"])

    # Test total revenue
    def test_total_revenue(self):

        self.assertGreater(
            self.report.total_revenue(), 0
        )

    # Test category revenue
    def test_category_revenue(self):

        categories = self.report.revenue_by("category")

        self.assertEqual(len(categories), 5)

        self.assertAlmostEqual(
            sum(categories.values()),
            self.report.total_revenue(),
            places=2
        )

    # Test city revenue
    def test_city_revenue(self):

        cities = self.report.revenue_by("city")

        self.assertEqual(len(cities), 8)

        self.assertAlmostEqual(
            sum(cities.values()),
            self.report.total_revenue(),
            places=2
        )

    # Test different top product limits
    def test_top_products(self):

        for n in [1, 3, 5, 10]:

            products = self.report.top_products(n)

            self.assertEqual(len(products), n)

            revenues = [
                revenue for product, revenue in products
            ]

            self.assertEqual(
                revenues,
                sorted(revenues, reverse=True)
            )

    # Test monthly sales array
    def test_monthly_trend(self):

        monthly = self.report.monthly_trend()

        self.assertIsInstance(monthly, np.ndarray)

        self.assertEqual(monthly.shape, (12,))

        self.assertAlmostEqual(
            float(monthly.sum()),
            self.report.total_revenue(),
            places=2
        )

    # Test best performing month
    def test_best_month(self):

        month, revenue = self.report.best_month()

        self.assertIsNotNone(month)

        self.assertAlmostEqual(
            revenue,
            float(self.report.monthly_trend().max()),
            places=2
        )

    # Test average order value
    def test_average_order_value(self):

        expected = round(
            self.report.total_revenue() / len(self.valid),
            2
        )

        self.assertEqual(
            self.report.average_order_value(),
            expected
        )

    # Test invalid field name
    def test_invalid_field(self):

        with self.assertRaises(ValueError):

            self.report.revenue_by("unknown")

    # Test invalid product limit
    def test_invalid_limit(self):

        for n in [0, -1, 2.5]:

            with self.assertRaises(ValueError):

                self.report.top_products(n)

    # Test an empty dataset
    def test_empty_dataset(self):

        empty_report = SalesReport([])

        self.assertEqual(
            empty_report.total_revenue(), 0
        )

        self.assertEqual(
            empty_report.average_order_value(), 0
        )

        self.assertEqual(
            empty_report.best_month(), (None, 0.0)
        )

        self.assertEqual(
            empty_report.top_products(5), []
        )

        np.testing.assert_array_equal(
            empty_report.monthly_trend(),
            np.zeros(12)
        )

    # Test a small dataset with known results
    def test_small_dataset(self):

        records = [
            {
                "product": "TV",
                "category": "Electronics",
                "city": "Pune",
                "date": "2025-01-10",
                "revenue": 50000
            },
            {
                "product": "Shirt",
                "category": "Clothing",
                "city": "Mumbai",
                "date": "2025-02-15",
                "revenue": 4000
            }
        ]

        small_report = SalesReport(records)

        self.assertEqual(
            small_report.total_revenue(), 54000
        )

        self.assertEqual(
            small_report.average_order_value(), 27000
        )

        self.assertEqual(
            small_report.best_month(),
            ("January", 50000)
        )

    # Test missing CSV file
    def test_missing_file(self):

        with self.assertRaises(FileNotFoundError):

            load_sales(folder / "missing_file.csv")

    # Test JSON output file
    def test_json_output(self):

        json_file = folder / "output" / "summary.json"

        self.assertTrue(json_file.exists())

        with open(json_file, encoding="utf-8") as file:

            summary = json.load(file)

        self.assertEqual(summary["total_records"], 2000)

        self.assertEqual(summary["valid_records"], 1960)

        self.assertEqual(summary["rejected_records"], 40)

        self.assertAlmostEqual(
            summary["total_revenue"],
            self.report.total_revenue(),
            places=2
        )

    # Test text report
    def test_text_output(self):

        text_file = folder / "output" / "report.txt"

        self.assertTrue(text_file.exists())

        content = text_file.read_text(encoding="utf-8")

        self.assertIn("RETAIL SALES ANALYSIS", content)

        self.assertIn("Valid Records: 1960", content)


if __name__ == "__main__":

    unittest.main(verbosity=2)
