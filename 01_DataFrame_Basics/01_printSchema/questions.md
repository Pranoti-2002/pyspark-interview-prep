# Day 4 — Daily PySpark Interview Practice

**Module 1:** DataFrame Basics  
**Topic:** `printSchema()` — Understanding DataFrame Structure

## Dataset

Use the following DataFrame for both questions.

```python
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

## Question 1 — Conceptual Understanding

Consider the following code:

```python
df.printSchema()
```

Answer the following:

1. What is the purpose of `printSchema()` in PySpark?
2. What information does it display about a DataFrame?
3. What do `IntegerType`, `StringType`, and `LongType` represent?
4. Does `printSchema()` return a new DataFrame?
5. Is `printSchema()` an action or a transformation? Explain briefly.

## Question 2 — Practical Data Engineering Scenario

You receive employee data from an external source. Before applying transformations, you want to verify its structure.

Consider the following schema output:

```text
root
 |-- emp_id: long (nullable = true)
 |-- name: string (nullable = true)
 |-- city: string (nullable = true)
 |-- salary: long (nullable = true)
```

Answer the following:

1. How many columns are present in this DataFrame?
2. Which columns have the `string` data type?
3. What does `nullable = true` indicate?
4. If `salary` has the wrong data type, why is checking the schema before transformations useful?
5. Write PySpark code to display the schema and then display the first three records without modifying the original DataFrame.
