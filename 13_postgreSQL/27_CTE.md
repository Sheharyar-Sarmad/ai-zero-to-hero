# CTE (Common Table Expression)

> A **Common Table Expression (CTE)** is a temporary, named result set in SQL that you can reference within a single `SELECT`, `INSERT`, `UPDATE`, or `DELETE` statement.

---

# Problem

> Write a query to find all employees who earn more than the average salary of their respective departments.

## Solution

```sql
WITH dept_avg AS (
    SELECT
        dept,
        AVG(salary) AS avg_salary
    FROM employees
    GROUP BY dept
)
SELECT
    e.emp_id,
    e.fname,
    e.dept,
    e.salary
FROM employees e
JOIN dept_avg a ON e.dept = a.dept
WHERE e.salary > a.avg_salary;
```

## How it works

1. The CTE `dept_avg` calculates the average salary for each department.
2. The main query joins `employees` with `dept_avg` on `dept`.
3. The `WHERE` clause keeps only employees whose salary is above their own department's average.