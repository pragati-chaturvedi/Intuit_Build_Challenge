# main.py
from loader import load_sales
from analyser import SalesAnalyser


def main() -> None:
    """
    Entry point for the assignment.

    - loads the CSV from disk
    - builds a SalesAnalyser over the data
    - runs all the required analyses
    - prints the results in a readable format
    """

    records = load_sales("sales_data_sample.csv")
    analyser = SalesAnalyser(records)


    print("=== Sales Analysis ===\n")

    # 1. Total revenue
    total = analyser.total_revenue()
    print(f"Total revenue: $ {total:,.2f}")

    # 2. Revenue by country
    print("\nRevenue by country:")

    # Sorting by revenue descending to make the output easier to read.
    for country, rev in sorted(
        analyser.revenue_by_country().items(),
        key=lambda kv: kv[1],
        reverse=True,
    ):
        print(f"  {country:15s} $ {rev:,.2f}")

    # 3. Revenue by product line
    print("\nRevenue by product line:")
    for product_line, rev in sorted(
        analyser.revenue_by_product_line().items(),
        key=lambda kv: kv[1],
        reverse=True,
    ):
        print(f"  {product_line:20s} $ {rev:,.2f}")

    # 4. Revenue by deal size
    print("\nRevenue by deal size:")
    for size, rev in sorted(
        analyser.revenue_by_deal_size().items(),
        key=lambda kv: kv[1],
        reverse=True,
    ):
        print(f"  {size:10s} $ {rev:,.2f}")

    # 5. Monthly revenue (YYYY-MM)
    print("\nMonthly revenue (YYYY-MM):")

    # Sorting by month string works because it's in YYYY-MM format.
    for month, rev in sorted(analyser.monthly_revenue().items()):
        print(f"  {month}  $ {rev:,.2f}")

    # 6. Top 5 countries by revenue
    print("\nTop 5 countries by revenue:")
    for country, rev in analyser.top_n_countries_by_revenue(5):
        print(f"  {country:15s} $ {rev:,.2f}")

    # 7. Average order value (overall)
    print("\nAverage order value (per row):")
    print(f"  Overall: $ {analyser.average_order_value():,.2f}")

    # 8. Average order value by country
    print("\nAverage order value by country:")
    for country, avg in sorted(
        analyser.average_order_value_by_country().items(),
        key=lambda kv: kv[1],
        reverse=True,
    ):
        print(f"  {country:15s} $ {avg:,.2f}")


if __name__ == "__main__":
    main()
