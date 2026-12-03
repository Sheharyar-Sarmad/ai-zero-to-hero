## Named Constraint

> A named constraint is a database constraint that you explicitly give a name to, instead of letting the database generate one automatically. It's useful for debugging: when PostgreSQL logs an error, the name tells you exactly which rule failed. This saves a lot of time and makes edge cases easy to handle.

## Unnamed vs Named

| Unnamed (auto-generated name) | Named (your name) |
|-------------------------------|-------------------|
| `person_mob_check` | `mob_no_less_than_10dig` |
| Hard to tell what rule failed | Name explains the rule |
| Harder to drop or modify later | Easy to `DROP CONSTRAINT name` |

## Starting table

```sql
CREATE TABLE person(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    mob VARCHAR(15)
);
```

> `mob` must be a text type (`VARCHAR`). `LENGTH()` does not work on an `INT` column.

---

## Query example

```sql
SELECT * FROM person;
```

```sql
ALTER TABLE person
ADD CONSTRAINT mob_no_less_than_10dig
CHECK (LENGTH(mob) >= 10);   -- command
```

This adds a CHECK constraint named `mob_no_less_than_10dig` to the person table. Every new or updated row must have a `mob` value with at least 10 characters.

```sql
INSERT INTO person(mob)
VALUES (123);   -- command
```

Output (error):

```
ERROR: new row for relation "person" violates check constraint "mob_no_less_than_10dig"
DETAIL: Failing row contains (1, null, 123).
```

The error message shows the **constraint name**, so you instantly know the problem is the mobile number being shorter than 10 digits.

A valid insert:

```sql
INSERT INTO person(name, mob)
VALUES ('Ali', '03001234567');   -- works (11 characters)
```

---

## Without a custom name

```sql
ALTER TABLE person
ADD CHECK (LENGTH(mob) >= 10);
-- error would say: violates check constraint "person_mob_check"
```

PostgreSQL's auto-generated name tells you much less.

---

## Naming constraints when creating the table

```sql
CREATE TABLE person(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    mob VARCHAR(15),
    age INT,
    CONSTRAINT mob_min_10_chars CHECK (LENGTH(mob) >= 10),
    CONSTRAINT age_not_negative CHECK (age >= 0),
    CONSTRAINT unique_mob UNIQUE (mob)
);
```

---

## Managing named constraints

```sql
-- Drop a constraint by name
ALTER TABLE person DROP CONSTRAINT mob_no_less_than_10dig;

-- Rename a constraint
ALTER TABLE person
RENAME CONSTRAINT mob_no_less_than_10dig TO mob_min_10_digits;

-- See all constraints on a table
SELECT conname, pg_get_constraintdef(oid)
FROM pg_constraint
WHERE conrelid = 'person'::regclass;
```

In `psql`, `\d person` also lists constraints at the bottom.

---

## Important notes

- Adding a constraint **fails** if existing rows already break the rule. Fix or delete those rows first.
- A `CHECK` passes when the value is `NULL`. Add `NOT NULL` if empty values are not allowed.
- Constraint names must be unique per table.

---

## Naming convention tips

| Type | Example name |
|------|--------------|
| Check | `age_not_negative`, `mob_min_10_chars` |
| Unique | `unique_email` |
| Primary key | `pk_person` |
| Foreign key | `fk_orders_customer` |

Use clear, descriptive names that explain the **rule**, not just the column.

---

## Key Takeaways

- Named constraints = constraints with a name **you** choose
- Error messages show the name, which makes debugging much faster
- Use `ADD CONSTRAINT name ...` to create one and `DROP CONSTRAINT name` to remove it
- Choose descriptive names that explain the rule