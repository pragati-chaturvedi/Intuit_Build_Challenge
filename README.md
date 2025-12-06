# Assignment 1 – (Producer–Consumer)

This assignment implements the Producer–Consumer pattern using Python threads.
A producer reads items from a source container and places them into a custom bounded buffer, while a consumer removes items and stores them in a destination container.

The focus of this assignment is on:
- Thread synchronization
- Correct blocking behavior when the buffer is full/empty
- Using locks and condition variables
- Clean thread communication using a terminator value

The folder contains:
- Implementation of the buffer, producer, and consumer
- Sample output
- Unit tests that check edge cases and synchronization behavior

# Assigment 2 - (CSV Sales Data Analysis)

This assignment performs data analysis on a CSV sales dataset using functional-style operations in Python.
It loads the dataset and runs several analytical queries such as revenue by country, product line, monthly revenue trends, and more.

The focus of this assignment is on:
- Functional programming patterns
- Stream-like operations using iterables, map(), lambda expressions, and aggregations
- Grouping and summarizing real dataset fields
- Testable analysis methods with data-driven unit tests

The folder contains:
- CSV loader
- Analysis logic with multiple computations
- Main script that prints formatted results
- Unit tests for all analysis functions
- CSV data file
- A README explaining dataset choice, setup instructions and sample output