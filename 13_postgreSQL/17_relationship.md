## Relationship

> A relationship in PostgreSQL is an association between two or more tables, established using primary keys and foreign keys, to maintain data integrity and reduce data duplication.

## Why relationships?

Instead of repeating data in every row:

| order_id | customer_name | customer_city | amount |
|----------|---------------|---------------|--------|
| 1 | Ali | Lahore | 500 |
| 2 | Ali | Lahore | 750 |

We store it once and link tables with keys:

| customers | | orders | |
|-----------|-|--------|-|
| **id** (PK) | name | **id** (PK) | **customer_id** (FK) |

## Types of relationship

**One to One**
**One to Many**
**Many to Many**

| Type | Meaning | Example |
|------|---------|---------|
| 1 : 1 | one row to one row | person, passport |
| 1 : N | one row to many rows | department, employees |
| M : N | many rows to many rows | students, courses |

---

## One to One

> A One-to-One relationship is a relationship in which one record in the first table is associated with only one record in the second table, and each record in the second table is associated with only one record in the first table. A person can have only one passport, and a passport belongs to only one person.

```
person  1 ────── 1  passport
```

```sql
CREATE TABLE person(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE passport(
    id SERIAL PRIMARY KEY,
    passport_no VARCHAR(20) NOT NULL,
    person_id INT UNIQUE REFERENCES person(id)   -- UNIQUE makes it 1:1
);
```

The `UNIQUE` constraint on the foreign key is what enforces one-to-one. Without it, it becomes one-to-many.

---

## One to Many

> A One-to-Many relationship is a relationship in which one record in the first table can be associated with multiple records in the second table, but each record in the second table is associated with only one record in the first table. A department can have many employees, but each employee works in only one department.

```
department  1 ────< N  employees
```

```sql
CREATE TABLE department(
    id SERIAL PRIMARY KEY,
    dept_name VARCHAR(100) NOT NULL
);

CREATE TABLE employees(
    id SERIAL PRIMARY KEY,
    fname VARCHAR(100) NOT NULL,
    dept_id INT REFERENCES department(id)   -- FK on the "many" side
);
```

The foreign key always goes on the **"many" side**.

| department | | employees | | |
|------------|-|-----------|-|-|
| **id** | dept_name | **id** | fname | dept_id |
| 1 | IT | 1 | Ali | 1 |
| 2 | HR | 2 | Zain | 1 |
| | | 3 | Sara | 2 |

---

## Many to Many

> A Many-to-Many relationship is a relationship in which multiple records in the first table can be associated with multiple records in the second table. This relationship is implemented using a junction (bridge) table. A student can enroll in many courses, and a course can have many students.

```
students  N >────< N  courses
          (via enrollments junction table)

students 1 ────< enrollments >──── 1 courses
```

```sql
CREATE TABLE students(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE courses(
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL
);

-- Junction (bridge) table
CREATE TABLE enrollments(
    student_id INT REFERENCES students(id),
    course_id INT REFERENCES courses(id),
    PRIMARY KEY (student_id, course_id)   -- composite key prevents duplicates
);
```

| students | | courses | | enrollments | |
|----------|-|---------|-|-------------|-|
| 1 Ali | | 10 SQL | | student_id | course_id |
| 2 Sara | | 20 Python | | 1 | 10 |
| | | | | 1 | 20 |
| | | | | 2 | 10 |

Ali takes 2 courses, and SQL has 2 students.

---

## Reading related data with JOIN

```sql
SELECT e.fname, d.dept_name
FROM employees e
JOIN department d ON e.dept_id = d.id;

SELECT s.name, c.title
FROM students s
JOIN enrollments en ON s.id = en.student_id
JOIN courses c ON c.id = en.course_id;
```

---

## Summary

| Relationship | Where the FK goes | Special rule |
|--------------|-------------------|--------------|
| One to One | either table | FK is also `UNIQUE` |
| One to Many | the "many" table | none |
| Many to Many | a third junction table | composite primary key of both FKs |

---

## Key Takeaways

- Relationships link tables using **primary key** and **foreign key**
- One-to-Many is the most common type
- Many-to-Many always needs a **junction table**
- Foreign keys prevent orphan data, such as an employee with a non-existent department