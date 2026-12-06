# Day 3 — Daily PySpark Interview Practice

*Module 1:* DataFrame Basics  
*Topic:* show() — Return Value, Execution and Debugging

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
result = df.show(3)

print(result)
```

Answer the following:

1. What will `df.show(3)` display?
2. What will `print(result)` display?
3. Why does `show()` return `None` instead of returning a DataFrame?
4. Can we use `result.show()` after assigning `df.show(3)` to `result`? Explain why.

## Question 2 — Practical ETL and Debugging Challenge

You are debugging an employee data ingestion pipeline. You want to inspect records and then continue working with the original DataFrame.

Consider this code:

```python
df.show(3)

df = df.show(3)

df.show()
```

Answer the following:

1. What happens during the first `df.show(3)`?
2. What happens when we assign `df.show(3)` back to `df`?
3. What happens when the final `df.show()` executes?
4. Write the corrected code if your intention is to inspect the first 3 rows and then continue using the original DataFrame.
5. Is `show()` a transformation or an action? Explain your answer briefly.
