"""Day 1 — PySpark Interview Practice
Module 1: DataFrame Basics
Topic: show()

Run this file in a PySpark environment.
"""

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("DailyPySparkPractice")
    .getOrCreate()
)

data = [
    (101, "Amit", "Pune", 50000),
    (102, "Sneha", "Mumbai", 65000),
    (103, "Rahul", "Pune", 45000),
    (104, "Priya", "Delhi", 70000),
    (105, "Neha", "Mumbai", 55000)
]

columns = ["emp_id", "name", "city", "salary"]
df = spark.createDataFrame(data, columns)


# Question 1 — Conceptual
# 1. show() displays a tabular representation of rows from a DataFrame.
# 2. By default, show() displays 20 rows. This is a default, not a maximum.
#    String values are truncated by default when they exceed the display width
#    (20 characters by default).
# 3. show() does not return a new DataFrame and does not create an RDD for the
#    user. The Python method returns None.
# 4. df.show(3) displays up to the first 3 rows selected for display.


# Question 2 — Code Writing
df.show()                       # Display 20 rows by default.
df.show(3)                      # Display 3 rows.
df.show(3, truncate=False)      # Display 3 rows without truncating values.


# Question 3 — Output Prediction
df.show(2)

# Expected tabular content:
# +------+-----+------+------+
# |emp_id| name|  city|salary|
# +------+-----+------+------+
# |   101| Amit|  Pune| 50000|
# |   102|Sneha|Mumbai| 65000|
# +------+-----+------+------+
#
# These are the expected rows for this supplied local-list example.
# However, Spark DataFrames do not have an inherent ordering guarantee.
# Use orderBy() when a specific order matters.


# Question 4 — Practical ETL Scenario
df.show(5)
df.show(5, truncate=False)

# Inspecting a small sample keeps output manageable and avoids unnecessarily
# retrieving and printing a huge result to the driver/console. It is useful
# for an initial visual check, not a substitute for complete data validation.


# Question 5 — Interview Challenge
df.show(3)
df.show(3)

# For this unchanged DataFrame, both calls are expected to show the same
# three rows in this example. The data itself is not random.
# Spark does not guarantee row order unless ordering is explicitly defined,
# for example with orderBy().
# show() does not modify df.
# show() is an action: it triggers execution so Spark can retrieve rows
# for display. It returns None.


spark.stop()
