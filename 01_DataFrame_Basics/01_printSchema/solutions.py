"""
Day 4 — PySpark practice solutions
Topic: printSchema() — Understanding DataFrame Structure
"""

from pyspark.sql import SparkSession


def main():
    spark = (
        SparkSession.builder
        .appName("Day4_PrintSchema")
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

    # printSchema() displays schema metadata and returns None.
    df.printSchema()
    schema_result = df.printSchema()
    print("Return value of printSchema():", schema_result)

    # Common Spark types:
    # IntegerType = 32-bit integer
    # LongType = 64-bit integer
    # StringType = text/string value

    # Display schema and first three rows without replacing df.
    df.printSchema()
    df.show(3)

    # Other ways to inspect schema information:
    print("Column names:", df.columns)
    print("Schema data types:", df.dtypes)

    spark.stop()


if __name__ == "__main__":
    main()
