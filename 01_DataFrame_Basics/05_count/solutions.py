"""Day 6 solutions: PySpark DataFrame count() practice."""

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Day6_Count_Practice").getOrCreate()

data = [
    (101, "Amit", "Pune", 50000),
    (102, "Sneha", "Mumbai", 65000),
    (103, "Rahul", "Pune", 45000),
    (104, "Priya", "Delhi", 70000),
    (105, "Neha", "Mumbai", 55000),
]
columns = ["emp_id", "name", "city", "salary"]
df = spark.createDataFrame(data, columns)

# Q1: count() returns the total number of rows as an integer.
result = df.count()
print(result)  # Expected: 5

# count() is an action: it triggers Spark execution to calculate the row count.
# It does not return a DataFrame or modify the original DataFrame.

# Q2: count the rows in the loaded DataFrame.
source_count = df.count()
print("Total records:", source_count)  # Expected: Total records: 5

# show(3) displays three rows and does not modify df.
df.show(3)

# Count reconciliation can reveal missing rows, unexpected filtering,
# duplicates, or ingestion/transformation issues. Matching counts alone
# do not prove data correctness; validate keys and business rules too.
total_records = df.count()

if total_records > 0:
    print("Data loaded successfully")
else:
    print("No records found")

spark.stop()
