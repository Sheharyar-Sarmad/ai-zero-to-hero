## CASE Expression

> A CASE expression in PostgreSQL is a conditional expression used to evaluate conditions and return different values depending on which condition is true. If no condition is true, it returns the value specified in the ELSE clause, or NULL if ELSE is omitted.

## Syntax

```sql
CASE
    WHEN condition1 THEN result1
    WHEN condition2 THEN result2
    ELSE default_result
END
```

- Conditions are checked **top to bottom**
- The **first** true condition wins; the rest are skipped
- `END` is required; `AS alias` names the new column

## Sample table used in examples

| emp_id | fname | dept | salary |
|--------|-------|------|--------|
| 1 | Raj | IT | 50000 |
| 2 | Priya | HR | 45000 |
| 3 | Amit | IT | 60000 |
| 4 | Suman | Finance | 55000 |
| 5 | Anil | Finance | 40000 |
| 6 | Omar | Marketing | 35000 |

---

## Query Examples

### Example 1: Two categories

```sql
SELECT
    fname,
    salary,
    CASE
        WHEN salary >= 50000 THEN 'High'
        ELSE 'Low'
    END AS sal_cat
FROM employees;
```

| fname | salary | sal_cat |
|-------|--------|---------|
| Raj | 50000 | High |
| Priya | 45000 | Low |
| Amit | 60000 | High |
| Suman | 55000 | High |
| Anil | 40000 | Low |
| Omar | 35000 | Low |

### Example 2: Multiple categories

```sql
SELECT
    fname,
    salary,
    CASE
        WHEN salary >= 50000 THEN 'HIGH'
        WHEN salary >= 40000 AND salary < 50000
        THEN 'MEDIUM'
        ELSE 'LOW'
    END AS sal_cat
FROM employees;
```

| fname | salary | sal_cat |
|-------|--------|---------|
| Raj | 50000 | HIGH |
| Priya | 45000 | MEDIUM |
| Amit | 60000 | HIGH |
| Suman | 55000 | HIGH |
| Anil | 40000 | MEDIUM |
| Omar | 35000 | LOW |

> Because CASE stops at the first true condition, the `AND salary < 50000` part is optional here. Anything >= 50000 is already caught by the first `WHEN`:
> `WHEN salary >= 40000 THEN 'MEDIUM'` gives the same result.

### Example 3: CASE with LIKE

```sql
SELECT
    fname,
    dept,
    CASE
        WHEN dept LIKE 'I%' THEN 'High Rank'
        WHEN dept LIKE 'F%' THEN 'Mid Rank'
        WHEN dept LIKE 'M%' THEN 'Normal Rank'
        WHEN dept LIKE 'H%' THEN 'Normal Rank'
        ELSE 'Low Rank'
    END AS dept_rank
FROM employees;
```

| fname | dept | dept_rank |
|-------|------|-----------|
| Raj | IT | High Rank |
| Priya | HR | Normal Rank |
| Amit | IT | High Rank |
| Suman | Finance | Mid Rank |
| Anil | Finance | Mid Rank |
| Omar | Marketing | Normal Rank |

The two "Normal Rank" lines can be combined:

```sql
WHEN dept LIKE 'M%' OR dept LIKE 'H%' THEN 'Normal Rank'
```

---

## EXERCISE QUESTION

Give every employee a bonus of 10% of their salary.

### WITHOUT CASE EXPRESSION

```sql
SELECT
    fname,
    salary,
    ROUND(salary * 0.10, 0) AS Bonus
FROM employees;
```

### WITH CASE EXPRESSION

```sql
SELECT
    fname,
    salary,
    CASE
        WHEN salary > 0 THEN ROUND(salary * 0.10, 0)
    END AS bonus
FROM employees;
```

| fname | salary | bonus |
|-------|--------|-------|
| Raj | 50000 | 5000 |
| Priya | 45000 | 4500 |
| Amit | 60000 | 6000 |
| Suman | 55000 | 5500 |
| Anil | 40000 | 4000 |
| Omar | 35000 | 3500 |

Both give the same result here. The difference: the CASE version only calculates a bonus when `salary > 0`. With no `ELSE`, rows with `salary <= 0` or `NULL` salary get `NULL` instead of a bonus.

---

## More CASE patterns

### Simple CASE (compare one column to values)

```sql
SELECT fname,
    CASE dept
        WHEN 'IT' THEN 'Tech'
        WHEN 'HR' THEN 'People'
        ELSE 'Other'
    END AS dept_group
FROM employees;
```

### CASE in ORDER BY

```sql
SELECT * FROM employees
ORDER BY CASE WHEN dept = 'IT' THEN 0 ELSE 1 END, fname;   -- IT first
```

### CASE inside an aggregate

```sql
SELECT
    COUNT(CASE WHEN salary >= 50000 THEN 1 END) AS high_earners,
    COUNT(CASE WHEN salary <  50000 THEN 1 END) AS others
FROM employees;
-- high_earners = 3, others = 3
```

### CASE in UPDATE

```sql
UPDATE employees
SET salary = CASE
    WHEN dept = 'IT' THEN salary * 1.10
    ELSE salary * 1.05
END;
```

---

## Key Takeaways

- `CASE` = SQL's if / else if / else
- The **first matching** `WHEN` wins, so order matters
- No `ELSE` means unmatched rows return `NULL`
- Always finish with `END` and give the column an alias using `AS`
- It works in `SELECT`, `ORDER BY`, `UPDATE`, and inside aggregates