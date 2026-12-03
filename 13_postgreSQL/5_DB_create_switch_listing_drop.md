## Write this command to see all the existing DBs:

**SELECT datname FROM pg_database;** <!-- command -->

## Write this command if you want to delete any DB in the pgAdmin query tool:

**DROP DATABASE dbname;** <!-- command -->

---

## 1. Create a Database

```sql
CREATE DATABASE shop_db;
```

With options:

```sql
CREATE DATABASE shop_db
    WITH OWNER = postgres
    ENCODING = 'UTF8';
```

---

## 2. List All Databases

```sql
-- Works in pgAdmin Query Tool and psql
SELECT datname FROM pg_database;

-- Hide system templates
SELECT datname FROM pg_database WHERE datistemplate = false;
```

In `psql` terminal:

```
\l
```

---

## 3. Switch / Connect to a Database

**In psql:**

```
\c shop_db
```

**In pgAdmin:**
- Left panel → Servers → PostgreSQL → Databases → right-click the database → **Query Tool**

**Check current database:**

```sql
SELECT current_database();
```

> Note: `USE dbname;` is MySQL. It does **not** work in PostgreSQL.

---

## 4. Drop (Delete) a Database

```sql
DROP DATABASE shop_db;
```

Safer version (no error if it doesn't exist):

```sql
DROP DATABASE IF EXISTS shop_db;
```

Force drop when others are connected (PostgreSQL 13+):

```sql
DROP DATABASE shop_db WITH (FORCE);
```

### Common Error

```
ERROR: cannot drop the currently open database
ERROR: database "shop_db" is being accessed by other users
```

**Fix:**
- Connect to a different database first (e.g., `postgres`)
- Close other connections, or use `WITH (FORCE)`

---

## 5. Rename a Database

```sql
ALTER DATABASE shop_db RENAME TO store_db;
```

---

## Command Summary

| Task | Command |
|------|---------|
| Create | `CREATE DATABASE name;` |
| List all | `SELECT datname FROM pg_database;` or `\l` |
| Switch | `\c name` |
| Current DB | `SELECT current_database();` |
| Rename | `ALTER DATABASE old RENAME TO new;` |
| Delete | `DROP DATABASE name;` |

---

## Warnings

- `DROP DATABASE` is **permanent**. There is no undo.
- Always take a backup first (`pg_dump`).
- You cannot drop the database you are connected to.
- Never drop `postgres`, `template0`, or `template1`.

---

## Key Takeaways

- Use `pg_database` to list all databases
- Use `DROP DATABASE IF EXISTS` for safety
- PostgreSQL uses `\c`, not `USE`, to switch databases