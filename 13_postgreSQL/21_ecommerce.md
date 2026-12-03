# Intro

> We will be creating an ecommerce project, a little one. You can try it by yourself. It should contain 4 tables: customers, products, orders, order_items. Try to make it yourself, or if you want to see it, then don't just copy-paste the commands. Think it through logically, try to understand, and write the right queries by yourself.

## Table Relationships

```
customers 1 ──────< orders 1 ──────< order_items >────── 1 products
 cust_id (PK)        ord_id (PK)       item_id (PK)         p_id (PK)
 cust_name           ord_date          ord_id (FK)          p_name
                     cust_id (FK)      p_id (FK)            price
                                       quantity
```

- One customer has **many orders** (one-to-many)
- One order has **many items** (one-to-many)
- Orders and products are **many-to-many**, connected by the junction table `order_items`

---

# Working

# Creating Customers Table

```sql
CREATE TABLE customers(
   cust_id SERIAL PRIMARY KEY,
   cust_name VARCHAR(100) NOT NULL
);
```

# Creating Orders Table

```sql
CREATE TABLE orders(
   ord_id SERIAL PRIMARY KEY,
   ord_date DATE NOT NULL,
   cust_id INTEGER NOT NULL,
   FOREIGN KEY (cust_id) REFERENCES customers (cust_id)
);
```

# Creating Products Table

```sql
CREATE TABLE products (
   p_id SERIAL PRIMARY KEY,
   p_name VARCHAR(100) NOT NULL,
   price NUMERIC NOT NULL
);
```

# Creating Order_Items Table

```sql
CREATE TABLE order_items (
   item_id SERIAL PRIMARY KEY,
   ord_id INTEGER NOT NULL,
   p_id INTEGER NOT NULL,
   quantity INTEGER NOT NULL,
   FOREIGN KEY (ord_id) REFERENCES orders(ord_id),
   FOREIGN KEY (p_id) REFERENCES products(p_id)
);
```

> Create order: `customers` and `products` first (parents), then `orders`, then `order_items` (children).

---

# Inserting Data

**Creating customers**

```sql
INSERT INTO customers (cust_name)
VALUES
    ('Raju'), ('Sham'), ('Paul'), ('Alex');
```

**Creating products**

```sql
INSERT INTO products (p_name, price)
VALUES
    ('Laptop', 55000.00),
    ('Mouse', 500),
    ('Keyboard', 800.00),
    ('Cable', 250.00);
```

**Creating orders**

```sql
INSERT INTO orders (ord_date, cust_id)
VALUES
    ('2024-01-01', 1),  -- Raju first order
    ('2024-02-01', 2),  -- Sham first order
    ('2024-03-01', 3),  -- Paul first order
    ('2024-04-04', 2);  -- Sham second order
```

**Creating order_items**

```sql
INSERT INTO order_items (ord_id, p_id, quantity)
VALUES
    (1, 1, 1),  -- Raju ordered 1 Laptop
    (1, 4, 2),  -- Raju ordered 2 Cables
    (2, 1, 1),  -- Sham ordered 1 Laptop
    (3, 2, 1),  -- Paul ordered 1 Mouse
    (3, 4, 5),  -- Paul ordered 5 Cables
    (4, 3, 1);  -- Sham ordered 1 Keyboard
```

---

# Retrieving Data

```sql
SELECT * FROM customers;
SELECT * FROM products;
SELECT * FROM orders;
SELECT * FROM order_items;
```

| cust_id | cust_name |
|---------|-----------|
| 1 | Raju |
| 2 | Sham |
| 3 | Paul |
| 4 | Alex |

| p_id | p_name | price |
|------|--------|-------|
| 1 | Laptop | 55000 |
| 2 | Mouse | 500 |
| 3 | Keyboard | 800 |
| 4 | Cable | 250 |

| ord_id | ord_date | cust_id |
|--------|----------|---------|
| 1 | 2024-01-01 | 1 |
| 2 | 2024-02-01 | 2 |
| 3 | 2024-03-01 | 3 |
| 4 | 2024-04-04 | 2 |

| item_id | ord_id | p_id | quantity |
|---------|--------|------|----------|
| 1 | 1 | 1 | 1 |
| 2 | 1 | 4 | 2 |
| 3 | 2 | 1 | 1 |
| 4 | 3 | 2 | 1 |
| 5 | 3 | 4 | 5 |
| 6 | 4 | 3 | 1 |

---

# Retrieving Product Name & Quantity In Orders

```sql
SELECT p.p_name, oi.quantity
FROM order_items oi
    JOIN
        products p ON oi.p_id = p.p_id;
```

| p_name | quantity |
|--------|----------|
| Laptop | 1 |
| Cable | 2 |
| Laptop | 1 |
| Mouse | 1 |
| Cable | 5 |
| Keyboard | 1 |

`order_items` only stores `p_id`, so we JOIN `products` to get the name.

---

# Product Details Report

```sql
SELECT
    p.p_name,
    oi.quantity,
    o.ord_date
FROM order_items oi
    JOIN
        products p ON oi.p_id = p.p_id
    JOIN
        orders o ON o.ord_id = oi.ord_id;
```

| p_name | quantity | ord_date |
|--------|----------|----------|
| Laptop | 1 | 2024-01-01 |
| Cable | 2 | 2024-01-01 |
| Laptop | 1 | 2024-02-01 |
| Mouse | 1 | 2024-03-01 |
| Cable | 5 | 2024-03-01 |
| Keyboard | 1 | 2024-04-04 |

---

# Full Invoice Report

```sql
SELECT
    c.cust_name,
    p.p_name,
    p.price,
    oi.quantity,
    o.ord_date
FROM order_items oi
    JOIN
        products p ON oi.p_id = p.p_id
    JOIN
        orders o ON o.ord_id = oi.ord_id
    JOIN
        customers c ON o.cust_id = c.cust_id;
```

| cust_name | p_name | price | quantity | ord_date |
|-----------|--------|-------|----------|----------|
| Raju | Laptop | 55000 | 1 | 2024-01-01 |
| Raju | Cable | 250 | 2 | 2024-01-01 |
| Sham | Laptop | 55000 | 1 | 2024-02-01 |
| Paul | Mouse | 500 | 1 | 2024-03-01 |
| Paul | Cable | 250 | 5 | 2024-03-01 |
| Sham | Keyboard | 800 | 1 | 2024-04-04 |

---

# Checking Total Prices Spent By The Users

```sql
SELECT
    c.cust_name,
    SUM(p.price * oi.quantity) AS total_spent
FROM order_items oi
    JOIN orders o ON o.ord_id = oi.ord_id
    JOIN customers c ON c.cust_id = o.cust_id
    JOIN products p ON p.p_id = oi.p_id
GROUP BY c.cust_name
ORDER BY total_spent DESC;
```

| cust_name | total_spent |
|-----------|-------------|
| Sham | 55800 |
| Raju | 55500 |
| Paul | 1750 |

How it works:
- `price * quantity` gives the cost of each line
- `SUM(...)` adds all lines per customer (`GROUP BY`)
- `ORDER BY total_spent DESC` shows the biggest spender first

> **Alex is missing** because he has no orders, and `JOIN` (inner join) only returns matches. To include him, start from `customers` with a `LEFT JOIN`:

```sql
SELECT
    c.cust_name,
    COALESCE(SUM(p.price * oi.quantity), 0) AS total_spent
FROM customers c
    LEFT JOIN orders o ON o.cust_id = c.cust_id
    LEFT JOIN order_items oi ON oi.ord_id = o.ord_id
    LEFT JOIN products p ON p.p_id = oi.p_id
GROUP BY c.cust_name
ORDER BY total_spent DESC;
-- Sham 55800, Raju 55500, Paul 1750, Alex 0
```

`COALESCE(x, 0)` replaces NULL with 0.

---

# Comprehensive Report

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

| ord_id | cust_id | ord_date | p_name | price | quantity | total_price |
|--------|---------|----------|--------|-------|----------|-------------|
| 1 | 1 | 2024-01-01 | Laptop | 55000 | 1 | 55000 |
| 1 | 1 | 2024-01-01 | Cable | 250 | 2 | 500 |
| 2 | 2 | 2024-02-01 | Laptop | 55000 | 1 | 55000 |
| 3 | 3 | 2024-03-01 | Mouse | 500 | 1 | 500 |
| 3 | 3 | 2024-03-01 | Cable | 250 | 5 | 1250 |
| 4 | 2 | 2024-04-04 | Keyboard | 800 | 1 | 800 |

---

# Practice Questions (try on your own)

**1. Total amount of each order**

```sql
SELECT o.ord_id, SUM(p.price * oi.quantity) AS order_total
FROM orders o
JOIN order_items oi ON oi.ord_id = o.ord_id
JOIN products p ON p.p_id = oi.p_id
GROUP BY o.ord_id
ORDER BY o.ord_id;
-- 1: 55500, 2: 55000, 3: 1750, 4: 800
```

**2. Best-selling product by quantity**

```sql
SELECT p.p_name, SUM(oi.quantity) AS total_sold
FROM order_items oi
JOIN products p ON p.p_id = oi.p_id
GROUP BY p.p_name
ORDER BY total_sold DESC;
-- Cable 7, Laptop 2, Keyboard 1, Mouse 1
```

**3. Customers who never ordered**

```sql
SELECT c.cust_name
FROM customers c
LEFT JOIN orders o ON o.cust_id = c.cust_id
WHERE o.ord_id IS NULL;
-- Alex
```

**4. Number of orders per customer**

```sql
SELECT c.cust_name, COUNT(o.ord_id) AS orders_placed
FROM customers c
LEFT JOIN orders o ON o.cust_id = c.cust_id
GROUP BY c.cust_name;
```

---

# Design Notes

- `price NUMERIC` works. For money, `NUMERIC(10,2)` is stricter (2 decimals).
- Prices live only in `products`. If a price changes later, **old invoices change too**. Real systems copy the price into `order_items` (e.g., `unit_price`) when the order is placed.
- To prevent the same product appearing twice in one order, add `UNIQUE (ord_id, p_id)` to `order_items`.
- Deleting data: remove from `order_items` first, then `orders`, then `customers`/`products`, or use `ON DELETE CASCADE`.

---

# Key Takeaways

- 4 tables: `customers`, `products`, `orders`, `order_items` (junction)
- Every query follows the same chain: `order_items` → `orders` → `customers` and `order_items` → `products`
- Use **inner join** for matching data, **left join** to keep rows without matches
- Calculate totals with `SUM(price * quantity)` and `GROUP BY`