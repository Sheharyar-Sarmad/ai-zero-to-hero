## Many To Many Relationship

> A many-to-many relationship exists when multiple records in one table are associated with multiple records in another table.

## Simple Definition

> A many-to-many relationship means:

**ONE student can take MANY courses**
**ONE course can have MANY students**

## In a many-to-many relationship, you need THREE tables

```
┌─────────────┐     ┌──────────────────┐     ┌─────────────┐
│  students   │     │   enrollments    │     │   courses   │
│             │     │ (Junction Table) │     │             │
│ student_id  │───▶ │ student_id       │ ◀───│ course_id   │
│ name        │     │ course_id        │     │ course_name │
│ age         │     │ enrollment_date  │     │ credits     │
└─────────────┘     └──────────────────┘     └─────────────┘
```

> The junction table contains the foreign keys from BOTH tables!

Why not just two tables? You cannot store a list of courses in one student cell without breaking database rules, and you cannot store one foreign key either. Splitting the relationship into two **one-to-many** relationships solves it:

```
students 1 ──────< enrollments >────── 1 courses
```

---

# Basic SQL Queries To Implement the **Junction Table**

```sql
-- 1. Students table
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    age INTEGER
);

-- 2. Courses table
CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    credits INTEGER
);

-- 3. Junction table (Enrollments)
CREATE TABLE enrollments (
    enrollment_id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(student_id),
    course_id INTEGER REFERENCES courses(course_id),
    enrollment_date DATE DEFAULT CURRENT_DATE,
    grade VARCHAR(2),

    -- Prevent duplicate enrollments
    UNIQUE(student_id, course_id)
);
```

**What each part does**
- `REFERENCES students(student_id)` / `REFERENCES courses(course_id)`: foreign keys to both parent tables
- `enrollment_date` and `grade`: extra data that belongs to the **relationship itself**, not to the student or the course
- `UNIQUE(student_id, course_id)`: the same student cannot enroll in the same course twice

---

## Insert sample data

```sql
INSERT INTO students(name, age) VALUES
('Ali', 20), ('Sara', 22), ('Zain', 21);

INSERT INTO courses(course_name, credits) VALUES
('SQL', 3), ('Python', 4), ('Math', 3);

INSERT INTO enrollments(student_id, course_id, grade) VALUES
(1, 1, 'A'),   -- Ali   in SQL
(1, 2, 'B'),   -- Ali   in Python
(2, 1, 'A'),   -- Sara  in SQL
(2, 3, 'C'),   -- Sara  in Math
(3, 2, 'B');   -- Zain  in Python
```

| students | | courses | | enrollments | | |
|----------|-|---------|-|-------------|-|-|
| 1 Ali | | 1 SQL | | student_id | course_id | grade |
| 2 Sara | | 2 Python | | 1 | 1 | A |
| 3 Zain | | 3 Math | | 1 | 2 | B |
| | | | | 2 | 1 | A |
| | | | | 2 | 3 | C |
| | | | | 3 | 2 | B |

**Duplicate protection in action:**

```sql
INSERT INTO enrollments(student_id, course_id) VALUES (1, 1);
-- ERROR: duplicate key value violates unique constraint
-- "enrollments_student_id_course_id_key"
```

---

## Reading the data with JOIN

**Which courses does each student take?**

```sql
SELECT s.name, c.course_name, e.grade
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON c.course_id = e.course_id;
```

| name | course_name | grade |
|------|-------------|-------|
| Ali | SQL | A |
| Ali | Python | B |
| Sara | SQL | A |
| Sara | Math | C |
| Zain | Python | B |

**Who is enrolled in SQL?**

```sql
SELECT s.name
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON c.course_id = e.course_id
WHERE c.course_name = 'SQL';
-- Ali, Sara
```

**How many courses does each student take?**

```sql
SELECT s.name, COUNT(e.course_id) AS total_courses
FROM students s
LEFT JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.name;
-- Ali 2, Sara 2, Zain 1
```

**All courses of each student in one row:**

```sql
SELECT s.name, STRING_AGG(c.course_name, ', ') AS courses
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON c.course_id = e.course_id
GROUP BY s.name;
-- Ali: SQL, Python | Sara: SQL, Math | Zain: Python
```

---

## Optional improvements

**1. Delete enrollments automatically when a student or course is deleted**

```sql
student_id INTEGER REFERENCES students(student_id) ON DELETE CASCADE,
course_id INTEGER REFERENCES courses(course_id) ON DELETE CASCADE,
```

**2. Make the foreign keys required**

```sql
student_id INTEGER NOT NULL REFERENCES students(student_id),
course_id INTEGER NOT NULL REFERENCES courses(course_id),
```

**3. Composite primary key instead of `enrollment_id` + `UNIQUE`**

```sql
CREATE TABLE enrollments (
    student_id INTEGER REFERENCES students(student_id),
    course_id INTEGER REFERENCES courses(course_id),
    enrollment_date DATE DEFAULT CURRENT_DATE,
    grade VARCHAR(2),
    PRIMARY KEY (student_id, course_id)
);
```

Use your version (separate `enrollment_id`) if other tables need to reference a single enrollment.

---

## Other real-world many-to-many examples

| Table A | Junction table | Table B |
|---------|----------------|---------|
| students | enrollments | courses |
| products | order_items | orders |
| actors | movie_cast | movies |
| authors | book_authors | books |
| users | user_roles | roles |

---

## Key Takeaways

- Many-to-many always needs a **junction (bridge) table**
- The junction table holds the **foreign keys of both tables**
- It can also store relationship data (date, grade, quantity)
- `UNIQUE(student_id, course_id)` or a composite primary key prevents duplicates
- Use two `JOIN`s to read data across all three tables
- Create the two parent tables **first**, then the junction table

---

# Final Verdict

> Go to /projects/institute and complete the project after it