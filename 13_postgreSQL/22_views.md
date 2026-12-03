# Views

> Views are virtual tables that do not physically store data; instead, they act as a saved SQL query that runs every time the view is referenced.

> Note: the view's **definition** is saved permanently in the database. Only the **data** is virtual: it is fetched fresh from the underlying tables each time.

# Example

> Suppose I need this query a lot in my application. I would have to write it every time, or, if I am working in a corporation, other devs would write it themselves, which is not difficult but super time-consuming. Now developers (and you) can create views and access the query whenever they want.

```sql
SELECT
    o.ord_id,
    c.cust_id,
    o.ord_date,
    p.p_name,
    p.price,
    oi.quantity,
    (oi.quantity * p.price) AS total_price
FROM order_items oi
    JOIN
        products p ON oi.p_id = p.p_id
    JOIN
        orders o ON o.ord_id = oi.ord_id
    JOIN
        customers c ON o.cust_id = c.cust_id;
```

(Uses the ecommerce tables from the previous file.)

## Creating Views

```sql
CREATE VIEW billing_info AS
SELECT
    o.ord_id,
    c.cust_id,
    o.ord_date,
    p.p_name,
    p.price,
    oi.quantity,
    (oi.quantity * p.price) AS total_price
FROM order_items oi
    JOIN
        products p ON oi.p_id = p.p_id
    JOIN
        orders o ON o.ord_id = oi.ord_id
    JOIN
        customers c ON o.cust_id = c.cust_id;
```

> Now the view is created and we can access it like this:

```sql
SELECT * FROM billing_info;
```

| ord_id | cust_id | ord_date | p_name | price | quantity | total_price |
|--------|---------|----------|--------|-------|----------|-------------|
| 1 | 1 | 2024-01-01 | Laptop | 55000 | 1 | 55000 |
| 1 | 1 | 2024-01-01 | Cable | 250 | 2 | 500 |
| 2 | 2 | 2024-02-01 | Laptop | 55000 | 1 | 55000 |
| 3 | 3 | 2024-03-01 | Mouse | 500 | 1 | 500 |
| 3 | 3 | 2024-03-01 | Cable | 250 | 5 | 1250 |
| 4 | 2 | 2024-04-04 | Keyboard | 800 | 1 | 800 |

You can use a view like any table:

```sql
SELECT * FROM billing_info WHERE cust_id = 2;
SELECT ord_id, SUM(total_price) FROM billing_info GROUP BY ord_id;
```

> See how much time it saves: a few words instead of writing a long query every time. A view also gives **consistency** (everyone uses the same logic) and **security** (you can expose only some columns).
>
> But wait, there's an important and much better option than a simple view in some cases, because our goal is not only to get the work done but also to care about time and space complexity.

### Managing views

```sql
-- Replace the definition (new columns can only be added at the end)
CREATE OR REPLACE VIEW billing_info AS SELECT ... ;

-- Rename
ALTER VIEW billing_info RENAME TO billing_report;

-- Delete (does NOT delete table data)
DROP VIEW billing_info;
DROP VIEW IF EXISTS billing_info;

-- List views in psql
\dv
```

---

# Materialized Views

> A Materialized View is a database object that stores the results of a query physically on disk, rather than running the query fresh every time you look at it **[Materialized-Views]**. Think of a standard view as a shortcut link to a query, while a materialized view is a cached snapshot of the query's output.

# Query Example

```sql
CREATE MATERIALIZED VIEW billing_info_materialized AS
SELECT
    o.ord_id,
    c.cust_id,
    o.ord_date,
    p.p_name,
    p.price,
    oi.quantity,
    (oi.quantity * p.price) AS total_price
FROM order_items oi
    JOIN
        products p ON oi.p_id = p.p_id
    JOIN
        orders o ON o.ord_id = oi.ord_id
    JOIN
        customers c ON o.cust_id = c.cust_id;
```

> Retrieving output of a materialized view is the same as a standard view:

```sql
SELECT * FROM billing_info_materialized;
```

> A materialized view with a unique index gives you O(log N) lookup speed, which is effectively near O(1) in practice **[Materialized-Views]**.

```sql
CREATE UNIQUE INDEX idx_billing_mat
ON billing_info_materialized (ord_id, p_name);
```

> Note: a standard view cannot have its own index (it uses the indexes of the underlying tables). Only a materialized view can be indexed.

---

## The catch: materialized data gets stale

A materialized view is a **snapshot**. It does not update automatically when the tables change.

```sql
-- New order for Alex
INSERT INTO orders (ord_date, cust_id) VALUES ('2024-05-05', 4);
INSERT INTO order_items (ord_id, p_id, quantity) VALUES (5, 2, 2);

SELECT * FROM billing_info WHERE ord_id = 5;
-- returns the new row (view runs fresh)

SELECT * FROM billing_info_materialized WHERE ord_id = 5;
-- returns nothing (old snapshot)
```

Update the snapshot:

```sql
REFRESH MATERIALIZED VIEW billing_info_materialized;
```

Refresh without blocking readers (requires a unique index on the materialized view):

```sql
REFRESH MATERIALIZED VIEW CONCURRENTLY billing_info_materialized;
```

Managing materialized views:

```sql
DROP MATERIALIZED VIEW billing_info_materialized;

-- List in psql
\dm
```

---

## View vs Materialized View

| Feature | View | Materialized View |
|---------|------|-------------------|
| Stores data? | No (only the query) | Yes (on disk) |
| Always up to date? | Yes | No, needs `REFRESH` |
| Speed | Runs the full query each time | Fast (reads stored result) |
| Storage space | None | Uses disk space |
| Can have indexes? | No | Yes |
| Best for | Small/fast queries, real-time data | Heavy reports, dashboards, analytics |

## When to use which

- **View**: you need current data and the query is reasonably fast
- **Materialized view**: the query is slow (many joins, big aggregates) and slightly old data is acceptable (daily reports, dashboards)

---

## Key Takeaways

- A view = a saved query with a name; it stores no data
- `CREATE VIEW name AS SELECT ...` then `SELECT * FROM name`
- A materialized view = a saved query **plus** its stored result
- Materialized views are faster but need `REFRESH MATERIALIZED VIEW`
- Dropping a view never deletes the underlying table data