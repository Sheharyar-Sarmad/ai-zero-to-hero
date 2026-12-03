# PostgreSQL Notes

A structured set of Markdown notes covering PostgreSQL, from database fundamentals to advanced topics like window functions, triggers, and indexes. Each file is a self-contained lesson with explanations and SQL examples.

---

## Table of Contents

### Part 1: Database Fundamentals

| # | Topic | File |
|---|-------|------|
| 1 | Database | [1_database.md](1_database.md) |
| 2 | DB vs DBMS | [2_DB_vs_DBMS.md](2_DB_vs_DBMS.md) |
| 3 | RDBMS | [3_RDBMS.md](3_RDBMS.md) |
| 4 | DB vs Schema vs Tables | [4_DB_vs_Schema_vs_Tables.md](4_DB_vs_Schema_vs_Tables.md) |
| 5 | Create, Switch, List & Drop Databases | [5_DB_create_switch_listing_drop.md](5_DB_create_switch_listing_drop.md) |

### Part 2: Core SQL

| # | Topic | File |
|---|-------|------|
| 6 | CRUD | [6_CRUD.md](6_CRUD.md) |
| 7 | Data Types & Constraints | [7_DataType_Constraints.md](7_DataType_Constraints.md) |
| 8 | Data Refining | [8_DataRefining.md](8_DataRefining.md) |
| 9 | Relational & Logical Operators | [9_Relational_Logical.md](9_Relational_Logical.md) |
| 10 | Aggregate Functions | [10_Aggregate_function.md](10_Aggregate_function.md) |
| 11 | GROUP BY | [11_group_by.md](11_group_by.md) |
| 12 | String Functions | [12_string_function.md](12_string_function.md) |
| 13 | Exercise | [13_exercise.md](13_exercise.md) |

### Part 3: Table Design

| # | Topic | File |
|---|-------|------|
| 14 | Altering Tables | [14_altering_table.md](14_altering_table.md) |
| 15 | Naming Constraints | [15_name_constraints.md](15_name_constraints.md) |
| 16 | CASE Expression | [16_case_expression.md](16_case_expression.md) |

### Part 4: Relationships & Joins

| # | Topic | File |
|---|-------|------|
| 17 | Relationships | [17_relationship.md](17_relationship.md) |
| 18 | Foreign Key | [18.foreign.key.md](18.foreign.key.md) |
| 19 | Joins | [19_join.md](19_join.md) |
| 20 | Many-to-Many Relationship | [20_many_to_many_relationship.md](20_many_to_many_relationship.md) |
| 21 | E-commerce Project | [21_ecommerce.md](21_ecommerce.md) |

### Part 5: Advanced PostgreSQL

| # | Topic | File |
|---|-------|------|
| 22 | Views | [22_views.md](22_views.md) |
| 23 | HAVING & ROLLUP | [23_having_&_rollup_clause.md](23_having_%26_rollup_clause.md) |
| 24 | Stored Procedures | [24_stored_procedure.md](24_stored_procedure.md) |
| 25 | User Defined Functions | [25_user_defined_functions.md](25_user_defined_functions.md) |
| 26 | Window Functions | [26_windows_function.md](26_windows_function.md) |
| 27 | CTE (Common Table Expressions) | [27_CTE.md](27_CTE.md) |
| 28 | Triggers | [28_triggers.md](28_triggers.md) |
| 29 | Indexes | [29_indexes.md](29_indexes.md) |

### Part 6: What's Next

| # | Topic | File |
|---|-------|------|
| 30 | Next Steps: PostgreSQL → Production | [30_next_step.md](30_next_step.md) |

### Extra Resources

- [PostGres.pdf](PostGres.pdf): PDF reference material

---

## How to Use These Notes

1. Follow the files in numeric order. Each topic builds on the previous ones.
2. Run the SQL examples yourself in `psql` or a GUI such as pgAdmin.
3. Complete `13_exercise.md` before moving on to table design and joins.
4. Revisit the advanced topics (22-29) once you are comfortable with joins and relationships.

---

## Prerequisites

- PostgreSQL installed locally (or access to a hosted instance)
- A SQL client: `psql`, pgAdmin, DBeaver, or the VS Code PostgreSQL extension

---

## Learning Path

```text
Python → NumPy / Pandas / Visualization → DSA → Statistics & Linear Algebra
→ Machine Learning → PostgreSQL (you are here) → Linux → FastAPI
```