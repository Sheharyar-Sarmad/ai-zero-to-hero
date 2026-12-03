## Aggregate Functions in SQL

> Aggregate functions perform calculations on multiple rows and return a single summary value. They're used with GROUP BY to create summaries.

## IMPORTANT AGGREGATE FUNCTIONS

**COUNT()**
**SUM()**
**AVG()**
**MIN()**
**MAX()**
**ARRAY_AGG()**

## Sample table used in examples

```sql
CREATE TABLE employees(
    emp_id SERIAL PRIMARY KEY,
    fname VARCHAR(50),
    dept VARCHAR(50),
    salary INT
);
```

| emp_id | fname | dept | salary |
|--------|-------|------|--------|
| 1 | Ali | IT | 60000 |
| 2 | Sara | HR | 45000 |
| 3 | Ahmed | Finance | 50000 |
| 4 | Zain | IT | 35000 |
| 5 | Hina | HR | NULL |

---

## Query Examples

## COUNT()

```sql
SELECT COUNT(emp_id) FROM employees;   -- command
```
Counts the `emp_id` values in the employees table. Result: **5**

```sql
SELECT COUNT(*) FROM employees;        -- command
```
Counts all the rows. Result: **5**

> `COUNT(*)` counts every row. `COUNT(column)` counts only rows where that column is **not NULL**.

```sql
SELECT COUNT(salary) FROM employees;   -- Result: 4 (Hina's NULL is ignored)
SELECT COUNT(DISTINCT dept) FROM employees;   -- Result: 3 (unique depts)
```

## SUM()

```sql
SELECT SUM(salary) FROM employees;     -- command
```
Goes to the salary column, adds up all the existing values and gives one amount. Result: **190000**

> NOTE: this only works on numeric data type columns.

## AVG()

```sql
SELECT AVG(salary) FROM employees;     -- command
```
Analyzes all the data in the salary column and gives the average salary amount paid to every person in our db. Result: **47500** (190000 / 4)

> NOTE: this only works on numeric data type columns.
> NULL values are ignored: the average is divided by 4, not 5.

## MIN()

```sql
SELECT MIN(salary) FROM employees;     -- command
```
Gives the minimum salary in the salary column. Result: **35000**

## MAX()

```sql
SELECT MAX(salary) FROM employees;     -- command
```
Gives the maximum salary in the salary column. Result: **60000**

## ARRAY_AGG()

```sql
SELECT ARRAY_AGG(salary) FROM employees;   -- command
```
Combines all the values into one array. Result: `{60000,45000,50000,35000,NULL}`

```sql
SELECT ARRAY_AGG(fname ORDER BY fname) FROM employees;
-- {Ahmed,Ali,Hina,Sara,Zain}
```

---

## Multiple Aggregates in One Query

```sql
SELECT
    COUNT(*)      AS total_employees,
    SUM(salary)   AS total_salary,
    AVG(salary)   AS avg_salary,
    MIN(salary)   AS lowest,
    MAX(salary)   AS highest
FROM employees;
```

`AS` gives each result column a readable name (alias).

---

## Rounding AVG

```sql
SELECT ROUND(AVG(salary), 2) FROM employees;   -- 47500.00
```

---

## With WHERE

```sql
SELECT AVG(salary) FROM employees WHERE dept = 'IT';   -- 47500
SELECT COUNT(*) FROM employees WHERE salary > 40000;   -- 3
```

`WHERE` filters rows **before** the aggregate is calculated.

---

## With GROUP BY (preview)

```sql
SELECT dept, COUNT(*), AVG(salary)
FROM employees
GROUP BY dept;
```

| dept | count | avg |
|------|-------|-----|
| IT | 2 | 47500 |
| HR | 2 | 45000 |
| Finance | 1 | 50000 |

---

## Summary Table

| Function | Purpose | Works on | Ignores NULL? |
|----------|---------|----------|---------------|
| `COUNT(*)` | number of rows | any | No (counts all rows) |
| `COUNT(col)` | number of non-null values | any | Yes |
| `SUM()` | total | numeric | Yes |
| `AVG()` | average | numeric | Yes |
| `MIN()` | smallest value | numeric, text, date | Yes |
| `MAX()` | largest value | numeric, text, date | Yes |
| `ARRAY_AGG()` | collect values into array | any | No (keeps NULLs) |

---

## Key Takeaways

- Aggregate functions turn **many rows into one value**
- `COUNT(*)` counts rows; `COUNT(col)` skips NULLs
- `SUM` and `AVG` need numeric columns
- Most aggregates ignore NULLs
- Use `GROUP BY` to get one result per group