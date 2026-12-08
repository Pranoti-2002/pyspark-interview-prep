# Day 4 — Learnings

## 1. Purpose of `printSchema()`

`printSchema()` displays a DataFrame's structure in a tree format, including column names, data types, and each field's nullability setting.

```python
df.printSchema()
```

Example output:

```text
root
 |-- emp_id: long (nullable = true)
 |-- name: string (nullable = true)
 |-- city: string (nullable = true)
 |-- salary: long (nullable = true)
```

## 2. Common Spark data types

| Data type | Meaning |
|---|---|
| `IntegerType` | 32-bit integer |
| `LongType` | 64-bit integer |
| `StringType` | Text/string value |

The exact inferred type depends on the input data and schema-inference rules.

## 3. Understanding `nullable`

`nullable = true` means the schema permits that field to contain `NULL` values.

It does not prove that the column currently contains nulls; it describes what the schema allows.

## 4. Is `printSchema()` an action or a transformation?

Strictly speaking, neither. `printSchema()` is a schema-inspection method.

- A transformation such as `select()` or `filter()` returns a new DataFrame.
- An action such as `count()` or `collect()` triggers Spark execution to compute or retrieve data.
- `printSchema()` displays schema metadata. It does not return a new DataFrame or trigger a normal data-processing job.

It returns Python `None` after printing the schema.

## 5. Why schema checks matter in ETL

Suppose a source sends `salary` as a string when downstream calculations expect a numeric value.

Checking the schema before transformations helps identify type mismatches early and reduces errors in calculations, aggregations, joins, and data-quality checks.

## 6. Correct code for the practical scenario

```python
df.printSchema()
df.show(3)
```

This displays the schema and then displays up to three rows. It does not replace or modify the original DataFrame variable.

## 7. Interview takeaways

- `printSchema()` displays column names, data types, and nullability.
- `IntegerType` is a 32-bit integer; `LongType` is a 64-bit integer; `StringType` represents text.
- `nullable = true` means the schema permits null values for that field.
- `printSchema()` returns `None`.
- It is an inspection method, not a transformation or a Spark action.
- Validate schemas early in ingestion pipelines to catch unexpected source data types.
