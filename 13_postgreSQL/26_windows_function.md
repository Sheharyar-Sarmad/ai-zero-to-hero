# Window Functions

> Window functions, also known as **analytic functions**, allow you to perform calculations across a set of rows related to the current row.
> They are defined by an **`OVER`** clause.

---

# The Issue the `OVER` Clause Solves

A normal aggregate collapses everything into one value:

```sql
SELECT SUM(salary)
FROM employees;
```

> This only gives you a single numeric value, nothing else, no other row data.

Adding `OVER()` keeps the row data:

```sql
SELECT
    fname,
    salary,
    SUM(salary) OVER ()
FROM employees;
```

> This gives you the row data, but every row shows the **total** sum of salary (all rows are scanned). If our goal is the salary sum **up to the current row** (a running total), we add `ORDER BY` inside the `OVER` parentheses, like `OVER (ORDER BY salary)`.

```sql
SELECT
    fname,
    salary,
    SUM(salary) OVER (ORDER BY salary)
FROM employees;
```

Or, if you want every column plus the sum under a specific name:

```sql
SELECT
    *,
    SUM(salary) OVER (ORDER BY salary) AS total_salary
FROM employees;
```

---

# Benefits of Window Functions

- **Advanced Analytics:** They enable complex calculations like running totals, moving averages, rank calculations, and cumulative distributions.
- **Non-Aggregating:** Unlike aggregate functions, window functions do not collapse rows. You can calculate aggregates while retaining individual row details.
- **Flexibility:** They can be used in the `SELECT` and `ORDER BY` clauses, which makes them very flexible to combine with other query logic.

---

# Some Other Important Window Functions

- `ROW_NUMBER()`
- `RANK()`
- `DENSE_RANK()`
- `LAG()`
- `LEAD()`

---

# Core Components of `OVER`

| Component | Required? | Purpose |
|---|---|---|
| `OVER` | Mandatory | Defines the window (context of rows) the function operates on. |
| `ORDER BY` | Usually | Dictates the exact sequence in which numbers are assigned. Without it, the order is unpredictable. |
| `PARTITION BY` | Optional | Divides rows into logical groups (partitions). Numbering resets to 1 at the start of each new group. |

---

# `ROW_NUMBER()`

> In PostgreSQL, `ROW_NUMBER()` is a window function that assigns a sequential, unique integer to each row in a query result set. Numbering always starts at 1 for the first row.

```sql
SELECT
    ROW_NUMBER() OVER (ORDER BY dept) AS row_num,
    fname,
    dept,
    salary
FROM employees;
```

---

# `RANK()`

> `RANK()` assigns a position number to each row within an ordered group. Rows with identical values share the same rank, and the **next numbers are skipped** (e.g., 1, 2, 2, 4).

```sql
SELECT
    RANK() OVER (ORDER BY dept) AS rank,
    fname,
    dept,
    salary
FROM employees;
```

---

# `DENSE_RANK()`

> `DENSE_RANK()` assigns a sequential position number to each row within an ordered group, but **never skips numbers** when ties occur.

> `RANK()` skips positions after a tie (e.g., 1, 2, 2, 4), whereas `DENSE_RANK()` leaves no gaps (e.g., 1, 2, 2, 3). We need `DENSE_RANK()` when we want a continuous list of consecutive places without missing rank numbers due to identical scores.

```sql
SELECT
    fname,
    salary,
    DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rank
FROM employees;
```

---

# `LAG()` & `LEAD()`

> `LAG()` and `LEAD()` are PostgreSQL window functions used to grab data from neighboring rows without complex self-joins.
>
> - `LAG()` looks **backward** to pull a value from a previous row. It is perfect for comparing current records against past data, like day-over-day revenue growth.
> - `LEAD()` looks **forward** to pull a value from a subsequent row. It is ideal for predicting next steps or calculating the time between the current event and the next one.

## LEAD

```sql
SELECT
    fname,
    dept,
    salary,
    LEAD(salary) OVER (ORDER BY salary) AS next_salary
FROM employees;
```

Replacing the `NULL` on the last row with the average salary:

```sql
SELECT
    fname,
    dept,
    salary,
    ROUND(
        COALESCE(
            LEAD(salary) OVER (ORDER BY dept),
            AVG(salary) OVER ()
        )::numeric,
        2
    ) AS next_salary
FROM employees;
```

## LAG

```sql
SELECT
    fname,
    dept,
    salary,
    LAG(salary) OVER (ORDER BY salary) AS previous_salary
FROM employees;
```

Replacing the `NULL` on the first row with the average salary:

```sql
SELECT
    fname,
    dept,
    salary,
    ROUND(
        COALESCE(
            LAG(salary) OVER (ORDER BY dept),
            AVG(salary) OVER ()
        )::numeric,
        2
    ) AS previous_salary
FROM employees;
```