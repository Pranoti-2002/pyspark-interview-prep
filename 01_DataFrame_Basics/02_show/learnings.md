# Day 2 Learnings — PySpark `show()`: Truncation and Formatting

## 1. The `truncate` argument

`truncate` controls how long string values are displayed.

```python
df.show(3, truncate=True)
df.show(3, truncate=False)
df.show(3, truncate=10)
```

- `truncate=True`: truncation is enabled; this is the default.
- `truncate=False`: displays string values without truncation.
- `truncate=10`: sets the display truncation width to 10 for long values.

Truncation is for display only. It does not update, overwrite, or shorten values stored in the DataFrame.

## 2. The `show()` method signature

```python
show(n=20, truncate=True, vertical=False)
```

| Parameter | Meaning | Default |
|---|---|---|
| `n` | Number of rows to display | `20` |
| `truncate` | Controls truncation of displayed values | `True` |
| `vertical` | Displays each row vertically when enabled | `False` |

## 3. Vertical display

```python
df.show(2)                  # Normal tabular format
df.show(2, vertical=True)   # Vertical format
```

## 4. Positional versus named arguments

This call:

```python
df.show(3, False, 100)
```

maps to:
- `n=3`
- `truncate=False`
- `vertical=100`

The third parameter is `vertical`, not display width. It expects a Boolean. Python treats a non-zero integer such as `100` as truthy, so the call is accepted and behaves like `vertical=True`.

Changing `100` to `20` also passes a truthy value, so it behaves the same way.

Prefer explicit named arguments:

```python
df.show(3, truncate=False, vertical=True)
df.show(3, truncate=False, vertical=False)
```

**Important:** `100` and `20` in the third position do not set display width.

## 5. Practical ETL inspection

```python
df.show(5, truncate=False)
```

Inspecting a small sample:
- Keeps console output manageable.
- Avoids unnecessary retrieval and printing of a huge result.
- Reduces output and driver-side overhead.

A small visual sample is not a replacement for full data-quality checks.

## 6. Mistakes corrected in this session

| Initial understanding | Correct understanding |
|---|---|
| `truncate=10` changes the stored data. | It controls display truncation width; DataFrame values remain unchanged. |
| `df.show(4)` displays four rows without truncation. | Use `df.show(4, truncate=False)` to disable truncation. |
| The third argument controls display width. | The third argument is `vertical`. |
| `df.show(3, False, 100)` is invalid because 100 is not Boolean. | Python accepts the non-zero integer as truthy; it behaves like `vertical=True`. |
| Changing 100 to 20 changes display width. | Both values are truthy, so both behave like `vertical=True`. |

## Interview takeaway

Remember:

```python
show(n=20, truncate=True, vertical=False)
```

Use named arguments when possible. They make your intention explicit and prevent positional-argument confusion.
