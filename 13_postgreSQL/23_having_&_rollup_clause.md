# HAVING Clause

> The HAVING clause is used to filter the results of a query after rows have been grouped by an aggregate function (like SUM, COUNT, AVG, MAX, or MIN). Think of it as a WHERE clause, but specifically designed for groups rather than individual rows.

## Data used in examples

`billing_info_materialized` from the previous file (snapshot of the 6 order lines):

| ord_id | cust_id | p_name | price | quantity | total_price |
|--------|---------|--------|-------|----------|-------------|
| 1 | 1 | Laptop | 55000 | 1 | 55000 |
| 1 | 1 | Cable | 250 | 2 | 500 |
| 2 | 2 | Laptop | 55000 | 1 | 55000 |
| 3 | 3 | Mouse | 500 | 1 | 500 |
| 3 | 3 | Cable | 250 | 5 | 1250 |
| 4 | 2 | Keyboard | 800 | 1 | 800 |

Sum per product: Laptop 110000, Cable 1750, Keyboard 800, Mouse 500.

## WHERE vs. HAVING

**The Golden Rule**
> WHERE filters individual rows before grouping happens. It cannot see aggregate values.
> HAVING filters summary rows after grouping happens.

| | WHERE | HAVING |
|---|-------|--------|
| Filters | individual rows | groups |
| Runs | **before** GROUP BY | **after** GROUP BY |
| Can use aggregates (SUM, COUNT...)? | No | Yes |

# Example

> This query will give an error because WHERE cannot use aggregate values, but if we use the HAVING clause we will get our desired result.

```sql
SELECT p_name, SUM(total_price) FROM billing_info_materialized
     GROUP BY p_name
     WHERE SUM(total_price) > 1500;   -- ERROR
```

Two things are wrong here:
1. `WHERE` must come **before** `GROUP BY` (this order gives `syntax error at or near "WHERE"`)
2. Even in the right place, `WHERE SUM(...)` fails with `aggregate functions are not allowed in WHERE`

> Correction to the explanation: `WHERE` runs **before** grouping, not after. That is exactly why it cannot see `SUM(...)`: the sums do not exist yet when WHERE runs.

> This is a valid query.

```sql
SELECT p_name, SUM(total_price) FROM billing_info_materialized
     GROUP BY p_name
     HAVING SUM(total_price) > 1500;
```

| p_name | sum |
|--------|-----|
| Laptop | 110000 |
| Cable | 1750 |

Keyboard (800) and Mouse (500) are filtered out because their group totals are not above 1500.

### Using WHERE and HAVING together

```sql
SELECT p_name, SUM(total_price)
FROM billing_info_materialized
WHERE cust_id <> 3                 -- 1) filter rows first
GROUP BY p_name                    -- 2) group
HAVING SUM(total_price) > 500      -- 3) filter groups
ORDER BY SUM(total_price) DESC;    -- 4) sort
```

| p_name | sum |
|--------|-----|
| Laptop | 110000 |
| Keyboard | 800 |

(Cable is 500 after removing customer 3's rows, which is not above 500.)

### Execution order

```
FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
```

---

# ROLLUP

> The ROLLUP clause is an extension of the GROUP BY clause in SQL **[ROLLUP-extension]**. It allows you to generate multiple levels of grouping and subtotals within a single query, along with a grand total **[ROLLUP-extension]**. Instead of writing multiple separate queries with GROUP BY and combining them with UNION, ROLLUP does all the heavy lifting in a single, highly efficient database scan **[ROLLUP-extension]**.

# Example

> This will give the grand total count of all the total prices.

```sql
SELECT p_name, COUNT(total_price) FROM billing_info_materialized
     GROUP BY ROLLUP(p_name)
     ORDER BY SUM(total_price);
```

| p_name | count |
|--------|-------|
| Mouse | 1 |
| Keyboard | 1 |
| Cable | 2 |
| Laptop | 2 |
| NULL | 6 |

The last row (`NULL`) is the grand total: 6 order lines.

> This will give the grand total sum of all total prices.

```sql
SELECT p_name, SUM(total_price) FROM billing_info_materialized
     GROUP BY ROLLUP(p_name)
     ORDER BY SUM(total_price);
```

| p_name | sum |
|--------|-----|
| Mouse | 500 |
| Keyboard | 800 |
| Cable | 1750 |
| Laptop | 110000 |
| NULL | 113050 |

The `NULL` row is the grand total of everything.

# Issue

> The grand total name will be NULL, so we can fill it like this.
> `COALESCE(p_name, 'total')` means if any NULL value comes in p_name, fill it with 'total'.

```sql
SELECT
     COALESCE(p_name, 'total') AS p_name,
     COUNT(total_price)
FROM billing_info_materialized
     GROUP BY ROLLUP(p_name)
     ORDER BY SUM(total_price);
```

| p_name | count |
|--------|-------|
| Mouse | 1 |
| Keyboard | 1 |
| Cable | 2 |
| Laptop | 2 |
| total | 6 |

> In your original, `COALESCE(p_name, 'total')` and `p_name,` were written on separate lines with no comma between them. PostgreSQL reads the second `p_name` as an alias (it works without `AS`), but writing `AS p_name` makes it clear.

### Without ROLLUP (what it replaces)

```sql
SELECT p_name, SUM(total_price) FROM billing_info_materialized GROUP BY p_name
UNION ALL
SELECT 'total', SUM(total_price) FROM billing_info_materialized;
```

Same result, but two scans of the table instead of one.

---

## ROLLUP with two columns (subtotals)

```sql
SELECT cust_id, p_name, SUM(total_price) AS total
FROM billing_info_materialized
GROUP BY ROLLUP(cust_id, p_name)
ORDER BY cust_id, p_name;
```

| cust_id | p_name | total |
|---------|--------|-------|
| 1 | Cable | 500 |
| 1 | Laptop | 55000 |
| 1 | NULL | 55500 |
| 2 | Keyboard | 800 |
| 2 | Laptop | 55000 |
| 2 | NULL | 55800 |
| 3 | Cable | 1250 |
| 3 | Mouse | 500 |
| 3 | NULL | 1750 |
| NULL | NULL | 113050 |

- Normal rows: one per customer + product
- `NULL` product: **subtotal** for that customer
- `NULL`, `NULL`: **grand total**

> `ROLLUP(a, b)` produces groups: `(a, b)`, `(a)`, and `()`. The order of the columns matters.

---

## Telling subtotal NULLs from real NULLs

If a real value could be NULL, `COALESCE` would mislabel it. Use `GROUPING()`:

```sql
SELECT
    CASE WHEN GROUPING(p_name) = 1 THEN 'total' ELSE p_name END AS p_name,
    SUM(total_price)
FROM billing_info_materialized
GROUP BY ROLLUP(p_name);
```

`GROUPING(col)` returns `1` for a subtotal/grand-total row and `0` for a normal row.

---

## Key Takeaways

- `WHERE` filters rows **before** grouping; `HAVING` filters groups **after**
- Aggregates (`SUM`, `COUNT`...) can be used in `HAVING`, never in `WHERE`
- `ROLLUP` adds subtotals and a grand total in one query
- The grand total row shows `NULL`; use `COALESCE` (or `GROUPING`) to label it
- `ROLLUP` replaces multiple `GROUP BY` queries joined with `UNION`