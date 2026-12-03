## Exercise: String Functions, Aggregates and Filtering

## Sample table used in all tasks

```sql
SELECT * FROM employees;
```

| emp_id | fname | lname | dept | salary |
|--------|-------|-------|------|--------|
| 1 | Raj | Sharma | IT | 50000 |
| 2 | Priya | Verma | HR | 45000 |
| 3 | Amit | Khan | IT | 60000 |
| 4 | Suman | Das | Finance | 55000 |
| 5 | Anil | Shah | Finance | 40000 |

---

## Task 1

**Output:** `1:Raj:Sharma:IT`

**Query:**

```sql
SELECT CONCAT_WS(':', emp_id, fname, lname, dept)
FROM employees
WHERE fname = 'Raj';
```

`CONCAT_WS(':', ...)` joins all four columns using `:` as the separator. `WHERE` keeps only Raj's row.

---

## Task 2

**Output:** `1:Raj Sharma:IT:50000`

**Query:**

```sql
SELECT CONCAT_WS(':', emp_id, CONCAT_WS(' ', fname, lname), dept, salary)
FROM employees
WHERE emp_id = 1;
```

The inner `CONCAT_WS(' ', fname, lname)` builds the full name with a space. The outer one joins everything with `:`. (Function inside a function: the inner runs first.)

---

## Task 3

**Output:** `4:Suman:FINANCE`

**Query:**

```sql
SELECT CONCAT_WS(':', emp_id, fname, UPPER(dept))
FROM employees
WHERE fname = 'Suman';
```

`UPPER(dept)` converts `Finance` to `FINANCE` in the result only. The stored data stays unchanged.

---

## Task 4

**Output:**

```
I1 Raj
H2 Priya
```

**Query:**

```sql
SELECT CONCAT_WS(' ', CONCAT(LEFT(dept, 1), emp_id), fname)
FROM employees
WHERE fname IN ('Raj', 'Priya');
```

Step by step for Raj:
1. `LEFT(dept, 1)` gives `I` (first letter of IT)
2. `CONCAT('I', 1)` gives `I1`
3. `CONCAT_WS(' ', 'I1', 'Raj')` gives `I1 Raj`

`IN ('Raj', 'Priya')` matches either name.

> Note: your original output said `I1 Raju`, but the query filters on `'Raj'`, so the real output is `I1 Raj`. To get `Raju`, the data and the filter must both say `Raju`.

---

## Task 5

**Find different types of departments in the database.**

**Query:**

```sql
SELECT dept, COUNT(dept)
FROM employees
GROUP BY dept;
```

| dept | count |
|------|-------|
| IT | 2 |
| HR | 1 |
| Finance | 2 |

This shows each department **and** how many employees it has. If you only want the list of unique departments:

```sql
SELECT DISTINCT dept FROM employees;
```

---

## Task 6

**Display records with high and low salary.**

**Query:**

```sql
SELECT MAX(salary), MIN(salary) FROM employees;
```

| max | min |
|-----|-----|
| 60000 | 40000 |

To see the **full records** of the highest and lowest paid employees:

```sql
SELECT * FROM employees ORDER BY salary DESC LIMIT 1;   -- highest paid
SELECT * FROM employees ORDER BY salary ASC  LIMIT 1;   -- lowest paid
```

---

## Task 7

**How to see only the top three records in the table.**

**Query:**

```sql
SELECT * FROM employees LIMIT 3;
```

| emp_id | fname | lname | dept | salary |
|--------|-------|-------|------|--------|
| 1 | Raj | Sharma | IT | 50000 |
| 2 | Priya | Verma | HR | 45000 |
| 3 | Amit | Khan | IT | 60000 |

> Without `ORDER BY`, PostgreSQL does not guarantee which rows come first. For a reliable "top 3", add an order:

```sql
SELECT * FROM employees ORDER BY emp_id LIMIT 3;
SELECT * FROM employees ORDER BY salary DESC LIMIT 3;   -- top 3 highest paid
```

---

## Task 8

**Show records where the name starts with 'A'.**

**Query:**

```sql
SELECT * FROM employees
WHERE fname LIKE 'A%';
```

| emp_id | fname | lname | dept | salary |
|--------|-------|-------|------|--------|
| 3 | Amit | Khan | IT | 60000 |
| 5 | Anil | Shah | Finance | 40000 |

`LIKE` is case-sensitive. Use `ILIKE 'a%'` to also match lowercase `a`.

---

## Task 9

**Show the records where the length of lname is 4.**

**Query:**

```sql
SELECT * FROM employees
WHERE LENGTH(lname) = 4;
```

| emp_id | fname | lname | dept | salary |
|--------|-------|-------|------|--------|
| 3 | Amit | Khan | IT | 60000 |
| 5 | Anil | Shah | Finance | 40000 |

Another way using `LIKE` (four underscores = exactly 4 characters):

```sql
SELECT * FROM employees WHERE lname LIKE '____';
```

---

## Concepts Practiced

| Task | Concept |
|------|---------|
| 1, 2 | `CONCAT_WS`, nested functions |
| 3 | `UPPER` |
| 4 | `LEFT`, `CONCAT`, `IN` |
| 5 | `GROUP BY`, `COUNT`, `DISTINCT` |
| 6 | `MAX`, `MIN` |
| 7 | `LIMIT`, `ORDER BY` |
| 8 | `LIKE` wildcards |
| 9 | `LENGTH` |