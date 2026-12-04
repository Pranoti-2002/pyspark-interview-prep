# Day 2 — Daily PySpark Interview Practice

## Module 1: DataFrame Basics
### Topic: `show()` — Truncation, Display Width and Output Formatting

## Dataset

Use the following DataFrame for both questions:

```python
data = [
    (101, "Amit Sharma", "Pune"),
    (102, "Sneha Patil", "Mumbai"),
    (103, "Rahul Verma", "Bangalore"),
    (104, "Priya Deshmukh", "Hyderabad"),
    (105, "Neha Kulkarni", "Chennai")
]

columns = ["emp_id", "name", "city"]
df = spark.createDataFrame(data, columns)
```

## Question 1 — Understanding and Code Writing

### A. Conceptual understanding

Consider:

```python
df.show(3, truncate=True)
df.show(3, truncate=False)
```

1. What is the difference between these two statements?
2. What is the default value of the `truncate` argument?
3. Does `truncate=False` modify the actual values stored in the DataFrame?
4. What happens if we pass `truncate=10`?

### B. Code writing

Write PySpark code to:

1. Display 4 rows without truncating any column values.
2. Display 4 rows with column values truncated to a maximum display width of 10 characters.
3. Display 2 rows vertically instead of in the normal tabular format.

## Question 2 — Practical ETL and Interview Challenge

You are working on an employee data ingestion pipeline. The source system sends employee records containing long names and city values. While inspecting the incoming DataFrame, you notice that some values appear shortened in the output.

### A. Practical scenario

1. Write PySpark code to display 5 records with complete column values visible.
2. Explain why truncation in `show()` does not mean the original source data has been truncated.
3. Why is inspecting a limited number of records better than displaying millions of records?

### B. Interview challenge

Consider:

```python
df.show(3, False, 100)
```

1. What does each argument represent?
2. Is this a valid way to call `show()`?
3. What would happen if you changed the third argument from `100` to `20`?
4. Does changing the display width affect the actual DataFrame data?
