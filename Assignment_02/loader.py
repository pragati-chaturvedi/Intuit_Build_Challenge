# loader.py
import csv
from dataclasses import dataclass
from datetime import datetime
from typing import List


@dataclass
class SalesRecord:
    """
    This dataclass contains only the columns from the CSV needed for the analyses defined in the assignment.

    The original Kaggle file has more columns, but for this assignment I am using a subset that makes sense for group-by and aggregation ->
    order, date, country, product line, deal size, quantity, price, sales
    """
    order_number: int
    order_date: str
    country: str
    product_line: str
    deal_size: str
    quantity_ordered: int
    price_each: float
    sales: float  # dataset already has total sales per row

    @property
    def revenue(self) -> float:
        """
        Convenient alias so "revenue" is used in the analysis instead of always writing "sales".
        """
        return self.sales

    @property
    def order_month(self) -> str:
        """
        Extract the order month in a clean 'YYYY-MM' format.

        The raw ORDERDATE in this dataset looks like '2/24/2003 0:00', so splitting off the time part and then parsing the date.
        """
        # Example ORDERDATE: '2/24/2003 0:00' → only need '2/24/2003'
        date_part = self.order_date.split()[0]
        dt = datetime.strptime(date_part, "%m/%d/%Y")
        # Formatting it as 'YYYY-MM' for grouping and sorting later
        return f"{dt.year:04d}-{dt.month:02d}"


def load_sales(path: str) -> List[SalesRecord]:
    """
    Load all records from the sales CSV into a list of SalesRecord objects.

    Only mapping the columns actually used in the analysis. The rest of the dataset is ignored on purpose to keep things focused and readable.
    """
    records: List[SalesRecord] = []

    # The Kaggle sample is encoded in latin1, sticking to that to avoid issues.
    with open(path, newline="", encoding="latin1") as f:
        reader = csv.DictReader(f)

        for row in reader:
            # Defensive conversion of types to ensure data integrity
            records.append(
                SalesRecord(
                    order_number=int(row["ORDERNUMBER"]),
                    order_date=row["ORDERDATE"],
                    country=row["COUNTRY"],
                    product_line=row["PRODUCTLINE"],
                    deal_size=row["DEALSIZE"],
                    quantity_ordered=int(row["QUANTITYORDERED"]),
                    price_each=float(row["PRICEEACH"]),
                    sales=float(row["SALES"]),
                )
            )

    return records
