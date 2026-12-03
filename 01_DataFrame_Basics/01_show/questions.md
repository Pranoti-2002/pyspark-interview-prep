# show() — Practice Questions

## Session 1 — Basic Usage

Use this DataFrame:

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

### Question 1 — Conceptual
1. What does `show()` display?
2. How many rows does it display by default?
3. What does `show()` return?
4. What happens when `df.show(3)` is executed?

### Question 2 — Code Writing
1. Display the DataFrame.
2. Display only the first 3 rows.
3. Display the first 3 rows without truncating column values.

## Session 2 — Truncation and Formatting

Use this DataFrame:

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

### Question 1 — Understanding and Code Writing
1. Explain the difference between `df.show(3, truncate=True)` and `df.show(3, truncate=False)`.
2. What is the default value of `truncate`?
3. Does `truncate=False` modify the DataFrame?
4. What does `truncate=10` do?
5. Write code to display 4 rows without truncation.
6. Write code to display 4 rows with a maximum display width of 10.
7. Write code to display 2 rows vertically.

### Question 2 — Practical ETL and Interview Challenge
You receive employee data with long names and city values.
1. Write code to display 5 rows with complete values visible.
2. Explain why display truncation does not truncate the stored data.
3. Why is inspecting a limited number of rows preferable to displaying millions?
4. Explain each argument in `df.show(3, False, 100)`.
5. Is that call valid?
6. What changes if the third argument is `20`?
7. Does changing display width modify the DataFrame?
