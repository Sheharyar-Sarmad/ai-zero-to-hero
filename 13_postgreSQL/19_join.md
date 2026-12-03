## JOIN

**A JOIN in PostgreSQL is a SQL clause used to combine rows from two or more tables based on a related column, typically a Primary Key and a Foreign Key.**

## Types of Join

**...Cross Join**
**...Inner Join**
**...Right Join**
**...Left Join**

## Sample tables used in all examples

**teachers**

| teacher_id | teacher_name | subject |
|------------|--------------|---------|
| 1 | Mr. Khan | Math |
| 2 | Ms. Ali | Science |
| 3 | Mr. Raza | English |

**students**

| student_id | name | age | teacher_id |
|------------|------|-----|------------|
| 1 | Sara | 15 | 1 |
| 2 | Sam | 16 | 2 |
| 3 | Ahmed | 15 | 1 |
| 4 | Zoya | 17 | NULL |
| 5 | Sohail | 16 | 2 |

- Zoya has **no teacher** (NULL)
- Mr. Raza has **no students**

These two rows show the difference between the join types.

```sql
CREATE TABLE teachers(
    teacher_id SERIAL PRIMARY KEY,
    teacher_name VARCHAR(100),
    subject VARCHAR(100)
);

CREATE TABLE students(
    student_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    teacher_id INT REFERENCES teachers(teacher_id)
);
```

---

# CROSS JOIN

> A CROSS JOIN combines every row of one table with every row of another table, regardless of whether there is a matching column or relationship.

## Query Example Of CROSS JOIN

```sql
SELECT * FROM students CROSS JOIN teachers;   -- command
```

Result: 5 students x 3 teachers = **15 rows**. First rows:

| name | teacher_name |
|------|--------------|
| Sara | Mr. Khan |
| Sara | Ms. Ali |
| Sara | Mr. Raza |
| Sam | Mr. Khan |
| ... | ... |

No `ON` condition is used. Typical use: generating all combinations (sizes x colors, dates x products).

---

## INNER JOIN

> An INNER JOIN returns only the rows where there is a match between the specified columns in both the left (or first) and right (or second) tables.

## Query Example Of INNER JOIN

```sql
SELECT * FROM students s
INNER JOIN teachers t
ON s.teacher_id = t.teacher_id;
```

| name | age | teacher_name | subject |
|------|-----|--------------|---------|
| Sara | 15 | Mr. Khan | Math |
| Sam | 16 | Ms. Ali | Science |
| Ahmed | 15 | Mr. Khan | Math |
| Sohail | 16 | Ms. Ali | Science |

4 rows. **Zoya** (no teacher) and **Mr. Raza** (no students) are both left out.

```sql
SELECT s.name, s.age, FLOOR(AVG(s.age))
FROM students s
INNER JOIN teachers t
ON s.teacher_id = t.teacher_id
GROUP BY s.name, s.age;
```

| name | age | floor |
|------|-----|-------|
| Sara | 15 | 15 |
| Sam | 16 | 16 |
| Ahmed | 15 | 15 |
| Sohail | 16 | 16 |

> `AVG(s.age)` is calculated per group. Because you group by `name, age`, each group is one student, so the average equals their age. `FLOOR()` rounds the average down to a whole number.
> For a more useful result, group by teacher:

```sql
SELECT t.teacher_name, FLOOR(AVG(s.age)) AS avg_age
FROM students s
INNER JOIN teachers t ON s.teacher_id = t.teacher_id
GROUP BY t.teacher_name;
-- Mr. Khan 15, Ms. Ali 16
```

---

## LEFT JOIN

> A LEFT JOIN returns all the rows from the left (or first) table and the matching rows from the right (or second) table.

## Query Example Of Left Join

```sql
SELECT * FROM students s
LEFT JOIN teachers t
ON s.teacher_id = t.teacher_id;
```

| name | age | teacher_name | subject |
|------|-----|--------------|---------|
| Sara | 15 | Mr. Khan | Math |
| Sam | 16 | Ms. Ali | Science |
| Ahmed | 15 | Mr. Khan | Math |
| Zoya | 17 | NULL | NULL |
| Sohail | 16 | Ms. Ali | Science |

5 rows: **all students** are kept. Zoya has no match, so the teacher columns are `NULL`.

> Logical Query Example With Filtering

```sql
SELECT * FROM teachers t
LEFT JOIN students s
ON t.teacher_id = s.teacher_id
WHERE s.name ILIKE 'S%'
ORDER BY s.name DESC;
```

| teacher_name | name | age |
|--------------|------|-----|
| Ms. Ali | Sohail | 16 |
| Mr. Khan | Sara | 15 |
| Ms. Ali | Sam | 16 |

- `ILIKE 'S%'` keeps names starting with S (case-insensitive)
- `ORDER BY s.name DESC` sorts Z to A: Sohail, Sara, Sam

> Here `teachers` is the **left** table, so a LEFT JOIN keeps all teachers, including Mr. Raza. But the `WHERE s.name ILIKE 'S%'` filter removes rows where `s.name` is NULL, so Mr. Raza disappears. Filtering on the right table in `WHERE` makes a LEFT JOIN behave like an INNER JOIN.
> To keep unmatched teachers, move the condition into `ON`:

```sql
SELECT * FROM teachers t
LEFT JOIN students s
ON t.teacher_id = s.teacher_id AND s.name ILIKE 'S%';
```

Find rows with **no match** (students without a teacher):

```sql
SELECT s.name
FROM students s
LEFT JOIN teachers t ON s.teacher_id = t.teacher_id
WHERE t.teacher_id IS NULL;   -- Zoya
```

---

## RIGHT JOIN

> A RIGHT JOIN returns all the rows from the RIGHT (or second) table and the matching rows from the LEFT (or first) table.

## Query Example Of Right Join

```sql
SELECT * FROM students s
RIGHT JOIN teachers t
ON s.teacher_id = t.teacher_id;
```

| name | age | teacher_name | subject |
|------|-----|--------------|---------|
| Sara | 15 | Mr. Khan | Math |
| Ahmed | 15 | Mr. Khan | Math |
| Sam | 16 | Ms. Ali | Science |
| Sohail | 16 | Ms. Ali | Science |
| NULL | NULL | Mr. Raza | English |

5 rows: **all teachers** are kept. Mr. Raza has no students, so the student columns are `NULL`. Zoya is not shown because she has no teacher.

> `A RIGHT JOIN B` gives the same result as `B LEFT JOIN A`. Most people use LEFT JOIN only.

---

## Bonus: FULL JOIN

Keeps all rows from **both** tables (Zoya and Mr. Raza both appear).

```sql
SELECT * FROM students s
FULL JOIN teachers t
ON s.teacher_id = t.teacher_id;
```

---

## Summary Table

| Join | Returns | Rows in our example |
|------|---------|---------------------|
| CROSS JOIN | every combination | 15 |
| INNER JOIN | matching rows only | 4 |
| LEFT JOIN | all left + matches | 5 (includes Zoya) |
| RIGHT JOIN | all right + matches | 5 (includes Mr. Raza) |
| FULL JOIN | all rows from both | 6 |

```
INNER:  (A ∩ B)         only the overlap
LEFT:   A + (A ∩ B)     all of A
RIGHT:  B + (A ∩ B)     all of B
FULL:   A ∪ B           everything
```

---

## Tips

- Use **table aliases** (`students s`, `teachers t`) to shorten queries
- Prefix columns with the alias when both tables have the same column name (`s.teacher_id`)
- `SELECT *` repeats the `teacher_id` column from both tables. List the columns you need instead
- The `ON` condition usually matches a **foreign key** to a **primary key**

---

## Key Takeaways

- `INNER JOIN` = only matches; `LEFT JOIN` = all left rows; `RIGHT JOIN` = all right rows; `CROSS JOIN` = all combinations
- Unmatched rows get `NULL` in the other table's columns
- Filtering the outer table in `WHERE` can turn a LEFT/RIGHT join into an inner join
- Joins rely on keys: primary key and foreign key