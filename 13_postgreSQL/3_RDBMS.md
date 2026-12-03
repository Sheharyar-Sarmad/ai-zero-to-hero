## What is RDBMS (Relational Database Management System)?

**RDBMS (Relational Database Management System) is a type of DBMS that stores data in tables with rows and columns, where tables can be related to each other through keys, and all data operations follow ACID principles.**

---

## Core Concepts

| Term | Meaning | Example |
|------|---------|---------|
| **Table (Relation)** | Collection of related data | `customers` |
| **Row (Tuple / Record)** | One entry in a table | `1, Ali, Lahore` |
| **Column (Attribute / Field)** | One property of the data | `name`, `city` |
| **Primary Key (PK)** | Uniquely identifies each row | `customer_id` |
| **Foreign Key (FK)** | Column that links to another table's PK | `orders.customer_id` |
| **Schema** | Structure/blueprint of the database | tables, columns, types |

---

## Example: Two Related Tables

**customers**

| customer_id (PK) | name | city   |
|------------------|------|--------|
| 1                | Ali  | Lahore |
| 2                | Sara | Karachi|

**orders**

| order_id (PK) | customer_id (FK) | amount |
|---------------|------------------|--------|
| 101           | 1                | 500    |
| 102           | 1                | 750    |
| 103           | 2                | 300    |

The `customer_id` in `orders` points to `customers`: this is the **relationship**.

```sql
SELECT c.name, o.amount
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id;
```

---

## Types of Relationships

1. **One-to-One (1:1)**: one user has one profile
2. **One-to-Many (1:N)**: one customer has many orders
3. **Many-to-Many (M:N)**: students and courses (needs a junction table)

---

## Key Features of RDBMS

- **Structured data**: fixed schema with data types
- **SQL support**: standard language for queries
- **Keys & constraints**: PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK
- **Data integrity**: prevents invalid or orphan data
- **ACID transactions**: Atomicity, Consistency, Isolation, Durability
- **Normalization**: reduces redundancy

---

## DBMS vs RDBMS

| DBMS | RDBMS |
|------|-------|
| Data may be stored as files, not necessarily tables | Data always stored in tables |
| Relationships between data not required | Relationships via keys |
| No guaranteed ACID | ACID compliant |
| Usually single-user | Multi-user support |
| Example: file-based systems | Example: PostgreSQL, MySQL, Oracle, SQL Server |

---

## Popular RDBMS

- **PostgreSQL**: open-source, advanced, very reliable
- **MySQL / MariaDB**: popular for web apps
- **Oracle Database**: enterprise
- **Microsoft SQL Server**: enterprise (Windows ecosystem)
- **SQLite**: lightweight, embedded

---

## Key Takeaways

- RDBMS = DBMS + tables + relationships + ACID
- Keys (PK/FK) connect tables and keep data consistent
- SQL is the language used to work with an RDBMS