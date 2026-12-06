"""
Day 3 — PySpark practice solutions
Topic: show() return value, execution and debugging

Run with PySpark installed:
    python solutions.py
"""

from pyspark.sql import SparkSession


def main():
    spark = (
        SparkSession.builder
        .appName("Day3_Show_Return_Value")
        .master("local[*]")
        .getOrCreate()
    )

    data = [
        (101, "Amit", "Pune", 50000),
        (102, "Sneha", "Mumbai", 65000),
        (103, "Rahul", "Pune", 45000),
        (104, "Priya", "Delhi", 70000),
        (105, "Neha", "Mumbai", 55000),
    ]
    columns = ["emp_id", "name", "city", "salary"]
    df = spark.createDataFrame(data, columns)

    # Question 1: show(3) displays three rows and returns None.
    result = df.show(3)
    print("Return value of df.show(3):")
    print(result)  # None

    # result.show() would raise AttributeError because result is None.
    # Uncomment to reproduce the error:
    # result.show()

    # Question 2: demonstrate the assignment pitfall safely.
    df.show(3)  # Displays rows; df remains a DataFrame.
    broken_df = df.show(3)  # broken_df is None.
    print("Value after assigning show() result:", broken_df)
    # broken_df.show() would raise AttributeError.

    # Correct: inspect rows without overwriting the original DataFrame.
    df.show(3)
    df.show()

    # limit(3) returns a new DataFrame with at most three rows.
    limited_df = df.limit(3)
    limited_df.show()

    spark.stop()


if __name__ == "__main__":
    main()
