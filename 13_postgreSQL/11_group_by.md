## Group By

> GROUP BY is a SQL clause used to group rows that have the same values in one or more columns, allowing aggregate functions like COUNT(), SUM(), AVG(), MIN(), and MAX() to perform calculations on each group instead of the entire table.

## Sample table used in examples

| emp_id | fname | dept | salary |
|--------|-------|------|--------|
| 1 | Ali | IT | 60000 |
| 2 | Sara | HR | 45000 |
| 3 | Ahmed | Finance | 50000 |
| 4 | Zain | IT | 35000 |
| 5 | Hina | HR | 52000 |
| 6 | Omar | Marketing | 70000 |
| 7 | Maria | Marketing | 48000 |
| 8 | Bilal | IT | 55000 |

---

## How GROUP BY Works

```
All rows  →  split into groups by dept  →  aggregate per group  →  one row per group
```

| IT group | HR group | Finance group | Marketing group |
|----------|----------|---------------|-----------------|
| Ali, Zain, Bilal | Sara, Hina | Ahmed | Omar, Maria |

---

## Query examples

### Example 1: Count employees in each department

```sql
SELECT dept,
       COUNT(emp_id)
FROM employees
GROUP BY dept;
```

`GROUP BY dept` groups all employees who belong to the same department. `COUNT(emp_id)` counts the number of employees in each department and returns one row per department.

| dept | count |
|------|-------|
| IT | 3 |
| HR | 2 |
| Finance | 1 |
| Marketing | 2 |

### Example 2: Total salary of the IT department

```sql
SELECT dept,
       SUM(salary)
FROM employees
WHERE dept = 'IT'
GROUP BY dept;
```

The `WHERE dept = 'IT'` clause first filters the table so that only employees from the IT department are included. Then `GROUP BY dept` groups those filtered rows (only the IT department), and `SUM(salary)` adds together the salaries of all IT employees, returning the total salary paid to the IT department.

| dept | sum |
|------|-----|
| IT | 150000 |

### Example 3: Filter salaries first, then group

```sql
SELECT dept,
       MAX(salary),
       COUNT(dept),
       SUM(salary)
FROM employees
WHERE salary >= 50000
GROUP BY dept;
```

The `WHERE salary >= 50000` clause first filters the table and keeps only employees whose salary is 50,000 or more. Then `GROUP BY dept` groups these filtered employees by department. For each department, `MAX(salary)` returns the highest salary, `COUNT(dept)` counts the number of employees, and `SUM(salary)` calculates the total salary paid to that department.

| dept | max | count | sum |
|------|-----|-------|-----|
| IT | 60000 | 2 | 115000 |
| HR | 52000 | 1 | 52000 |
| Finance | 50000 | 1 | 50000 |
| Marketing | 70000 | 1 | 70000 |

### Example 4: Group only departments starting with 'M'

```sql
SELECT dept,
       MAX(salary),
       COUNT(dept),
       SUM(salary)
FROM employees
WHERE dept LIKE 'M%'
GROUP BY dept;
```

The `WHERE dept LIKE 'M%'` clause filters the table and selects only those departments whose names start with the letter 'M', such as Marketing, Management, or Maintenance. Then `GROUP BY dept` groups the filtered rows by department, and for each department SQL returns the highest salary (MAX), the number of employees (COUNT), and the total salary paid (SUM).

| dept | max | count | sum |
|------|-----|-------|-----|
| Marketing | 70000 | 2 | 118000 |

---

## HAVING: filtering groups

`WHERE` filters **rows** (before grouping). `HAVING` filters **groups** (after grouping).

```sql
-- Departments with more than 1 employee
SELECT dept, COUNT(*)
FROM employees
GROUP BY dept
HAVING COUNT(*) > 1;
```

| dept | count |
|------|-------|
| IT | 3 |
| HR | 2 |
| Marketing | 2 |

```sql
-- Departments whose average salary is above 50000
SELECT dept, AVG(salary)
FROM employees
GROUP BY dept
HAVING AVG(salary) > 50000;
```

| dept | avg |
|------|-----|
| Marketing | 59000 |

| | WHERE | HAVING |
|---|-------|--------|
| Filters | individual rows | groups |
| Runs | before GROUP BY | after GROUP BY |
| Can use aggregates? | No | Yes |

---

## Grouping by multiple columns

```sql
SELECT dept, city, COUNT(*)
FROM employees
GROUP BY dept, city;
```

Creates one group for each unique combination of `dept` and `city`.

---

## Sorting grouped results

```sql
SELECT dept, SUM(salary) AS total_salary
FROM employees
GROUP BY dept
ORDER BY total_salary DESC;
```

---

## Golden Rule

Every column in `SELECT` must either be:
1. inside an **aggregate function**, or
2. listed in **GROUP BY**

```sql
-- ERROR: fname must appear in GROUP BY or be used in an aggregate function
SELECT dept, fname, COUNT(*)
FROM employees
GROUP BY dept;
```

---

## Query Execution Order

```
FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
```

---

## Key Takeaways

- `GROUP BY` returns **one row per group**
- Use aggregate functions to summarize each group
- `WHERE` filters rows **before** grouping; `HAVING` filters groups **after**
- Every non-aggregated column in `SELECT` must be in `GROUP BY`