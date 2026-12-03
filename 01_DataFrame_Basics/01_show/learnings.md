# Day 1 Learnings — PySpark `show()`

## 1. Purpose of `show()`

- `show()` displays a readable, tabular representation of rows in a DataFrame.
- It is useful for visually inspecting a small sample of data.
- It does not change the DataFrame.

## 2. Default behaviour

- `df.show()` displays **20 rows by default**.
- Twenty is the default row count, not a maximum. We can request a different number, for example `df.show(5)`.
- By default, long string values are truncated for display. Use `truncate=False` to show full values.

```python
df.show()
df.show(5)
df.show(5, truncate=False)
```

## 3. Return value

- `show()` displays rows; it does not return a new DataFrame.
- In PySpark, `df.show()` returns `None`.
- It does not create an RDD that the user needs to handle.

```python
result = df.show(3)
print(result)  # None
```

## 4. `show()` is an action

- `show()` is an **action**, not a transformation.
- Calling it triggers Spark execution to retrieve the requested rows for display.
- Transformations build up a plan; actions cause Spark to execute work.

## 5. Row ordering

- A DataFrame has no inherent row-order guarantee.
- In this small example, rows will generally appear in the order supplied to `createDataFrame`, but we must not rely on that as a general Spark guarantee.
- If a specific order is required, explicitly sort the DataFrame:

```python
df.orderBy("emp_id").show(3)
```

- Repeated `show(3)` calls on the same unchanged DataFrame are expected to show the same rows in this example, but without explicit ordering Spark does not promise a particular row order.

## 6. Practical inspection of large DataFrames

For a DataFrame containing millions of records, inspect a small sample:

```python
df.show(5)
df.show(5, truncate=False)
```

This keeps console output manageable and avoids unnecessarily retrieving and printing a huge result. It is an initial visual inspection, not complete data-quality validation.

## 7. Mistakes corrected in this session

| Initial understanding | Correct understanding |
|---|---|
| `show()` displays at most 20 rows. | It displays 20 rows by default; a different count can be requested. |
| `show()` creates an RDD and extracts data into it. | `show()` displays rows and returns `None`; it does not create an RDD for the user. |
| Spark automatically orders rows by the first column. | Spark does not guarantee row order unless we explicitly define it. |
| The data is random, so repeated calls may show different rows. | The data itself is not random. The same unchanged example is expected to show the same rows, but Spark does not promise an order without explicit sorting. |
| Showing a few rows means loading the entire DataFrame into driver memory. | `show()` retrieves a limited number of rows for display; it does not collect the entire DataFrame. |

## Interview takeaway

Remember these four points:

1. `show()` displays rows in a tabular format.
2. The default is 20 rows; truncation is enabled by default.
3. `show()` returns `None` and does not modify the DataFrame.
4. `show()` is an action, and row order is not guaranteed without explicit ordering.
