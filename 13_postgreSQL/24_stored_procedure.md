# Stored Routine

> An SQL statement or a set of SQL statements that can be stored on the database server and called any number of times.

# Types of Stored Routine

**STORED Procedure**
**User Defined Functions**

| | Stored Procedure | User Defined Function |
|---|------------------|-----------------------|
| Called with | `CALL name(...)` | `SELECT name(...)` |
| Returns a value? | No (can use `OUT` parameters) | Yes (`RETURNS ...`) |
| Use inside a query? | No | Yes (in `SELECT`, `WHERE`, etc.) |
| Transaction control (`COMMIT`/`ROLLBACK`) | Yes | No |
| Typical use | Actions: insert, update, delete, batch jobs | Calculations and lookups |
| Available since | PostgreSQL 11 | Always |

## Sample table used in examples

```sql
CREATE TABLE employees(
    emp_id SERIAL PRIMARY KEY,
    fname VARCHAR(50),
    lname VARCHAR(50),
    email VARCHAR(100) UNIQUE,   -- UNIQUE is required for ON CONFLICT (email)
    dept VARCHAR(50),
    salary NUMERIC,
    hire_date DATE
);

INSERT INTO employees(fname, lname, email, dept, salary, hire_date) VALUES
('Raj',   'Sharma', 'raj@mail.com',   'IT', 50000, '2019-03-15'),
('Priya', 'Verma',  'priya@mail.com', 'HR', 45000, '2020-07-01'),
('Amit',  'Khan',   'amit@mail.com',  'IT', 60000, '2021-01-10');
```

---

# STORED Procedure

> A set of SQL statements and procedural logic that can perform operations such as inserting, updating, deleting and querying data.

# Query Syntax

```sql
CREATE OR REPLACE PROCEDURE procedure_name (parameter_name parameter_type, ...)
LANGUAGE plpgsql
AS $$
BEGIN
    -- procedural code here
END;
$$;
```

| Part | Meaning |
|------|---------|
| `CREATE OR REPLACE PROCEDURE` | create it, or overwrite it if it already exists |
| `(parameter_name type, ...)` | inputs of the procedure |
| `LANGUAGE plpgsql` | PostgreSQL's procedural language |
| `AS $$ ... $$` | the body, wrapped in dollar quotes |
| `BEGIN ... END;` | the block of code that runs |

# Example Query

```sql
CREATE OR REPLACE PROCEDURE update_emp_salary(
   p_emp_id INT,
   p_new_salary NUMERIC
)
LANGUAGE plpgsql
AS $$
BEGIN
     UPDATE employees
     SET salary = p_new_salary
     WHERE emp_id = p_emp_id;
END;
$$;
```

> This query defines a stored procedure in PostgreSQL named update_emp_salary that updates a specific worker's salary in the employees table using parameterized inputs. Technically, it encapsulates a data manipulation language (DML) transaction within the server database layer, eliminating the need to write raw, repetitive SQL strings in your backend code. It provides modular abstraction, improves execution performance by pre-compiling the operational query plan, and secures data by preventing SQL injection vulnerabilities through bound variables (p_emp_id and p_new_salary).

```sql
CALL update_emp_salary(3, 72000);
```

> This simply means: call the update_emp_salary procedure and update the salary to 72k where emp_id is 3.

# Whole Procedure in One

```sql
CREATE OR REPLACE PROCEDURE update_emp_salary(
   p_emp_id INT,
   p_new_salary NUMERIC
)
LANGUAGE plpgsql
AS $$
BEGIN
     UPDATE employees
     SET salary = p_new_salary
     WHERE emp_id = p_emp_id;
END;
$$;

CALL update_emp_salary(3, 72000);

SELECT * FROM employees WHERE emp_id = 3;
```

| emp_id | fname | lname | dept | salary |
|--------|-------|-------|------|--------|
| 3 | Amit | Khan | IT | 72000 |

> Naming tip: the `p_` prefix on parameters (`p_emp_id`) avoids clashes with column names.

### Improved version (checks that the employee exists)

```sql
CREATE OR REPLACE PROCEDURE update_emp_salary(
   p_emp_id INT,
   p_new_salary NUMERIC
)
LANGUAGE plpgsql
AS $$
BEGIN
     UPDATE employees
     SET salary = p_new_salary
     WHERE emp_id = p_emp_id;

     IF NOT FOUND THEN
         RAISE EXCEPTION 'Employee % does not exist', p_emp_id;
     END IF;
END;
$$;

CALL update_emp_salary(99, 50000);
-- ERROR: Employee 99 does not exist
```

---

# Task

> Now create the procedure for inserting. If you don't want to, you can see my query below.

```sql
CREATE OR REPLACE PROCEDURE add_employee(
 p_fname VARCHAR,
 p_lname VARCHAR,
 p_email VARCHAR,
 p_dept VARCHAR,
 p_salary NUMERIC
)
LANGUAGE plpgsql
AS $$
BEGIN
     INSERT INTO employees(
        fname,
        lname,
        email,
        dept,
        salary,
        hire_date
     )
     VALUES(
        p_fname,
        p_lname,
        p_email,
        p_dept,
        p_salary,
        CURRENT_DATE
     )
     ON CONFLICT (email) DO NOTHING;
END;
$$;

CALL add_employee('Sheharyar', 'Sarmad', 'sheharyar@gmail.com', 'IT', 110000.00);

SELECT * FROM employees WHERE fname = 'Sheharyar' OR lname = 'Sarmad';
```

| emp_id | fname | lname | email | dept | salary | hire_date |
|--------|-------|-------|-------|------|--------|-----------|
| 4 | Sheharyar | Sarmad | sheharyar@gmail.com | IT | 110000 | (today's date) |

How it works:
- `CURRENT_DATE` fills `hire_date` automatically, so you don't pass it
- `emp_id` is filled by `SERIAL`
- `ON CONFLICT (email) DO NOTHING` skips the insert if that email already exists, so calling it twice does not create a duplicate and does not raise an error

> `ON CONFLICT (email)` only works if `email` has a `UNIQUE` constraint (or unique index).
> Because it fails silently, you may prefer reporting a duplicate:
> `ON CONFLICT (email) DO UPDATE SET salary = EXCLUDED.salary` (update instead), or checking `FOUND` and raising a notice.

---

# User Defined Function (for comparison)

A function **returns a value** and can be used inside a query.

```sql
CREATE OR REPLACE FUNCTION get_dept_avg_salary(p_dept VARCHAR)
RETURNS NUMERIC
LANGUAGE plpgsql
AS $$
DECLARE
    avg_sal NUMERIC;
BEGIN
    SELECT AVG(salary) INTO avg_sal
    FROM employees
    WHERE dept = p_dept;

    RETURN avg_sal;
END;
$$;

SELECT get_dept_avg_salary('IT');
-- 61000 (after Amit's raise to 72000, before adding Sheharyar)

SELECT fname, salary
FROM employees
WHERE salary > get_dept_avg_salary('IT');   -- used inside a query
```

---

# Managing Routines

```sql
-- Delete
DROP PROCEDURE update_emp_salary(INT, NUMERIC);
DROP FUNCTION get_dept_avg_salary(VARCHAR);

-- List in psql
\df                  -- functions and procedures
\sf update_emp_salary   -- show the source code
```

> When dropping, include the parameter types, because PostgreSQL allows the same name with different parameters (overloading).

---

# Key Takeaways

- A stored routine is SQL logic saved on the server and reused with one call
- **Procedure** → `CALL`, performs actions; **Function** → `SELECT`, returns a value
- Parameters keep the logic reusable and protect against SQL injection (when used as values, not glued into strings)
- `CREATE OR REPLACE` lets you update a routine without dropping it
- `ON CONFLICT` needs a unique constraint on the column(s) listed