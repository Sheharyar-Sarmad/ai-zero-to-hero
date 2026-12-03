## Data refining

> Data refining means filtering, sorting, and cleaning raw data to get only the specific, meaningful information you need from a database.

> It uses clauses like WHERE, ORDER BY, DISTINCT, LIMIT, and LIKE to transform messy or large datasets into precise, organized results.

## Sample table used in examples

```sql
CREATE TABLE employees(
    id SERIAL PRIMARY KEY,
    fname VARCHAR(50),
    dept VARCHAR(50),
    salary INT,
    hire_date DATE
);
```

---

## CLAUSES

## WHERE
> Filters rows based on a condition (e.g., `WHERE salary > 50000`).

```sql
SELECT * FROM employees WHERE salary > 50000;
```

| Operator | Meaning |
|----------|---------|
| `=` | equal |
| `<>` or `!=` | not equal |
| `>` `<` `>=` `<=` | comparisons |
| `BETWEEN a AND b` | within range (inclusive) |
| `IN (...)` | matches any value in list |
| `IS NULL` / `IS NOT NULL` | check for empty values |

> Use `IS NULL`, never `= NULL`.

## DISTINCT
> Removes duplicate rows from the result (e.g., `SELECT DISTINCT dept FROM employees`).

```sql
SELECT DISTINCT dept FROM employees;
SELECT DISTINCT dept, salary FROM employees;  -- unique combinations
```

## ORDER BY
> Sorts results in ascending (ASC) or descending (DESC) order (e.g., `ORDER BY salary DESC`).

## LIMIT
> Restricts the number of rows returned (e.g., `LIMIT 5`).

```sql
SELECT * FROM employees ORDER BY salary DESC LIMIT 5;           -- top 5 earners
SELECT * FROM employees ORDER BY id LIMIT 5 OFFSET 10;         -- skip 10, take 5 (pagination)
```

## LIKE
> Searches for a pattern in a text column using wildcards (`%` for any characters, `_` for a single character) (e.g., `WHERE name LIKE 'A%'`).

---

## SOME IMPORTANT AND ADVANCED COMMANDS

```sql
SELECT * FROM employees
WHERE dept IN ('HR', 'Finance');   -- command
```

Same result using OR:

```sql
SELECT * FROM employees
WHERE dept = 'HR' OR dept = 'Finance';   -- command
```

```sql
SELECT * FROM employees
WHERE dept = 'IT' AND salary >= 50000;
```

---

## AND, OR difference in SQL queries

**The Difference Between AND and OR in SQL**
**These are logical operators used in the WHERE clause to combine multiple conditions. The difference is how they filter results.**

## The One-Line Answer

| Operator | What It Does |
|----------|--------------|
| AND | All conditions must be TRUE, so results are narrower (more restrictive) |
| OR | Any condition can be TRUE, so results are broader (less restrictive) |

> `AND` is evaluated before `OR`. Use parentheses to be safe:

```sql
SELECT * FROM employees
WHERE (dept = 'IT' OR dept = 'HR') AND salary > 50000;
```

Negation with `NOT`:

```sql
SELECT * FROM employees WHERE NOT dept = 'HR';
SELECT * FROM employees WHERE dept NOT IN ('HR', 'IT');
```

---

## ORDER BY

```sql
SELECT * FROM employees ORDER BY fname;   -- command
```

- By default it sorts in **ascending (ASC)** order (A to Z, small to large).
- If you want descending order, add `DESC` at the end.

```sql
SELECT * FROM employees ORDER BY fname DESC;   -- command
```

Sort by multiple columns:

```sql
SELECT * FROM employees ORDER BY dept ASC, salary DESC;
```

---

## LIKE

```sql
SELECT * FROM employees WHERE fname LIKE 'A%';
```
`'A%'` means fname starts with A, and `%` means anything can follow, any number of characters.

```sql
SELECT * FROM employees WHERE fname LIKE '%a';
```
`'%a'` means any characters before, but the value must end with `a`.

```sql
SELECT * FROM employees WHERE fname LIKE '%i%';
```
Gets all rows whose fname contains `i` anywhere.

```sql
SELECT * FROM employees WHERE dept LIKE '__';
```
Gets all rows where dept has exactly 2 characters.

```sql
SELECT * FROM employees WHERE dept LIKE '_a%';
```
Exactly one character first, then `a`, then anything of any length after it.

```sql
SELECT * FROM employees WHERE hire_date::TEXT LIKE '2019%';
```
Gets all rows hired in 2019. `::TEXT` converts a non-string value (like a DATE or INT) to text so `LIKE` can work on it.

### Wildcard Summary

| Pattern | Matches |
|---------|---------|
| `'A%'` | starts with A |
| `'%a'` | ends with a |
| `'%i%'` | contains i |
| `'__'` | exactly 2 characters |
| `'_a%'` | second character is a |

### Case sensitivity

`LIKE` is **case-sensitive** in PostgreSQL. Use `ILIKE` to ignore case:

```sql
SELECT * FROM employees WHERE fname ILIKE 'a%';   -- matches 'Ali' and 'ahmed'
```

---

## Clause Order (very important)

```sql
SELECT DISTINCT dept
FROM employees
WHERE salary > 30000
ORDER BY dept
LIMIT 5;
```

Written order: `SELECT` → `FROM` → `WHERE` → `ORDER BY` → `LIMIT`

---

## Key Takeaways

- `WHERE` filters, `DISTINCT` removes duplicates, `ORDER BY` sorts, `LIMIT` restricts
- `AND` = narrower, `OR` = broader; use parentheses to control order
- `%` = any number of characters, `_` = exactly one character
- `ILIKE` for case-insensitive search; `::TEXT` to pattern-match non-text columns