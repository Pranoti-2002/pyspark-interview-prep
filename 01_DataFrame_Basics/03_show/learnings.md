# Day 3 — Learnings

## 1. `show()` displays rows; it does not return a DataFrame

```python
result = df.show(3)
print(result)
```

- `df.show(3)` displays three rows (or fewer if the DataFrame has fewer than three).
- PySpark `show()` returns Python `None`.
- Therefore, `result` contains `None`, and `print(result)` displays `None`.
- Calling `result.show()` raises an `AttributeError` because `None` has no `show()` method.

## 2. Do not assign the result of `show()` back to your DataFrame

Incorrect:

```python
df = df.show(3)
df.show()
```

The first line displays three rows and then assigns the return value of `show()` (`None`) to `df`. The next line fails because `df` is no longer a DataFrame.

Correct:

```python
df.show(3)

# df is still the original DataFrame
df.show()
```

Use `show()` to inspect data. Do not assign its return value.

## 3. `show()` versus `limit()`

| Method | Category | Return value | Purpose |
|---|---|---|---|
| `show(3)` | Action | `None` | Displays up to three rows |
| `limit(3)` | Transformation | A DataFrame | Returns a DataFrame containing at most three rows |

For example:

```python
df.show(3)                 # Inspect three rows; original df is unchanged.
limited_df = df.limit(3)   # Create a separate DataFrame with at most three rows.
```

If you write `df = df.limit(3)`, you deliberately reassign `df` to the limited DataFrame. That is not the same as simply inspecting three rows.

## 4. Why is `show()` an action?

`show()` is an action because calling it causes Spark to execute the work needed to retrieve rows for display. It is not a transformation that returns a new DataFrame for further chaining.

## 5. Interview takeaways

- `show()` returns `None`, not a DataFrame.
- `result = df.show()` makes `result` equal to `None`.
- `df = df.show()` overwrites the DataFrame variable with `None`.
- `limit()` returns a DataFrame; `show()` displays rows.
- Use `df.show(3)` when you only want to inspect a sample and keep using `df`.
