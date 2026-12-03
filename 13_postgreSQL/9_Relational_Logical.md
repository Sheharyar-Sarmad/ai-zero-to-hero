## Relational Operators in PostgreSQL

> Relational operators (also called comparison operators) are used to compare values in SQL queries. They're the building blocks of conditions in WHERE clauses!

## Relational Operators examples and their meaning

**< : less than**
**> : greater than**
**<= : less than or equal to**
**>= : greater than or equal to**
**= : equal to**
**!= : not equal to**

---

## Operators Table

| Operator | Meaning | Example |
|----------|---------|---------|
| `<` | less than | `WHERE salary < 40000` |
| `>` | greater than | `WHERE salary > 50000` |
| `<=` | less than or equal to | `WHERE age <= 30` |
| `>=` | greater than or equal to | `WHERE age >= 18` |
| `=` | equal to | `WHERE dept = 'IT'` |
| `!=` or `<>` | not equal to | `WHERE dept != 'HR'` |

> `<>` is the SQL standard for "not equal". PostgreSQL accepts both `!=` and `<>`.
> Use a **single** `=` for comparison (not `==`).

---

## Examples

Using the `employees` table:

| id | fname | dept | salary |
|----|-------|------|--------|
| 1 | Ali | IT | 60000 |
| 2 | Sara | HR | 45000 |
| 3 | Ahmed | Finance | 50000 |
| 4 | Zain | IT | 35000 |

```sql
SELECT * FROM employees WHERE salary > 50000;      -- Ali
SELECT * FROM employees WHERE salary >= 50000;     -- Ali, Ahmed
SELECT * FROM employees WHERE salary < 45000;      -- Zain
SELECT * FROM employees WHERE salary <= 45000;     -- Sara, Zain
SELECT * FROM employees WHERE dept = 'IT';         -- Ali, Zain
SELECT * FROM employees WHERE dept != 'IT';        -- Sara, Ahmed
```

---

## Other Useful Comparison Operators

```sql
-- BETWEEN (inclusive on both ends)
SELECT * FROM employees WHERE salary BETWEEN 40000 AND 55000;

-- IN (match any value in a list)
SELECT * FROM employees WHERE dept IN ('IT', 'HR');

-- NULL check (never use = NULL)
SELECT * FROM employees WHERE dept IS NULL;
SELECT * FROM employees WHERE dept IS NOT NULL;
```

---

## Logical Operators

Logical operators combine multiple conditions.

| Operator | Meaning | Example |
|----------|---------|---------|
| `AND` | all conditions must be true | `dept = 'IT' AND salary > 50000` |
| `OR` | at least one condition true | `dept = 'IT' OR dept = 'HR'` |
| `NOT` | reverses a condition | `NOT dept = 'IT'` |

```sql
SELECT * FROM employees
WHERE dept = 'IT' AND salary > 50000;       -- Ali

SELECT * FROM employees
WHERE dept = 'HR' OR salary > 55000;        -- Sara, Ali

SELECT * FROM employees
WHERE NOT dept = 'IT';                      -- Sara, Ahmed
```

> `AND` runs before `OR`. Use parentheses to control the order.

---

## Comparing with NULL

`NULL` means "unknown", so normal operators give no result:

```sql
SELECT NULL = NULL;     -- NULL (not true)
SELECT NULL IS NULL;    -- true
```

---

## Key Takeaways

- Relational operators compare values: `<`, `>`, `<=`, `>=`, `=`, `!=`
- Use `=` (single) for equality, `<>` or `!=` for not equal
- `BETWEEN` is inclusive; `IN` matches a list
- Use `IS NULL`, never `= NULL`
- Combine conditions with `AND`, `OR`, `NOT`