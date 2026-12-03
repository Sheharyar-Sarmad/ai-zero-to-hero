**CRUD (Create, Read, Update and Delete) operations are the most basic data manipulation methods used in all databases.**

| Letter | Operation | SQL Command |
|--------|-----------|-------------|
| C | Create | `CREATE TABLE`, `INSERT` |
| R | Read | `SELECT` |
| U | Update | `UPDATE` |
| D | Delete | `DELETE` |

## Create
## Read
## Update
## Delete

---

# Create

A table is a collection of related data held in a table format within a database.

## How to create a table

```sql
CREATE TABLE person(
    id INT,
    name VARCHAR(100),
    city VARCHAR(100)
); -- command for creating a table inside a db
```

> Syntax: `column_name DATATYPE` (no colon). Writing `id: int` gives a syntax error.

With a primary key (best practice):

```sql
CREATE TABLE person(
    id INT PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(100)
);
```

---

## Inserting data into table

## 1st COMMAND (with column names)

```sql
INSERT INTO person(id, name, city)  -- command
VALUES (101, 'Sheharyar', 'Lahore'); -- command
```

## 2nd COMMAND (without column names)

```sql
INSERT INTO person VALUES (102, 'Sarmad', 'Lahore'); -- command
```

> Without column names, you must provide values for **all** columns, in the same order as the table.

## 3rd way: inserting more than one row

```sql
INSERT INTO person  -- or INSERT INTO person(id, name, city) as well
VALUES
(103, 'Sham', 'Mumbai'),
(104, 'Paul', 'Chennai');  -- no comma after the last row
```

> If you skip the column list, the query only runs if you provide all three values.

---

## Reading Data

```sql
SELECT * FROM person;               -- * means get all the columns from the table
SELECT name FROM person;            -- get a single column
SELECT name, city FROM person;      -- get two or more columns
```

Filtering with `WHERE`:

```sql
SELECT * FROM person WHERE city = 'Lahore';
```

---

## Update data

```sql
UPDATE person                -- command
SET city = 'Lahore'          -- command (use single quotes for text)
WHERE id = 2;                -- command
```

**Another real-life tricky example**

```sql
UPDATE person
SET city = 'Lahore'
WHERE city = 'Karachi';

COMMIT;

SELECT * FROM person WHERE city = 'Lahore';  -- verify the change
```

> Warning: `UPDATE` without `WHERE` changes **every row** in the table.
> `COMMIT;` saves changes when you are inside a transaction (`BEGIN;`). In pgAdmin's default auto-commit mode it is not required.

Update multiple columns:

```sql
UPDATE person
SET name = 'Ali', city = 'Karachi'
WHERE id = 101;
```

---

## Deleting data

```sql
DELETE FROM person
WHERE id = 101;
```

> Warning: `DELETE FROM person;` without `WHERE` deletes **all rows**.

| Command | What it does |
|---------|--------------|
| `DELETE FROM person WHERE id = 1;` | Removes specific rows |
| `DELETE FROM person;` | Removes all rows (table stays) |
| `TRUNCATE TABLE person;` | Removes all rows quickly (table stays) |
| `DROP TABLE person;` | Removes the table itself |

---

## Key Takeaways

- CRUD = `INSERT` / `SELECT` / `UPDATE` / `DELETE`
- Text values use **single quotes** `'Lahore'`, not double quotes
- **Always use `WHERE`** with `UPDATE` and `DELETE`
- Test with `SELECT ... WHERE` first, then run `UPDATE` / `DELETE`