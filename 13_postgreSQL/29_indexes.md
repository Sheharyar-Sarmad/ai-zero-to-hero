# Indexes

> An **index** is a special database object that improves the speed of data retrieval on a table. Think of it like the index at the back of a book: instead of reading every page to find a topic, you go to the index and jump straight to the page number.

Without an index, PostgreSQL must do a **Sequential Scan** (read every row). With a suitable index, it can jump directly to the matching rows.

---

# Index Types in PostgreSQL (Overview)

PostgreSQL offers several index types. Each one is built for different kinds of data and operators.

| Type | Best for | Supported operators (typical) |
|---|---|---|
| **B-Tree** (default) | General purpose: equality, ranges, sorting | `=` `<` `<=` `>` `>=` `BETWEEN` `IN` `IS NULL` |
| **Hash** | Simple equality lookups only | `=` |
| **GiST** | Geometric data, ranges, full-text, nearest-neighbor | `&&` `@>` `<->` and more |
| **SP-GiST** | Non-balanced structures (quad-tree, k-d tree, radix tree) | `<<` `>>` `~=` `<->` and more |
| **GIN** | Multi-valued columns: arrays, `jsonb`, full-text | `@>` `<@` `&&` `@@` `?` |
| **BRIN** | Huge tables whose values correlate with physical order | `=` `<` `>` `BETWEEN` |

> **Note:** `CREATE CLUSTERED INDEX` and `CREATE NONCLUSTERED INDEX` are **SQL Server** syntax. They do **not** exist in PostgreSQL. See [Clustered vs Non-Clustered in PostgreSQL](#clustered-vs-non-clustered-in-postgresql).

---

# Basic Syntax

```sql
CREATE [UNIQUE] INDEX [CONCURRENTLY] [IF NOT EXISTS] index_name
ON table_name [USING method] (column_or_expression [ASC | DESC] [NULLS FIRST | LAST], ...)
[INCLUDE (column, ...)]
[WHERE predicate];
```

If `USING` is omitted, PostgreSQL creates a **B-Tree** index.

---

# 1. B-Tree Index (Default)

> A B-Tree (balanced tree) keeps keys sorted in a tree structure. It is the right choice for most columns.

**Structure**

- **Root node:** the top entry point of the search.
- **Intermediate (branch) nodes:** routing pointers that guide the search to the correct page.
- **Leaf nodes:** the bottom layer holding the indexed keys and pointers (TIDs) to the table rows. Leaf pages are linked, which makes range scans fast.

A lookup in a table with millions of rows usually needs only a handful of page reads (the tree is very shallow).

**Good for**

- Equality: `WHERE emp_id = 5`
- Ranges: `WHERE salary BETWEEN 40000 AND 60000`
- Sorting: `ORDER BY salary` (can avoid a separate sort)
- `IS NULL` / `IS NOT NULL`
- Prefix matching: `LIKE 'Ali%'` (needs the `C` collation or `text_pattern_ops`, see below)

```sql
CREATE INDEX idx_employees_dept
ON employees (dept);
```

**Prefix `LIKE` with a non-C collation**

```sql
CREATE INDEX idx_employees_fname_pattern
ON employees (fname text_pattern_ops);
```

---

# 2. Hash Index

> A hash index stores a hash of the column value. It supports **only equality (`=`)** comparisons, with no ranges and no sorting.

```sql
CREATE INDEX idx_employees_email_hash
ON employees USING hash (email);
```

- Since PostgreSQL 10, hash indexes are crash-safe (WAL-logged) and usable in production.
- Can be smaller than a B-Tree for long values (like long strings).
- In most cases a B-Tree is just as fast and far more flexible.

---

# 3. GiST Index (Generalized Search Tree)

> GiST is a framework for balanced, tree-structured indexes that can handle complex data types and "is this value inside / overlapping / near?" questions.

**Common uses**

- Geometric types (`point`, `box`, `circle`) and PostGIS data
- Range types (`daterange`, `tsrange`) with overlap checks (`&&`)
- Nearest-neighbor search (`ORDER BY col <-> point`)
- Full-text search (`tsvector`), though GIN is usually preferred
- **Exclusion constraints** (e.g., no overlapping bookings)

```sql
-- Example: find bookings whose period overlaps a given range
CREATE INDEX idx_bookings_period
ON bookings USING gist (period);

SELECT * FROM bookings
WHERE period && daterange('2026-12-01', '2026-12-10');
```

```sql
-- Exclusion constraint: the same room cannot be double-booked
CREATE EXTENSION IF NOT EXISTS btree_gist;

ALTER TABLE bookings
ADD CONSTRAINT no_overlap
EXCLUDE USING gist (room_id WITH =, period WITH &&);
```

---

# 4. SP-GiST Index (Space-Partitioned GiST)

> SP-GiST supports **non-balanced** partitioning structures such as quad-trees, k-d trees, and radix (prefix) trees. It works well when data naturally splits into non-overlapping regions.

**Common uses**

- 2D points (quad-tree / k-d tree)
- Text with common prefixes (radix tree), like URLs or phone numbers
- IP address ranges (`inet`)

```sql
CREATE INDEX idx_places_location
ON places USING spgist (location);
```

---

# 5. GIN Index (Generalized Inverted Index)

> GIN is an **inverted index**: it maps each individual *element* inside a column to the rows that contain it. It is built for columns that hold multiple values.

**Common uses**

- Arrays (`text[]`, `int[]`)
- `jsonb` documents
- Full-text search (`tsvector`)
- Fuzzy / `LIKE '%text%'` search with the `pg_trgm` extension

```sql
-- Arrays
CREATE INDEX idx_employees_skills
ON employees USING gin (skills);

SELECT * FROM employees WHERE skills @> ARRAY['sql'];
```

```sql
-- jsonb
CREATE INDEX idx_employees_profile
ON employees USING gin (profile);

SELECT * FROM employees WHERE profile @> '{"city": "Lahore"}';
```

```sql
-- Full-text search
CREATE INDEX idx_articles_search
ON articles USING gin (to_tsvector('english', body));

SELECT * FROM articles
WHERE to_tsvector('english', body) @@ to_tsquery('english', 'database & index');
```

```sql
-- Fuzzy matching / LIKE '%abc%' with trigrams
CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE INDEX idx_employees_fname_trgm
ON employees USING gin (fname gin_trgm_ops);

SELECT * FROM employees WHERE fname ILIKE '%har%';
```

**Trade-off:** GIN is very fast for reads but slower to build and update than B-Tree.

---

# 6. BRIN Index (Block Range Index)

> BRIN stores only the **minimum and maximum value for each block range** (a group of adjacent table pages). It is tiny compared to a B-Tree.

**Best for:** very large tables where the column value follows the physical row order, such as an append-only `created_at` timestamp or an auto-increment id (logs, events, time-series).

```sql
CREATE INDEX idx_logs_created_at
ON logs USING brin (created_at);
```

- Extremely small and cheap to maintain.
- Less precise: it narrows the search to some block ranges, then PostgreSQL scans those blocks.
- Poor choice if values are randomly scattered across the table.

---

# 7. Bloom Index (Extension)

> A Bloom index is a compact, probabilistic index useful for equality queries across **many columns** when you can't build a separate index for each combination. It may return false positives, which PostgreSQL re-checks.

```sql
CREATE EXTENSION IF NOT EXISTS bloom;

CREATE INDEX idx_employees_bloom
ON employees USING bloom (dept, fname, salary);
```

---

# Index Variations (Work on Top of the Types Above)

## Unique Index

> Guarantees that the indexed column(s) contain no duplicate values. PostgreSQL automatically creates a unique B-Tree index for every `UNIQUE` and `PRIMARY KEY` constraint.

```sql
CREATE UNIQUE INDEX idx_employees_email
ON employees (email);
```

## Composite (Multicolumn) Index

> An index on two or more columns. It speeds up queries that filter or sort by those columns **together**.

```sql
CREATE INDEX idx_employees_name
ON employees (last_name, first_name);
```

**Leftmost-prefix rule (B-Tree):** the index is most useful when the query uses the **leading** column(s).

| Query filter | Uses the index well? |
|---|---|
| `WHERE last_name = 'Khan'` | Yes |
| `WHERE last_name = 'Khan' AND first_name = 'Ali'` | Yes (best) |
| `WHERE first_name = 'Ali'` | Poorly (leading column missing) |

> **Column order matters.** Put equality-filtered and more selective columns first, then range or sort columns.

## Partial Index

> An index on only a **subset of rows**, defined with a `WHERE` clause. It is smaller and faster to maintain.

```sql
CREATE INDEX idx_employees_active
ON employees (dept)
WHERE is_active = true;
```

A partial **unique** index is also useful, for example, unique emails only among non-deleted rows:

```sql
CREATE UNIQUE INDEX idx_users_email_active
ON users (email)
WHERE deleted_at IS NULL;
```

> The query's `WHERE` must imply the index's `WHERE` for PostgreSQL to use it.

## Expression (Functional) Index

> An index on the **result of an expression or function**, not on the raw column.

```sql
CREATE INDEX idx_employees_lower_email
ON employees (LOWER(email));

-- This query can now use the index:
SELECT * FROM employees WHERE LOWER(email) = 'ali@example.com';
```

> Without it, `WHERE LOWER(email) = ...` cannot use a plain index on `email`.

## Covering Index (`INCLUDE`)

> Adds extra **non-key** columns to the leaf pages so a query can be answered from the index alone, giving an **Index-Only Scan** without visiting the table.

```sql
CREATE INDEX idx_employees_dept_covering
ON employees (dept) INCLUDE (fname, salary);

SELECT fname, salary FROM employees WHERE dept = 'IT';
```

> Index-only scans also depend on the table's **visibility map**, so regular `VACUUM` helps them work well.

## Sort Order and NULL Placement

```sql
CREATE INDEX idx_employees_salary_desc
ON employees (salary DESC NULLS LAST);
```

Match the index order to your `ORDER BY` to avoid an extra sort step.

---

# Clustered vs Non-Clustered in PostgreSQL

In SQL Server, a **clustered index** defines the physical order of the table. PostgreSQL works differently:

- **Every regular index is a secondary index** (like a non-clustered index). It is stored separately and points to rows in the **heap** (the table).
- A **primary key does not** physically sort the table. It only creates a unique B-Tree index.
- You can physically reorder a table **once** with the `CLUSTER` command:

```sql
CLUSTER employees USING idx_employees_dept;
```

- `CLUSTER` takes an exclusive lock and rewrites the table.
- The order is **not maintained** for rows inserted or updated later, so you must re-run it.

| Concept | SQL Server | PostgreSQL |
|---|---|---|
| Clustered index | `CREATE CLUSTERED INDEX ...` | Not available; use `CLUSTER` (one-time reorder) |
| Non-clustered index | `CREATE NONCLUSTERED INDEX ...` | Plain `CREATE INDEX ...` |
| Primary key | Clustered by default | Unique B-Tree index only |

---

# How PostgreSQL Uses Indexes

The query planner picks a scan method based on cost estimates. Use `EXPLAIN` / `EXPLAIN ANALYZE` to see the choice.

| Scan type | What happens |
|---|---|
| **Seq Scan** | Reads the whole table. Best when a large part of the table is needed, or the table is tiny. |
| **Index Scan** | Walks the index, then fetches each matching row from the table. |
| **Index Only Scan** | Answers entirely from the index (needs a covering index and a clean visibility map). |
| **Bitmap Index Scan** + **Bitmap Heap Scan** | Builds a bitmap of matching pages, then reads them in physical order. Good for medium selectivity and for combining several indexes with `AND` / `OR`. |

```sql
EXPLAIN ANALYZE
SELECT * FROM employees WHERE dept = 'IT';
```

---

# The Trade-off (Read vs. Write Speed)

> Indexes greatly speed up `SELECT` queries because PostgreSQL avoids a full table scan. But they have costs:

- **INSERT:** every index on the table must receive the new key.
- **UPDATE:** if an indexed column changes, the index entry must change too (this can also prevent HOT updates).
- **DELETE:** index entries are cleaned up later by `VACUUM`.
- **Disk space:** each index takes storage, sometimes as much as the table.
- **Maintenance:** more indexes mean more work for `VACUUM` and `REINDEX`.

> **Rule of thumb:** index what you actually query. Remove indexes that are never used.

---

# Why an Index Might Not Be Used

| Cause | Example / Fix |
|---|---|
| Table is small | A seq scan is cheaper. This is normal. |
| Low selectivity | `WHERE is_active = true` when 95% of rows match. Consider a partial index. |
| Function on the column | `WHERE LOWER(email) = ...` needs an expression index. |
| Leading wildcard | `LIKE '%son'` can't use B-Tree. Use `pg_trgm` + GIN. |
| Type mismatch / implicit cast | Compare with the correct data type. |
| Wrong column order in composite index | Query skips the leading column. |
| Outdated statistics | Run `ANALYZE employees;` |

---

# Managing Indexes

**Create without blocking writes**

```sql
CREATE INDEX CONCURRENTLY idx_employees_dept
ON employees (dept);
```

> `CONCURRENTLY` avoids locking out writes but is slower, and it cannot run inside a transaction block. If it fails it can leave an `INVALID` index that you must drop.

**List indexes**

```sql
-- psql shortcut
\d employees

-- SQL
SELECT indexname, indexdef
FROM pg_indexes
WHERE tablename = 'employees';
```

**Check index size and usage**

```sql
SELECT pg_size_pretty(pg_relation_size('idx_employees_dept'));

SELECT relname, indexrelname, idx_scan
FROM pg_stat_user_indexes
WHERE relname = 'employees';
```

> An index with `idx_scan = 0` over a long period is a candidate for removal.

**Rebuild an index** (bloat or corruption)

```sql
REINDEX INDEX idx_employees_dept;
REINDEX TABLE employees;
REINDEX INDEX CONCURRENTLY idx_employees_dept;
```

**Drop an index**

```sql
DROP INDEX idx_employees_dept;
DROP INDEX CONCURRENTLY IF EXISTS idx_employees_dept;
```

**Rename an index**

```sql
ALTER INDEX idx_employees_dept RENAME TO idx_emp_dept;
```

---

# Quick Cheat Sheet: Which Index Should I Use?

| Situation | Index to use |
|---|---|
| General lookups, ranges, sorting | **B-Tree** |
| Equality only on long values | **Hash** (or B-Tree) |
| Geometry, ranges, overlaps, nearest-neighbor | **GiST** |
| Prefix trees, quad-trees, IP ranges | **SP-GiST** |
| Arrays, `jsonb`, full-text, `LIKE '%x%'` | **GIN** |
| Huge append-only / time-ordered table | **BRIN** |
| Equality on many columns at once | **Bloom** |
| Enforce uniqueness | **Unique index** |
| Filter on several columns together | **Composite index** |
| Query only a subset of rows | **Partial index** |
| Query on `LOWER(col)` or another function | **Expression index** |
| Avoid visiting the table | **Covering index (`INCLUDE`)** |