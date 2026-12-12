# Day 6 — Daily PySpark Interview Practice

**Module 1:** DataFrame Basics  
**Topic:** `count()` — Counting DataFrame Records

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

## Question 1 — Conceptual Understanding and Output Prediction

Consider the following code:

```python
result = df.count()
print(result)
```

Answer the following:

1. What does `df.count()` return?
2. What will `print(result)` display for the given dataset?
3. Does `count()` return a DataFrame or an integer? Explain.
4. Is `count()` an action or a transformation? Why?
5. Does calling `count()` trigger Spark execution? Explain briefly.

## Question 2 — Practical Data Engineering Scenario

You are working on an employee data ingestion pipeline. After reading data from a source, you want to validate how many records were loaded.

Consider the following code:

```python
source_count = df.count()

print("Total records:", source_count)

df.show(3)
```

Answer the following:

1. What value will `source_count` contain?
2. What will be printed by the `print()` statement?
3. Does `df.count()` modify the original DataFrame?
4. Suppose the source system reports 5,000 records, but your DataFrame contains only 4,850 records. Why is comparing source and target record counts useful in an ETL pipeline?
5. Write PySpark code to:
   - Count the total records in `df`.
   - Store the count in a variable called `total_records`.
   - Print `"Data loaded successfully"` if the count is greater than zero; otherwise, print `"No records found"`.
