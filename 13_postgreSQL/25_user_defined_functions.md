# User Defined Functions

> A **User-Defined Function (UDF)** is a reusable block of code stored in the database that accepts inputs, runs logic, and returns a value.

---

# User Defined Functions vs Stored Procedures

**The Core Difference**

| | Function (UDF) | Procedure (SP) |
|---|---|---|
| **Purpose** | Calculate and return data | Execute business actions |
| **Behaves like** | A formula | A processing script |

> - Functions (UDF) are designed to **calculate and return data**. They behave like formulas.
> - Procedures (SP) are designed to **execute business actions**. They behave like processing scripts.

---

# Problem

**Find the names of the employees in each department having the maximum salary.**

## Solution

```sql
CREATE OR REPLACE FUNCTION max_salary_per_dept(dept_name VARCHAR)
RETURNS TABLE (
    emp_id INT,
    fname  VARCHAR,
    dept   VARCHAR,
    salary NUMERIC
) AS $$
BEGIN
    RETURN QUERY
    SELECT
        e.emp_id,
        e.fname,
        e.dept,
        e.salary
    FROM
        employees e
    WHERE
        e.dept = dept_name
        AND e.salary = (
            SELECT MAX(emp.salary)
            FROM employees emp
            WHERE emp.dept = dept_name
        );
END;
$$ LANGUAGE plpgsql;
```

## Calling the Function

That's how we can call the function:

```sql
SELECT * FROM max_salary_per_dept('IT');
```