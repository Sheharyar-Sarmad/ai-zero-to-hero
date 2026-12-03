## WHAT IS A DATABASE?

**An organised collection of data.
A method to organise, manipulate and access data.**

---

## Why Do We Need Databases?

- Store large amounts of data safely and permanently
- Retrieve data quickly (search, filter, sort)
- Avoid duplicate and inconsistent data
- Allow many users to access data at the same time
- Provide security (permissions, authentication)
- Support backups and recovery

---

## Real-Life Examples

| Application | Data Stored |
|-------------|-------------|
| Instagram | Users, posts, likes, comments |
| Amazon | Products, orders, customers |
| Bank | Accounts, transactions |
| School | Students, grades, attendance |

---

## Database vs File Storage

| File (Excel / Text) | Database |
|---------------------|----------|
| Slow with large data | Fast, optimised for large data |
| Hard to share safely | Multi-user access |
| Duplicates common | Constraints prevent bad data |
| Limited security | Role-based security |

---

## Types of Databases

1. **Relational (SQL)** – data in tables with rows & columns (PostgreSQL, MySQL, SQLite)
2. **NoSQL** – flexible, non-tabular
   - Document: MongoDB
   - Key-Value: Redis
   - Graph: Neo4j
   - Column: Cassandra

---

## Basic Terms

- **Table** – collection of related data (e.g., `students`)
- **Row (Record)** – a single entry
- **Column (Field)** – an attribute (e.g., `name`, `age`)
- **Primary Key** – unique ID of each row
- **Query** – a request to get/modify data

### Example Table: `students`

| id | name  | age |
|----|-------|-----|
| 1  | Ali   | 20  |
| 2  | Sara  | 22  |

```sql
SELECT * FROM students WHERE age > 20;
```

---

## Key Takeaways

- A database = organised, structured data storage
- A **DBMS** is the software used to manage it
- PostgreSQL is a powerful open-source relational database