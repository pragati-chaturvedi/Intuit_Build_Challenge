# Sales Data Analysis – Assignment 2

This project implements the Assignment 2 requirements: performing analytical operations on a CSV sales dataset using functional programming concepts, stream-style operations, lambdas, and aggregation.

## Dataset Used

Dataset: sales_data_sample.csv
Source: Kaggle – "Sales Data Sample"
Rows: 2,823

Columns used in this assignment:
- ORDERNUMBER
- ORDERDATE
- COUNTRY
- PRODUCTLINE
- DEALSIZE
- QUANTITYORDERED
- PRICEEACH
- SALES

The dataset contains product-level sales transactions, making it well-suited for grouping and aggregation tasks.

### Why I chose this Dataset

I selected the Sales Data Sample dataset because it contains clean, structured transactional records that naturally support grouping, filtering, and aggregation. It also includes fields such as country, product line, quantity, deal size, and order dates which are kinds of attributes needed to demonstrate analytical queries in multiple dimensions. The dataset is small enough to work with comfortably but still realistic enough to produce meaningful insights.

## Setup Instructions 

1. Install Python
    Use Python 3.9 or above
    No external packages are required. 

2. Run the analysis
    ```
    python main.py
    ```
3. Run unit tests
    ```
    python -m unittest tests.py
    ```

## Sample Output
````
=== Sales Analysis ===

Total revenue: $ 10,032,628.85

Revenue by country:
  USA             $ 3,627,982.83
  Spain           $ 1,215,686.92
  France          $ 1,110,916.52
  Australia       $ 630,623.10
  UK              $ 478,880.46
  Italy           $ 374,674.31
  Finland         $ 329,581.91
  Norway          $ 307,463.70
  Singapore       $ 288,488.41
  Denmark         $ 245,637.15
  Canada          $ 224,078.56
  Germany         $ 220,472.09
  Sweden          $ 210,014.21
  Austria         $ 202,062.53
  Japan           $ 188,167.81
  Switzerland     $ 117,713.56
  Belgium         $ 108,412.62
  Philippines     $ 94,015.73
  Ireland         $ 57,756.43

Revenue by product line:
  Classic Cars         $ 3,919,615.66
  Vintage Cars         $ 1,903,150.84
  Motorcycles          $ 1,166,388.34
  Trucks and Buses     $ 1,127,789.84
  Planes               $ 975,003.57
  Ships                $ 714,437.13
  Trains               $ 226,243.47

Revenue by deal size:
  Medium     $ 6,087,432.24
  Small      $ 2,643,077.35
  Large      $ 1,302,119.26

Monthly revenue (YYYY-MM):
  2003-01  $ 129,753.60
  2003-02  $ 140,836.19
  2003-03  $ 174,504.90
  2003-04  $ 201,609.55
  2003-05  $ 192,673.11
  2003-06  $ 168,082.56
  2003-07  $ 187,731.88
  2003-08  $ 197,809.30
  2003-09  $ 263,973.36
  2003-10  $ 568,290.97
  2003-11  $ 1,029,837.66
  2003-12  $ 261,876.46
  2004-01  $ 316,577.42
  2004-02  $ 311,419.53
  2004-03  $ 205,733.73
  2004-04  $ 206,148.12
  2004-05  $ 273,438.39
  2004-06  $ 286,674.22
  2004-07  $ 327,144.09
  2004-08  $ 461,501.27
  2004-09  $ 320,750.91
  2004-10  $ 552,924.25
  2004-11  $ 1,089,048.01
  2004-12  $ 372,802.66
  2005-01  $ 339,543.42
  2005-02  $ 358,186.18
  2005-03  $ 374,262.76
  2005-04  $ 261,633.29
  2005-05  $ 457,861.06

Top 5 countries by revenue:
  USA             $ 3,627,982.83
  Spain           $ 1,215,686.92
  France          $ 1,110,916.52
  Australia       $ 630,623.10
  UK              $ 478,880.46

Average order value (per row):
  Overall: $ 3,553.89

Average order value by country:
  Denmark         $ 3,899.00
  Switzerland     $ 3,797.21
  Sweden          $ 3,684.46
  Austria         $ 3,673.86
  Singapore       $ 3,651.75
  Japan           $ 3,618.61
  Norway          $ 3,617.22
  Philippines     $ 3,615.99
  USA             $ 3,613.53
  Ireland         $ 3,609.78
  Finland         $ 3,582.41
  Germany         $ 3,556.00
  Spain           $ 3,554.64
  France          $ 3,537.95
  Australia       $ 3,408.77
  UK              $ 3,325.56
  Italy           $ 3,315.70
  Belgium         $ 3,285.23
  Canada          $ 3,201.12
````