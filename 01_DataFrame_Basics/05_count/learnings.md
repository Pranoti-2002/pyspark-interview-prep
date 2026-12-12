# Day 6 — Learnings: `count()`

## 1. What does `count()` do?

`df.count()` returns the total number of rows in a DataFrame as an integer.

```python
total = df.count()
print(total)
```

For the five-row practice dataset, the output is `5`. It returns a number, not a DataFrame.

## 2. `count()` is an action

`count()` is a Spark **action**. It requests a result and triggers execution to calculate the number of rows.

| Operation | Category | What it does |
|---|---|---|
| `df.select("name")` | Transformation | Returns a DataFrame with selected columns |
| `df.filter(df.salary > 50000)` | Transformation | Returns a filtered DataFrame |
| `df.count()` | Action | Calculates and returns the row count |
| `df.show(3)` | Action | Retrieves and displays rows |

Transformations are generally evaluated lazily; an action triggers the required computation.

## 3. Does `count()` modify the DataFrame?

No. `df.count()` calculates and returns a count. It does not add, remove, or change rows in the original DataFrame.

```python
row_count = df.count()
df.show(3)
```

The DataFrame remains available after the count.

## 4. Why count reconciliation matters in ETL

Comparing source and target counts can help detect:
- Records lost during ingestion.
- Records removed unexpectedly during transformations.
- Unexpected duplicates.
- Incomplete or failed loads.

Example: source count = 5,000 and target count = 4,850. The 150-row difference should be investigated.

**Interview nuance:** Matching counts do not guarantee matching data. Also validate keys, duplicates, nulls, and important business rules.

## 5. Correct conditional validation

```python
total_records = df.count()

if total_records > 0:
    print("Data loaded successfully")
else:
    print("No records found")
```

Python uses `=` for assignment. A colon (`:`) introduces a block after statements such as `if`, `for`, and `def`; it does not assign a variable.

## 6. Common mistakes to avoid

- Saying `count()` is neither an action nor a transformation. It is an action.
- Thinking another action is needed after `count()` to trigger execution.
- Saying `count()` returns a DataFrame. It returns an integer.
- Forgetting to assign the count before using the variable.
- Omitting the `else` branch when both outcomes are required.

## Interview takeaway

Explain that `count()` is an action that triggers Spark execution and returns the total number of rows as an integer. In a production ETL pipeline, count reconciliation is useful, but combine it with data-quality checks.
