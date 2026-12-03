## Database vs Schema vs Tables

**Database = The entire container (like a building) that holds everything. You connect to one database via your DATABASE_URL.**

**Schema = A logical folder/namespace inside a database that organizes tables into groups (e.g., sales, hr, analytics). The default is public.**

**Table = The actual storage unit inside a schema where data lives in rows and columns (e.g., users, orders).**

**Hierarchy: Server → Database → Schema → Table (One database can have many schemas, and each schema can have many tables).**

---

## Analogy

| Real World | PostgreSQL |
|------------|------------|
| Building | **Database** |
| Floor / Department | **Schema** |
| Filing cabinet | **Table** |
| Papers inside | **Rows** |

---

## Hierarchy Diagram

```
PostgreSQL Server
└── Database: company_db
    ├── Schema: public (default)
    │   ├── Table: users
    │   └── Table: orders
    ├── Schema: sales
    │   ├── Table: invoices
    │   └── Table: customers
    └── Schema: hr
        ├── Table: employees
        └── Table: salaries
```

---

## Comparison

| Feature | Database | Schema | Table |
|---------|----------|--------|-------|
| Level | Top | Middle | Bottom |
| Purpose | Holds everything | Organizes & groups tables | Stores actual data |
| Default | `postgres` | `public` | None |
| Connect via | `DATABASE_URL` | `search_path` / `schema.table` | Query with `SELECT` |
| Cross-access | Cannot query across databases directly | Can query across schemas | Can JOIN tables |

---

## DATABASE_URL Example

```
postgresql://username:password@localhost:5432/company_db
                                              └── database name
```

---

## SQL Examples

```sql
-- Create a schema
CREATE SCHEMA sales;

-- Create a table inside a schema
CREATE TABLE sales.invoices (
    id SERIAL PRIMARY KEY,
    amount NUMERIC(10,2)
);

-- Create a table in the default schema (public)
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100)
);

-- Query using schema.table
SELECT * FROM sales.invoices;
SELECT * FROM public.users;

-- List all schemas
\dn

-- Show current search path
SHOW search_path;

-- Drop a schema and everything inside it
DROP SCHEMA sales CASCADE;
```

---

## Why Use Schemas?

- **Organization**: group related tables (sales, hr, analytics)
- **Avoid name conflicts**: `sales.customers` and `support.customers` can coexist
- **Security**: grant permissions per schema
- **Multi-tenancy**: one schema per client

---

## Key Takeaways

- Server → Database → Schema → Table
- If you don't specify a schema, PostgreSQL uses `public`
- You connect to a **database**, not directly to a schema or table
- Use `schema.table` to be explicit