# analyzer.py
from collections import defaultdict
from typing import Dict, List, Tuple

from loader import SalesRecord


class SalesAnalyser:
    """
    Wrapper around a list of SalesRecord that exposes different analyses.

    The idea is:
    - keep raw data as a simple list of SalesRecord
    - expose each "question" (total revenue, revenue by country, etc.) as a separate method
    - keep the implementation mostly functional (map, lambdas, aggregations)
    """

    def __init__(self, records: List[SalesRecord]) -> None:
        # Keeping the full dataset here. All analyses run off this list.
        self.records = records

    # ---------- Basic aggregations ----------

    def total_revenue(self) -> float:
        """
        Total revenue across all rows in the dataset.

        Implementation is intentionally functional:
        - map each record to its revenue
        - then sum the stream of revenues
        """
        return sum(map(lambda r: r.revenue, self.records))

    # ---------- Grouped aggregations ----------

    def revenue_by_country(self) -> Dict[str, float]:
        """
        Total revenue grouped by country.

        This helps answer questions like:
        - Which country brings in the most sales?
        """
        totals: Dict[str, float] = defaultdict(float)

        for r in self.records:
            totals[r.country] += r.revenue

        # Returning a plain dict so it's easy to serialize or print.
        return dict(totals)

    def revenue_by_product_line(self) -> Dict[str, float]:
        """
        Total revenue grouped by product line.

        The PRODUCTLINE column is a nice way to see which categories
        are performing better.
        """
        totals: Dict[str, float] = defaultdict(float)

        for r in self.records:
            totals[r.product_line] += r.revenue

        return dict(totals)

    def revenue_by_deal_size(self) -> Dict[str, float]:
        """
        Total revenue grouped by deal size (Small / Medium / Large).

        This helps in understanding whether the revenue is mostly coming from smaller or larger deals.
        """
        totals: Dict[str, float] = defaultdict(float)

        for r in self.records:
            totals[r.deal_size] += r.revenue

        return dict(totals)

    def monthly_revenue(self) -> Dict[str, float]:
        """
        Total revenue grouped by month (YYYY-MM).

        This uses the derived order_month property from SalesRecord,
        so all the date parsing logic lives in one place.
        """
        totals: Dict[str, float] = defaultdict(float)

        for r in self.records:
            totals[r.order_month] += r.revenue

        return dict(totals)

    # ---------- Ranked / sorted views ----------

    def top_n_countries_by_revenue(self, n: int) -> List[Tuple[str, float]]:
        """
        Return the top N countries by revenue as a list of (country, revenue) sorted in descending order of revenue.

        This reuses revenue_by_country() instead of recomputing.
        """
        by_country = self.revenue_by_country()

        # Sorting the dict items by revenue (value) in descending order.
        sorted_items = sorted(
            by_country.items(),
            key=lambda kv: kv[1],
            reverse=True,
        )
        return sorted_items[:n]

    # ---------- Averages ----------

    def average_order_value(self) -> float:
        """
        Average revenue per row in the dataset.

        The dataset has one row per "line item". 
        For this assignment, treating each row as an order unit. If the dataset was structured differently, the calculation could be adjusted accordingly.
        """

        if not self.records:
            # To Avoid division by zero if there are no records.
            return 0.0

        total_rev = self.total_revenue()
        num_rows = len(self.records)
        return total_rev / num_rows

    def average_order_value_by_country(self) -> Dict[str, float]:
        """
        Average revenue per row by country.

        This gives a sense of "how big" the average line item is in each country, not just total volume.
        """
        totals: Dict[str, float] = defaultdict(float)
        counts: Dict[str, int] = defaultdict(int)

        for r in self.records:
            totals[r.country] += r.revenue
            counts[r.country] += 1

        # Only computing the average for countries that actually appear.
        return {
            country: (totals[country] / counts[country])
            for country in totals
            if counts[country] > 0
        }
