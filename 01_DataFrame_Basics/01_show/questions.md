# Day 1 — PySpark Interview Practice
## Module 1: DataFrame Basics
### Topic: `show()`

## Dataset

Use the following DataFrame for all five questions.

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("DailyPySparkPractice") \
    .getOrCreate()

data = [
    (101, "Amit", "Pune", 50000),
    (102, "Sneha", "Mumbai", 65000),
    (103, "Rahul", "Pune", 45000),
    (104, "Priya", "Delhi", 70000),
    (105, "Neha", "Mumbai", 55000)
]

columns = ["emp_id", "name", "city", "salary"]

df = spark.createDataFrame(data, columns)
```

## Question 1 — Conceptual

What is the purpose of the `show()` method in PySpark?

Explain:

1. What does it display?
2. How many rows does it display by default?
3. Does it return a new DataFrame or display the data?
4. What happens when we call `df.show(3)`?

## Question 2 — Code Writing

Write PySpark code to:

1. Display the DataFrame using `show()`.
2. Display only the first 3 rows.
3. Display the first 3 rows without truncating column values.

Use only the `show()` method for this question.

## Question 3 — Output Prediction

What will be displayed when the following code executes?

```python
df.show(2)
```

Write the expected output, including column names and the two employee records.

Also answer:

- Will Spark display the first two records in the same order as they appear in the original data list in this example?

## Question 4 — Practical ETL Scenario

You receive a source DataFrame containing 10 million employee records from an external system.

Before performing transformations, you want to inspect a few records to understand the incoming data.

Write PySpark code to:

1. Display 5 records.
2. Display all column values without truncation.

Explain why inspecting a few records is more practical than displaying the entire DataFrame.

## Question 5 — Interview Challenge

Consider the following code:

```python
df.show(3)
df.show(3)
```

Answer:

1. Will both calls display the same records in this example?
2. Is the row order guaranteed by Spark if we do not explicitly sort the DataFrame?
3. Does calling `show()` modify the original DataFrame?
4. Is `show()` a transformation or an action?
