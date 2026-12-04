"""Day 2 — PySpark Interview Practice
Module 1: DataFrame Basics | Topic: show() formatting
"""

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("DailyPySparkPractice_Day2")
    .getOrCreate()
)

data = [
    (101, "Amit Sharma", "Pune"),
    (102, "Sneha Patil", "Mumbai"),
    (103, "Rahul Verma", "Bangalore"),
    (104, "Priya Deshmukh", "Hyderabad"),
    (105, "Neha Kulkarni", "Chennai")
]

columns = ["emp_id", "name", "city"]
df = spark.createDataFrame(data, columns)


# Question 1A — Conceptual answers
# 1. truncate=True truncates long displayed values; truncate=False displays
#    complete string values.
# 2. The default value of truncate is True.
# 3. Truncation affects display formatting only; it does not modify df.
# 4. truncate=10 sets the display truncation width to 10 for long values.


# Question 1B — Code writing
df.show(4, truncate=False)  # 1. Four rows, no truncation.
df.show(4, truncate=10)     # 2. Four rows, display truncation width 10.
df.show(2, vertical=True)   # 3. Two rows in vertical format.


# Question 2A — Practical scenario
df.show(5, truncate=False)

# A small sample keeps console output manageable and avoids unnecessary
# retrieval and printing of a huge result. It is useful for visual inspection,
# but does not replace complete data-quality validation.


# Question 2B — Interview challenge
# Signature: show(n=20, truncate=True, vertical=False)
#
# df.show(3, False, 100) maps to n=3, truncate=False, vertical=100.
# The third parameter is vertical, not display width. It expects a Boolean.
# Python treats a non-zero integer such as 100 as truthy, so the call is
# accepted and behaves like vertical=True.
#
# Changing 100 to 20 also passes a truthy value, so the output remains
# vertical. Prefer an explicit Boolean:
df.show(3, truncate=False, vertical=True)

# Normal tabular format, without truncation:
df.show(3, truncate=False, vertical=False)

# Display formatting does not change the underlying DataFrame values.

spark.stop()
