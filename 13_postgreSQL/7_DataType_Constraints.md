## Enhancing the previous data set

> Just like we saw, we can add the same ids as well as NULL data. To control and enhance the data we use different data types and constraints.

---

## Data Types

**Numeric: INT (DOUBLE, FLOAT, DECIMAL)**
**String: VARCHAR**
**Date: DATE**
**Boolean: BOOLEAN**

| Category | Type | Example | Notes |
|----------|------|---------|-------|
| Integer | `SMALLINT`, `INT`, `BIGINT` | `25`, `1000000` | Whole numbers |
| Decimal (exact) | `DECIMAL(p,s)` / `NUMERIC(p,s)` | `999.99` | Use for money |
| Floating (approx) | `REAL`, `FLOAT`, `DOUBLE PRECISION` | `3.14159` | Scientific data, not money |
| String | `VARCHAR(n)` | `'Sheharyar'` | Up to n characters |
| Long text | `TEXT` | long descriptions | No length limit |
| Date | `DATE` | `'2026-12-03'` | Date only |
| Date & time | `TIMESTAMP` | `'2026-12-03 10:30:00'` | Date + time |
| Boolean | `BOOLEAN` | `TRUE`, `FALSE` | Yes/No values |

---

## Constraints

> A constraint is a rule which is applied to a column.

**Primary Key** -- Uniquely identifies each row in a table. It combines NOT NULL and UNIQUE, and there can be only one per table.
**NOT NULL** -- Ensures a column cannot have empty/NULL values. Data must always be provided.
**Default** -- Sets a default value for a column when no value is provided during insertion.
**Serial** -- Auto-increments integer values (like an automatic counter). It is PostgreSQL's version of AUTO_INCREMENT.
**Unique** -- Ensures all values in a column are different. No duplicates allowed.

| Constraint | Allows NULL? | Allows duplicates? | Per table |
|------------|--------------|--------------------|-----------|
| PRIMARY KEY | No | No | Only 1 |
| UNIQUE | Yes | No | Many |
| NOT NULL | No | Yes | Many |
| DEFAULT | n/a | Yes | Many |

---

## Example Using All Constraints

```sql
CREATE TABLE person(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE,
    city VARCHAR(100) DEFAULT 'Lahore',
    is_active BOOLEAN DEFAULT TRUE,
    birth_date DATE
);
```

### Inserting data

```sql
-- id is generated automatically, city uses DEFAULT
INSERT INTO person(name, email)
VALUES ('Sheharyar', 'shery@mail.com');

INSERT INTO person(name, email, city)
VALUES ('Sarmad', 'sarmad@mail.com', 'Karachi');

SELECT * FROM person;
```

| id | name | email | city | is_active | birth_date |
|----|------|-------|------|-----------|------------|
| 1 | Sheharyar | shery@mail.com | Lahore | true | NULL |
| 2 | Sarmad | sarmad@mail.com | Karachi | true | NULL |

### What errors look like

```sql
INSERT INTO person(name) VALUES (NULL);
-- ERROR: null value in column "name" violates not-null constraint

INSERT INTO person(name, email) VALUES ('Ali', 'shery@mail.com');
-- ERROR: duplicate key value violates unique constraint

INSERT INTO person(id, name) VALUES (1, 'Ali');
-- ERROR: duplicate key value violates unique constraint "person_pkey"
```

---

## IMPORTANT RULE

> If you make a column PRIMARY KEY (with SERIAL) and provide its value manually, then every time you have to provide the value of the primary key, because the auto-increment counter does not move forward. If you want dynamic auto-increment then don't provide the value of the PRIMARY KEY.

### What really happens

- `PRIMARY KEY` alone does **not** auto-increment. Only `SERIAL` (or `GENERATED ... AS IDENTITY`) does.
- `SERIAL` uses a hidden **sequence**. Manually inserting an id does **not** advance that sequence.
- Result: later, auto-generated ids can collide with the manual ones and cause a `duplicate key` error.

```sql
INSERT INTO person(id, name) VALUES (5, 'Manual');  -- manual id, sequence not updated
INSERT INTO person(name) VALUES ('Auto');           -- sequence gives 1, 2, 3... until it hits 5 = error
```

### Fix: reset the sequence

```sql
SELECT setval('person_id_seq', (SELECT MAX(id) FROM person));
```

### Modern alternative (recommended)

```sql
CREATE TABLE person(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);
```

---

## Key Takeaways

- Data types control **what kind** of data a column accepts
- Constraints control **what rules** the data must follow
- Use `DECIMAL`/`NUMERIC` for money, not `FLOAT`
- Use `SERIAL` + `PRIMARY KEY` and **don't insert ids manually**
- `PRIMARY KEY` = `NOT NULL` + `UNIQUE`, only one per table