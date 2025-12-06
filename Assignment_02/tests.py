import unittest

from loader import SalesRecord
from analyser import SalesAnalyser


class SalesAnalyserTests(unittest.TestCase):
    """
    Unit tests for all analysis methods.

    Used a very small, hand-crafted dataset here instead of the full CSV.
    That way expected results can be computed to be sure the methods are doing exactly what they should.
    """

    def setUp(self) -> None:
        """
        Deliberately kept this tiny so it's easy to reason about expected results.
        """
        self.records = [
            SalesRecord(
                order_number=10100,
                order_date="1/1/2024 0:00",
                country="USA",
                product_line="Classic Cars",
                deal_size="Small",
                quantity_ordered=2,
                price_each=100.0,
                sales=200.0,
            ),
            SalesRecord(
                order_number=10101,
                order_date="1/15/2024 0:00",
                country="USA",
                product_line="Motorcycles",
                deal_size="Medium",
                quantity_ordered=1,
                price_each=300.0,
                sales=300.0,
            ),
            SalesRecord(
                order_number=10102,
                order_date="2/5/2024 0:00",
                country="France",
                product_line="Classic Cars",
                deal_size="Small",
                quantity_ordered=3,
                price_each=150.0,
                sales=450.0,
            ),
        ]
        self.analyser = SalesAnalyser(self.records)

    def test_total_revenue(self) -> None:
        # Expected = sum of revenue over all records.
        expected_value = sum(r.revenue for r in self.records)
        self.assertEqual(self.analyser.total_revenue(), expected_value)

    def test_revenue_by_country(self) -> None:
        # Expected totals by country from the raw records.
        expected_by_country = {}
        for r in self.records:
            expected_by_country.setdefault(r.country, 0.0)
            expected_by_country[r.country] += r.revenue

        result = self.analyser.revenue_by_country()
        self.assertEqual(result, expected_by_country)

    def test_revenue_by_product_line(self) -> None:
        # Expected totals by product line from the raw records.
        expected_by_product = {}
        for r in self.records:
            expected_by_product.setdefault(r.product_line, 0.0)
            expected_by_product[r.product_line] += r.revenue

        result = self.analyser.revenue_by_product_line()
        self.assertEqual(result, expected_by_product)

    def test_revenue_by_deal_size(self) -> None:
        # Expected totals by deal size from the raw records.
        expected_by_deal_size = {}
        for r in self.records:
            expected_by_deal_size.setdefault(r.deal_size, 0.0)
            expected_by_deal_size[r.deal_size] += r.revenue

        result = self.analyser.revenue_by_deal_size()
        self.assertEqual(result, expected_by_deal_size)

    def test_monthly_revenue(self) -> None:
        # Group by computed order_month to get expected_value monthly totals.
        expected_by_month = {}
        for r in self.records:
            month = r.order_month
            expected_by_month.setdefault(month, 0.0)
            expected_by_month[month] += r.revenue

        result = self.analyser.monthly_revenue()
        self.assertEqual(result, expected_by_month)

    def test_top_n_countries_by_revenue(self) -> None:
        # Compute expected_value revenue by country.
        country_totals = {}
        for r in self.records:
            country_totals.setdefault(r.country, 0.0)
            country_totals[r.country] += r.revenue

        # Sort by revenue descending and take top n.
        n = 1
        expected_sorted = sorted(
            country_totals.items(),
            key=lambda kv: kv[1],
            reverse=True,
        )[:n]

        result = self.analyser.top_n_countries_by_revenue(n)
        self.assertEqual(result, expected_sorted)

    def test_average_order_value(self) -> None:
        # Average = total revenue / number of rows (if any).
        if self.records:
            expected_avg_value = sum(r.revenue for r in self.records) / len(self.records)
        else:
            expected_avg_value = 0.0

        self.assertAlmostEqual(self.analyser.average_order_value(), expected_avg_value)

    def test_average_order_value_by_country(self) -> None:
        # Compute totals and counts per country, then divide.
        totals = {}
        counts = {}

        for r in self.records:
            totals.setdefault(r.country, 0.0)
            counts.setdefault(r.country, 0)
            totals[r.country] += r.revenue
            counts[r.country] += 1

        expected_ord_value = {
            country: (totals[country] / counts[country])
            for country in totals
            if counts[country] > 0
        }

        result = self.analyser.average_order_value_by_country()
        self.assertEqual(result, expected_ord_value)

    def test_empty_records(self) -> None:
        """
        Edge case: if the analyser is constructed with no records,
        it should behave sensibly and not crash.
        """
        empty_analyser = SalesAnalyser([])
        self.assertEqual(empty_analyser.total_revenue(), 0.0)
        self.assertEqual(empty_analyser.monthly_revenue(), {})
        self.assertEqual(empty_analyser.revenue_by_country(), {})
        self.assertEqual(empty_analyser.top_n_countries_by_revenue(3), [])
        self.assertEqual(empty_analyser.average_order_value(), 0.0)


if __name__ == "__main__":
    unittest.main()
