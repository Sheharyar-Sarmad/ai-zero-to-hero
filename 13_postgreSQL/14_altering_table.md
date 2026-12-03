## Altering Table

> ALTER TABLE is a SQL command used to add, remove, rename, or modify columns and constraints in an existing table.

## Starting table used in examples

```sql
CREATE TABLE person(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(100)
);
```

## Quick Reference

| Task | Command |
|------|---------|
| Add column | `ALTER TABLE t ADD COLUMN col TYPE;` |
| Drop column | `ALTER TABLE t DROP COLUMN col;` |
| Rename column | `ALTER TABLE t RENAME COLUMN old TO new;` |
| Rename table | `ALTER TABLE old RENAME TO new;` |
| Change data type | `ALTER TABLE t ALTER COLUMN col SET DATA TYPE TYPE;` |
| Set default | `ALTER TABLE t ALTER COLUMN col SET DEFAULT value;` |
| Set NOT NULL | `ALTER TABLE t ALTER COLUMN col SET NOT NULL;` |
| Add constraint | `ALTER TABLE t ADD CONSTRAINT name ...;` |

---

## Query examples

### 1. Add a column

```sql
ALTER TABLE person
ADD COLUMN age INT;   -- command
```

`ALTER TABLE person` means update the table person, and `ADD COLUMN age INT` adds a new column named age with data type INT. Existing rows get `NULL` in the new column.

```sql
-- Add with a default and constraint
ALTER TABLE person
ADD COLUMN is_active BOOLEAN DEFAULT TRUE NOT NULL;
```

### 2. Drop a column

```sql
ALTER TABLE person
DROP COLUMN age;   -- command
```

This drops the age column from the person table. The column and **all its data** are permanently deleted.

```sql
ALTER TABLE person DROP COLUMN IF EXISTS age;   -- no error if it doesn't exist
```

### 3. Rename a column

```sql
ALTER TABLE person
RENAME COLUMN name TO fname;   -- command
```

This renames the column `name` to `fname`.

### 4. Rename a table

```sql
ALTER TABLE persons
RENAME TO person;   -- command
```

This renames the table `persons` to `person`.

### 5. Change a column's data type

```sql
ALTER TABLE person
ALTER COLUMN name
SET DATA TYPE VARCHAR(50);   -- command
```

This updates the data type of the column `name` to `VARCHAR(50)`.

> If you already renamed `name` to `fname` (example 3), use `ALTER COLUMN fname` instead. The column name must match the current name.

Short form (also valid in PostgreSQL):

```sql
ALTER TABLE person ALTER COLUMN name TYPE VARCHAR(50);
```

If the data cannot be converted automatically, use `USING`:

```sql
ALTER TABLE person
ALTER COLUMN age TYPE INT USING age::INT;   -- convert text to integer
```

> Shrinking a type (e.g., `VARCHAR(100)` to `VARCHAR(50)`) fails if existing data is too long.

---

## More ALTER TABLE commands

### Set / drop a default value

```sql
ALTER TABLE person ALTER COLUMN city SET DEFAULT 'Lahore';
ALTER TABLE person ALTER COLUMN city DROP DEFAULT;
```

### Set / drop NOT NULL

```sql
ALTER TABLE person ALTER COLUMN name SET NOT NULL;
ALTER TABLE person ALTER COLUMN name DROP NOT NULL;
```

> `SET NOT NULL` fails if the column already contains NULL values.

### Add / drop constraints

```sql
ALTER TABLE person ADD CONSTRAINT unique_name UNIQUE (name);
ALTER TABLE person ADD CONSTRAINT age_check CHECK (age >= 0);
ALTER TABLE person DROP CONSTRAINT unique_name;
```

### Drop a table entirely

```sql
DROP TABLE person;
DROP TABLE IF EXISTS person;
```

---

## Check the result

In `psql`:

```
\d person
```

Or with SQL:

```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'person';
```

---

## Warnings

- `DROP COLUMN` deletes data permanently. Back up first.
- Changing a data type on a big table can be slow and lock the table.
- Always check column names: a typo like `peron` gives `relation "peron" does not exist`.

---

## Key Takeaways

- `ALTER TABLE` changes the **structure** of a table, not its rows
- Use `ADD`, `DROP`, `RENAME`, and `ALTER COLUMN` for different changes
- Use `IF EXISTS` to avoid errors
- Use `USING` when converting between incompatible types