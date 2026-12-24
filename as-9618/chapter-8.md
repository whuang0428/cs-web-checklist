# AS 9618 Chapter 8: Databases

<div class="chapter-meta"><strong>AS 9618 · Paper 1</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: relational database concepts; normalisation; DBMS features; DDL and DML.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


## Syllabus Map

Chapter 8 contains three syllabus sections:

| Syllabus section | Main focus |
| --- | --- |
| **8.1 Database Concepts** | file-based approach, relational model, keys, E-R diagrams, normalisation |
| **8.2 Database Management Systems** | DBMS features, data dictionary, data security, data integrity, query processor |
| **8.3 DDL and DML** | SQL as DDL and DML, `CREATE TABLE`, `ALTER TABLE`, `SELECT`, `INSERT`, `DELETE`, `UPDATE` |

---

<span id="_4-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to model data, normalise relations, explain the DBMS and write SQL.

### Model the database

<span lang="zh-CN">从实体、属性和键建立表之间的准确关系。</span>

- Represent each entity as a table containing attributes and tuples.
- Choose a primary key that uniquely identifies each record.
- Use foreign keys and linking tables to implement relationships and referential integrity.

**Exam cue:** Label keys and cardinality clearly on an entity-relationship model.

### Normalise to 3NF

<span lang="zh-CN">逐级消除重复组、部分依赖和传递依赖。</span>

- First normal form removes repeating groups and gives fields atomic values.
- Second normal form excludes partial dependency of a non-key field on any candidate key.
- Third normal form removes non-key dependency on another non-key attribute.

**Exam cue:** Show the new relations, primary keys and foreign keys at every stage.

### Explain DBMS functions

<span lang="zh-CN">数据库管理系统的功能要与集中控制数据联系起来。</span>

- A data dictionary stores metadata about tables, fields, types and constraints.
- Access rights, validation and backup support security, integrity and recovery.
- A query processor, logical schema and developer interface provide controlled data access.

**Exam cue:** State the DBMS feature and the specific benefit it provides.

### Write SQL

<span lang="zh-CN">先判断题目要求定义结构还是查询与修改数据。</span>

- Use DDL such as `CREATE TABLE` and `ALTER TABLE` to define database structures.
- Use `SELECT`, `WHERE`, `ORDER BY`, grouping and joins to retrieve required data.
- Use `INSERT`, `UPDATE` and `DELETE` to change records safely.

**Exam cue:** Check table names, join fields, conditions and required output columns.

---

## 8.1 Database Concepts

### File-based approach

Sources: [9618/12 · October/November 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=7); [9618/13 · May/June 2023 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=6); [9618/11 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=4); [9618/11 · October/November 2023 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=5).

#### Meaning

A **file-based approach** stores data in separate files, usually created for one specific application.

<span lang="zh-CN">中文理解</span>：
<span lang="zh-CN">就是每个程序自己管自己的文件</span>。<span lang="zh-CN">比如</span> repair data <span lang="zh-CN">一个文件</span>，customer data <span lang="zh-CN">一个文件</span>，invoice data <span lang="zh-CN">又一个文件</span>。<span lang="zh-CN">这样简单</span>，<span lang="zh-CN">但容易重复</span>、<span lang="zh-CN">难维护</span>。

#### Limitations

| Limitation | Brief Chinese Support | Exam-style phrasing |
| --- | --- | --- |
| Data duplication / redundancy | <span lang="zh-CN">同一数据在多个文件重复存储</span> | same data stored more than once |
| Data inconsistency | <span lang="zh-CN">一个文件更新了</span>，<span lang="zh-CN">另一个没更新</span> | data may become inconsistent |
| Data isolation | <span lang="zh-CN">数据分散在不同文件中</span> | data stored in separate files |
| Program-data dependence | <span lang="zh-CN">文件结构变了</span>，<span lang="zh-CN">程序也要改</span> | file structure is dependent on program |
| Difficult to query | <span lang="zh-CN">很难跨文件查找复杂信息</span> | difficult to search / retrieve related data |
| Poor security | <span lang="zh-CN">权限不好统一控制</span> | difficult to control access rights |
| Poor integrity | <span lang="zh-CN">不容易统一验证数据正确性</span> | difficult to maintain data integrity |

#### Exam-style answer

> A file-based approach can cause data redundancy because the same customer data may be stored in several files. A relational database reduces redundancy by storing customer data once in a CUSTOMER table and linking it to other tables using a foreign key.

---

### Relational database

Sources: [9618/13 · May/June 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=6); [9618/11 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=5); [9618/13 · October/November 2024 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=5); [9618/12 · October/November 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=3).

#### Definition

> A relational database stores data in tables. Tables are linked using primary keys and foreign keys.

<span lang="zh-CN">中文理解</span>：
relational database <span lang="zh-CN">的核心就是</span> **<span lang="zh-CN">分表</span> + <span lang="zh-CN">关联</span>**。<span lang="zh-CN">不是把所有数据塞进一个大表</span>，<span lang="zh-CN">而是把</span> customer、repair、part、invoice <span lang="zh-CN">等分开放</span>，<span lang="zh-CN">再用</span> key <span lang="zh-CN">连接</span>。

#### Core terms

| Term | Meaning | Brief Chinese Support |
| --- | --- | --- |
| Entity | something about which data is stored | <span lang="zh-CN">要存储的对象</span>，<span lang="zh-CN">如</span> CUSTOMER / REPAIR |
| Table / relation | a set of records about one entity | <span lang="zh-CN">表</span> |
| Attribute / field | one item of data stored for an entity | <span lang="zh-CN">字段</span> / <span lang="zh-CN">列</span> |
| Tuple / record | one row in a table | <span lang="zh-CN">一条记录</span> / <span lang="zh-CN">一行</span> |
| Domain | set of allowed values for an attribute | <span lang="zh-CN">一个字段允许的值范围</span> |
| Primary key | attribute(s) that uniquely identify a record | <span lang="zh-CN">主键</span>，<span lang="zh-CN">唯一识别一行</span> |
| Candidate key | attribute(s) that could be chosen as primary key | <span lang="zh-CN">候选键</span>，<span lang="zh-CN">可以当主键</span> |
| Secondary key | attribute used to retrieve a group of records; it does not have to be unique | <span lang="zh-CN">辅助检索键</span>，<span lang="zh-CN">可以重复</span> |
| Foreign key | attribute that references primary key in another table | <span lang="zh-CN">外键</span>，<span lang="zh-CN">连接另一张表</span> |
| Referential integrity | foreign key values must match existing primary key values or be null | <span lang="zh-CN">外键必须引用真实存在的主键</span> |
| Indexing | a separate ordered structure of key values and record pointers | <span lang="zh-CN">用键值和记录位置加快检索</span> |

---

### Primary key

Sources: [9618/13 · May/June 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=5); [9618/13 · May/June 2024 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=6); [9618/12 · May/June 2024 · Q4(b), Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=7); [9618/11 · May/June 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=7); [9618/13 · October/November 2024 · Q4(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=4); [9618/13 · October/November 2024 · Q4(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=5); [9618/13 · May/June 2023 · Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=6); [9618/12 · October/November 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=3); [9618/12 · October/November 2023 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=4).

#### Exam-style answer

> A primary key is an attribute or set of attributes that uniquely identifies each record in a table.

#### Important points

+ must be **unique**
+ cannot normally be **NULL**
+ each table should have a primary key
+ can be one field or a **composite key**

#### Example

```sql
CUSTOMER(CustomerID, FirstName, LastName, ContactNumber)
```

`CustomerID` is suitable because each customer has a different ID.

---

### Candidate key

Sources: [9618/11 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=5); [9618/11 · May/June 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=8).

#### Exam-style answer

> A candidate key is a **minimal** attribute or set of attributes that uniquely identifies a record and could be selected as the primary key. Removing an attribute from a composite candidate key would lose uniqueness.

#### Example

In a table:

```text
STUDENT(StudentID, Email, PassportNumber, FirstName, LastName)
```

Possible candidate keys:

+ `StudentID`
+ `Email`
+ `PassportNumber`

Only one is chosen as the **primary key**, but all three could uniquely identify a student.

---

### Secondary key

Sources: [9618/13 · May/June 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=6).

#### Exam-style answer

> A secondary key is an attribute used to find a group of records and does not have to contain unique values.

For example, `ClassCode` can retrieve every student in one class. Several students may have the same `ClassCode`, so it is not suitable as the primary key.

The 2023 mark scheme also accepts a candidate key not selected as the primary key. Do not infer that a secondary key must be unique: an additional retrieval key can select several records.

---

### Foreign key

Sources: [9618/12 · May/June 2024 · Q4(c), Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=7); [9618/12 · October/November 2024 · Q6(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=7); [9618/11 · May/June 2024 · Q6(a), Q6(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=7); [9618/13 · May/June 2024 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=6); [9618/13 · October/November 2024 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=4); [9618/13 · October/November 2024 · Q4(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=5).

#### Exam-style answer

> A foreign key is an attribute in one table that refers to the primary key in another table.

#### Example

```text
REPAIR(RepairNumber, StartDate, EndDate, CustomerID, Device)
CUSTOMER(CustomerID, FirstName, LastName, ContactNumber)
```

`CustomerID` in `REPAIR` is a foreign key because it references `CustomerID` in `CUSTOMER`.

#### Common exam task

Given:

```text
SALE(SaleID, BatchID, CustomerID, Quantity, Date)
BATCH(BatchID, Type, Flavour, Size, SellingPrice, EndDate)
CUSTOMER(CustomerID, CompanyName, EmailAddress, TelephoneNumber)
```

Foreign keys in `SALE`:

| Foreign key | References table |
| --- | --- |
| `BatchID` | `BATCH` |
| `CustomerID` | `CUSTOMER` |

---

### Referential integrity

Sources: [9618/11 · October/November 2025 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=6); [9618/12 · October/November 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=3); [9618/12 · May/June 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=4); [9618/13 · October/November 2024 · Q4(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=5); [9618/11 · May/June 2023 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=4).

#### Exam-style answer

> Referential integrity requires a non-null foreign key to match an existing key in the referenced table. Updates/deletions must preserve that relationship, for example by rejecting a change or applying a configured cascade. Null is allowed only if the field permits it.

#### Brief Chinese Support

<span lang="zh-CN">如果</span> `REPAIR.CustomerID = "C102"`，<span lang="zh-CN">那么</span> `CUSTOMER` <span lang="zh-CN">表里必须真的有</span> `CustomerID = "C102"`。
<span lang="zh-CN">不能出现</span> repair <span lang="zh-CN">记录属于一个不存在的</span> customer。

#### Why it matters

+ prevents orphan records
+ keeps relationships valid
+ improves data consistency
+ prevents invalid foreign key values

---

### Indexing

Sources: [9618/13 · May/June 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=6). Related question: the secondary-key row assesses locating data using an alternative key. Index structures, lookup efficiency and maintenance costs are explanations extending beyond this question.

An **index** is an additional structure associating search-key values with the locations of matching records.

#### Benefits

+ a suitable index can locate matching records without scanning the whole table
+ records matching a secondary key, such as one postcode or class, can be located more quickly

#### Costs

+ the index requires additional storage
+ inserts, deletes and key updates must also update the index

Example: an index on `CustomerID` can point directly to one customer, while an index on the secondary key `Town` can point to every customer in the selected town.

---

### Relationships

Sources: [9618/13 · May/June 2024 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=5); [9618/13 · May/June 2024 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=6); [9618/12 · May/June 2024 · Q4(a), Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=7); [9618/11 · May/June 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=7); [9618/12 · October/November 2024 · Q6(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=7); [9618/13 · May/June 2023 · Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=6).

#### One-to-one

One record in table A links to one record in table B.

Example:

```text
EMPLOYEE ---- LOGIN_DATA
```

Each employee must have one login record. Each login record belongs to one employee.

Use `EmployeeID` as both the primary key of `LOGIN_DATA` and a foreign key to `EMPLOYEE`. Alternatively, give the login its own key and make its employee reference unique and non-null. Both designs prevent a second login for the same employee. They still allow an employee without a login. To enforce the full rule, the system must also create both records together and prevent removal of a required login on its own.

#### One-to-many

One record in table A links to many records in table B.

Example:

```text
CUSTOMER ---- REPAIR
```

One customer can have many repairs, but each repair belongs to one customer.

#### Many-to-many

Many records in table A link to many records in table B.

Example:

```text
REPAIR ---- PART
```

One repair can use many parts.
One part can be used in many repairs.

This is implemented using a **linking table**:

```text
REPAIR_PART(PartID, RepairNumber, Quantity)
```

#### Exam-style wording

> A many-to-many relationship is implemented by creating a linking table that contains the primary keys from both tables as foreign keys.

---

### E-R diagrams

#### What to show

An E-R diagram normally shows:

+ entities / tables
+ relationships between entities
+ one-to-many / many-to-many relationships
+ linking tables where needed

#### Example

```mermaid
erDiagram
    CUSTOMER ||--o{ REPAIR : makes
    REPAIR ||--o{ REPAIR_PART : uses
    PART ||--o{ REPAIR_PART : included_in
```

#### Exam advice

If you see a table like:

```text
REPAIR_PART(PartID, RepairNumber, Quantity)
```

that usually means it is a **linking table** between `REPAIR` and `PART`.

---

## Normalisation

Sources: [9618/13 · May/June 2024 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=6); [9618/12 · May/June 2024 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=7); [9618/13 · May/June 2023 · Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=6); [9618/13 · October/November 2024 · Q4(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=5); [9618/11 · May/June 2023 · Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=4).

### Why normalise?

#### Exam-style answer

> Normalisation reduces data redundancy and helps avoid update, insert and delete anomalies.

<span lang="zh-CN">中文理解</span>：
normalisation <span lang="zh-CN">就是把</span>“<span lang="zh-CN">乱的大表</span>”<span lang="zh-CN">拆成</span>“<span lang="zh-CN">结构清楚的小表</span>”，<span lang="zh-CN">减少重复</span>，<span lang="zh-CN">避免数据改一处漏一处</span>。

#### Benefits

| Benefit | Brief Chinese Support | Exam-style phrasing |
| --- | --- | --- |
| Reduces redundancy | <span lang="zh-CN">减少重复数据</span> | reduces data duplication |
| Improves consistency | <span lang="zh-CN">数据更一致</span> | improves data consistency |
| Avoids update anomaly | <span lang="zh-CN">修改数据时不用改很多地方</span> | avoids update anomalies |
| Avoids insert anomaly | <span lang="zh-CN">可以插入某类数据而不依赖其他数据</span> | avoids insert anomalies |
| Avoids delete anomaly | <span lang="zh-CN">删除一条记录不会误删其他重要信息</span> | avoids delete anomalies |
| Improves integrity | <span lang="zh-CN">数据更准确完整</span> | improves data integrity |

---

### First Normal Form: 1NF

#### Rule

> A table is in 1NF if it has no repeating groups and each field contains atomic values.

<span lang="zh-CN">中文理解</span>：
<span lang="zh-CN">一格里面只能放一个值</span>，<span lang="zh-CN">不能放列表</span>。

#### Bad example

| StudentID | Name | Subjects |
| --- | --- | --- |
| S01 | Amy | Maths, CS, Physics |

Problem: `Subjects` contains a repeating group.

#### Better design

| StudentID | Name |
| --- | --- |
| S01 | Amy |

| StudentID | Subject |
| --- | --- |
| S01 | Maths |
| S01 | CS |
| S01 | Physics |

---

### Second Normal Form: 2NF

#### Rule

> A table is in 2NF if it is in 1NF and every non-key attribute depends on each candidate key in full. A non-key attribute here means one that belongs to no candidate key.

<span lang="zh-CN">中文理解</span>：
<span lang="zh-CN">要逐一检查所有候选键。非键字段不能只依赖某个组合候选键中的一部分。</span>

For example, suppose `EntryID` and `(StudentID, CourseID)` are both candidate keys. If `StudentID` alone determines `StudentName`, storing that name here breaks 2NF even when `EntryID` is the primary key.

#### Example

```text
ORDER_ITEM(OrderID, ProductID, ProductName, Quantity)
```

Composite key: `(OrderID, ProductID)`

Problem:

+ `Quantity` depends on both `OrderID` and `ProductID`
+ `ProductName` only depends on `ProductID`

So `ProductName` should be moved to `PRODUCT`.

---

### Third Normal Form: 3NF

#### Rule

> For the single-key examples here, 3NF requires 2NF with no non-key field depending transitively on the key through another non-key field.

<span lang="zh-CN">中文理解</span>：
<span lang="zh-CN">在这里的单一候选键示例中，非键字段不能通过另一个非键字段间接依赖候选键。</span>

#### Example

```text
STUDENT(StudentID, Name, TutorID, TutorName)
```

Problem:

+ `TutorName` depends on `TutorID`
+ `TutorID` is not the primary key of `STUDENT`

Better design:

```text
STUDENT(StudentID, Name, TutorID)
TUTOR(TutorID, TutorName)
```

---

### Normalisation quick exam wording

| Question asks | Best answer structure |
| --- | --- |
| “Give one benefit of normalisation” | reduces redundancy + improves consistency |
| “Why is this table not in 1NF?” | repeating group / non-atomic values |
| “How to remove many-to-many?” | create linking table with foreign keys |
| “Why split table?” | remove partial/transitive dependency |
| “What problem can occur without normalisation?” | update / insert / delete anomaly |

---

## 8.2 Database Management Systems DBMS

### DBMS definition

#### Exam-style answer

> A DBMS is software used to define, create, maintain and control access to a database.

<span lang="zh-CN">中文理解</span>：
DBMS <span lang="zh-CN">就是管理数据库的软件层</span>。<span lang="zh-CN">它不是数据本身</span>，<span lang="zh-CN">而是用来创建表</span>、<span lang="zh-CN">修改数据</span>、<span lang="zh-CN">查询数据</span>、<span lang="zh-CN">控制权限</span>、<span lang="zh-CN">备份数据的软件系统</span>。

---

### DBMS features

Sources: [9618/12 · October/November 2025 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=6); [9618/12 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=4); [9618/11 · May/June 2024 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=7); [9618/13 · May/June 2025 · Q6(d)(i), Q6(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=11).

| Feature | What it does | Exam-style phrasing |
| --- | --- | --- |
| Data dictionary | stores metadata about database structure | stores data about data |
| Data management | maintains data in tables | stores / updates / deletes data |
| Data modelling | helps design database structure | produces E-R model / logical schema |
| Logical schema | model of the database structure and relationships | independent of a particular DBMS / physical implementation |
| Data integrity | keeps data accurate and consistent | validation / referential integrity |
| Data security | protects data from unauthorised access | access rights / passwords / encryption |
| Backup and recovery | makes copies and restores data | recover after data loss |
| Developer interface | builds tables, relationships, forms, menus and reports | tools for creating database applications |
| Query processor | processes SQL queries | interprets / optimises / executes queries |

---

### Data dictionary

Sources: [9618/11 · May/June 2024 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=7); [9618/11 · May/June 2023 · Q2(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=4); [9618/12 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=4); [9618/13 · May/June 2025 · Q6(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=11).

#### Definition

> A data dictionary stores metadata about the database, such as table names, field names, data types, relationships and validation rules.

#### Examples of metadata

+ table names
+ field / attribute names
+ data types
+ field lengths
+ primary keys
+ foreign keys
+ relationships
+ validation rules
+ access rights

#### Common weak answer

> A data dictionary stores data.

Too vague. It stores **data about data**, not normal user records.

---

### Data integrity in DBMS

Sources: [9618/11 · October/November 2025 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=6); [9618/12 · May/June 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=4); [9618/13 · October/November 2024 · Q4(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=5); [9618/11 · May/June 2023 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=4); [9618/11 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=5).

DBMS can improve integrity by:

+ enforcing data types
+ applying validation rules
+ enforcing referential integrity
+ preventing invalid foreign keys
+ using constraints such as `NOT NULL`
+ controlling concurrent updates

#### Exam-style phrasing

> The DBMS can enforce validation rules and referential integrity to ensure data remains accurate, complete and consistent.

---

### Data security in DBMS

Sources: [9618/12 · October/November 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=4); [9618/13 · October/November 2025 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=9); [9618/12 · May/June 2025 · Q5(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=8).

DBMS can improve security by:

+ username and password
+ access rights
+ user groups
+ different permissions for read/write/delete
+ encryption
+ audit logs
+ backup procedures

#### Example answer

> A DBMS can use access rights so that different users can only view or modify the data they are authorised to access.

---

### Developer interface

Sources: [9618/12 · October/November 2025 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=6); [9618/13 · May/June 2025 · Q6(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=11); [9618/12 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=4).

#### Meaning

A developer interface provides tools to create tables and relationships and to design **forms, menus and reports** for a database application.

#### Exam-style wording

> A developer uses the interface to build the database structures and the forms/reports used to enter and display data. The query processor interprets and executes queries.

---

### Query processor

Sources: [9618/12 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=4).

#### Meaning

A query processor deals with SQL queries.

It may:

+ parse the query
+ check syntax
+ optimise the query
+ execute the query
+ return results

#### Exam-style wording

> The query processor interprets and executes SQL queries and may optimise them before execution.

---

## 8.3 DDL and DML

Sources: [9618/13 · October/November 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=8); [9618/13 · October/November 2025 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=9); [9618/13 · May/June 2024 · Q4(b), Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=5); [9618/13 · October/November 2024 · Q4(b), Q4(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=4); [9618/11 · May/June 2025 · Q5(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=9); [9618/11 · October/November 2024 · Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=4); [9618/11 · October/November 2024 · Q2(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=5); [9618/11 · October/November 2025 · Q2(c)(i), Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=5); [9618/11 · May/June 2024 · Q6(c)(i), Q6(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=7).

### DDL vs DML

| Type | Full name | Purpose | Examples |
| --- | --- | --- | --- |
| DDL | Data Definition Language | create / change database structure | `CREATE DATABASE`, `CREATE TABLE`, `ALTER TABLE` |
| DML | Data Manipulation Language | query / insert / update / delete data | `SELECT`, `INSERT`, `UPDATE`, `DELETE` |

#### Exam-style answer

> SQL is the industry-standard language for both DDL and DML in relational databases. DDL defines or modifies structures. DML queries and changes the stored data.

---

### SQL data types

| Data type | Use | Example |
| --- | --- | --- |
| `CHARACTER` | fixed-length text | code with fixed length |
| `VARCHAR(n)` | variable-length text up to n characters | names, emails |
| `BOOLEAN` | true/false value | paid / active |
| `INTEGER` | whole number | quantity |
| `REAL` | decimal number | price |
| `DATE` | date value | start date |
| `TIME` | time value | appointment time |

#### Exam advice

Use sensible types:

| Field | Good type |
| --- | --- |
| ID with letters/numbers | `VARCHAR(n)` or `CHARACTER(n)` |
| price / amount | `REAL` |
| quantity | `INTEGER` |
| paid true/false | `BOOLEAN` |
| date sent / end date | `DATE` |
| contact number | `VARCHAR(n)`, not integer |

Contact numbers should not be `INTEGER` because they may start with `0` and are not used for arithmetic.

---

### SQL DDL: `CREATE TABLE`

#### General structure

```sql
CREATE TABLE TableName (
    Field1 DataType NOT NULL,
    Field2 DataType,
    PRIMARY KEY (Field1)
);
```

#### With foreign key

Every repair belongs to exactly one existing customer. `NOT NULL` requires the identifier, and the foreign key checks that it matches a customer.

```sql
CREATE TABLE REPAIR (
    RepairNumber VARCHAR(6) NOT NULL,
    StartDate DATE,
    EndDate DATE,
    CustomerID VARCHAR(6) NOT NULL,
    Device VARCHAR(30),
    PRIMARY KEY (RepairNumber),
    FOREIGN KEY (CustomerID) REFERENCES CUSTOMER(CustomerID)
);
```

---

### DDL worked example: linking table

Given:

```text
REPAIR_PART(PartID, RepairNumber, Quantity)
```

A good answer:

```sql
CREATE TABLE REPAIR_PART (
    PartID VARCHAR(10) NOT NULL,
    RepairNumber VARCHAR(6) NOT NULL,
    Quantity INTEGER,
    PRIMARY KEY (PartID, RepairNumber),
    FOREIGN KEY (PartID) REFERENCES PART(PartID),
    FOREIGN KEY (RepairNumber) REFERENCES REPAIR(RepairNumber)
);
```

#### Why this is strong

| Part | Why it gets marks |
| --- | --- |
| `CREATE TABLE REPAIR_PART` | correct table creation |
| `PartID VARCHAR(...)` | text ID with letters/numbers |
| `RepairNumber VARCHAR(...)` | leading zero possible, so not integer |
| `Quantity INTEGER` | quantity is whole number |
| `PRIMARY KEY (PartID, RepairNumber)` | composite key for linking table |
| two `FOREIGN KEY` lines | correctly links to parent tables |

---

### SQL DML: `SELECT`

#### Basic structure

```sql
SELECT FieldName
FROM TableName
WHERE condition;
```

#### Example

```sql
SELECT FirstName, LastName
FROM CUSTOMER
WHERE CustomerID = 'C102';
```

---

### `SUM`, `COUNT`, `AVG`

| Function | Purpose | Example use |
| --- | --- | --- |
| `SUM` | total of numeric values | total amount due |
| `COUNT` | number of records | number of customers |
| `AVG` | average of numeric values | average price |

#### Example: total unpaid invoices

```sql
SELECT SUM(AmountDue)
FROM INVOICE
WHERE SupplierID = 'JK675'
AND Paid = FALSE;
```

This is a very common Paper 1 style: **aggregate function + WHERE condition**.

---

### Date conditions

Different SQL systems format dates slightly differently. In Cambridge answers, focus on logic.

Example:

```sql
SELECT SUM(Quantity)
FROM SALE
WHERE CustomerID = '0034E'
AND Date >= '2023-01-01'
AND Date <= '2023-12-31';
```

Another valid style may use:

```sql
AND Date BETWEEN '2023-01-01' AND '2023-12-31'
```

#### Exam warning

If the field is called `Date`, keep it exactly as shown in the question unless the question uses another name such as `DateSent`.

---

### `GROUP BY`

Use `GROUP BY` when the question asks for totals/counts **for each group**.

#### Example

Show number of birds for each size:

```sql
SELECT Size, COUNT(BirdID)
FROM BIRD_TYPE
GROUP BY Size;
```

#### Common mistake

Using `COUNT(Size)` to count every record misses rows where `Size` is null. Use `COUNT(*)` or count a non-null column. Repeated values count once per row unless you specify `DISTINCT`.

---

### `INNER JOIN`

Use `INNER JOIN` when data is needed from two tables.

#### Example

```sql
SELECT CUSTOMER.FirstName, REPAIR.Device
FROM CUSTOMER
INNER JOIN REPAIR
ON CUSTOMER.CustomerID = REPAIR.CustomerID;
```

#### Exam-style wording

You can also see comma-style join:

```sql
SELECT CUSTOMER.FirstName, REPAIR.Device
FROM CUSTOMER, REPAIR
WHERE CUSTOMER.CustomerID = REPAIR.CustomerID;
```

Both express the same basic relationship.

---

### DML maintenance commands

#### `INSERT INTO`

```sql
INSERT INTO CUSTOMER(CustomerID, FirstName, LastName)
VALUES('C105', 'Amy', 'Chen');
```

#### `UPDATE`

```sql
UPDATE INVOICE
SET Paid = TRUE
WHERE InvoiceID = '000002';
```

#### `DELETE FROM`

```sql
DELETE FROM INVOICE
WHERE InvoiceID = '000003';
```

#### Exam warning

Never write:

```sql
DELETE FROM INVOICE;
```

unless you want to delete every row.

---

## Key exam terms

### Database concept keywords

| Concept | Required ideas / marking points |
| --- | --- |
| Primary key | uniquely identifies each record |
| Candidate key | could be used as primary key |
| Foreign key | references primary key in another table |
| Referential integrity | a non-null foreign key must match an existing referenced key |
| Tuple | row / record |
| Attribute | field / column |
| Entity | object about which data is stored |
| Relational database | data stored in linked tables |
| File-based limitation | redundancy / inconsistency / difficult access |
| Normalisation | reduces redundancy / removes anomalies |
| 1NF | no repeating groups / atomic values |
| 2NF | 1NF and no partial dependency of a non-key attribute on any candidate key |
| 3NF | in the single-key examples, 2NF and no transitive dependency through a non-key field |
| DBMS | define / create / maintain / control database |
| Data dictionary | metadata / data about data |
| Query processor | processes / optimises / executes SQL |
| Developer interface | allows developer to write SQL commands |

### SQL keywords

| SQL task | Keywords to include |
| --- | --- |
| Create table | `CREATE TABLE`, field names, data types |
| Primary key | `PRIMARY KEY(field)` |
| Foreign key | `FOREIGN KEY(field) REFERENCES Table(field)` |
| Query table | `SELECT ... FROM ...` |
| Filter rows | `WHERE` |
| Total | `SUM(field)` |
| Count | `COUNT(field)` / `COUNT(*)` |
| Average | `AVG(field)` |
| Sort | `ORDER BY` |
| Group | `GROUP BY` |
| Join tables | `INNER JOIN ... ON ...` |
| Add data | `INSERT INTO ... VALUES` |
| Change data | `UPDATE ... SET ... WHERE` |
| Remove data | `DELETE FROM ... WHERE` |

---

## Topic-Specific Common Confusions

| Mistake | Why it is weak | Correct version |
| --- | --- | --- |
| saying primary key is “important field” | too vague | uniquely identifies each record |
| saying foreign key is “another primary key” | not precise | references primary key in another table |
| using `INTEGER` for IDs like `0022` | leading zero may be lost | use `VARCHAR` / `CHARACTER` |
| forgetting `PRIMARY KEY` in `CREATE TABLE` | loses DDL constraint mark | add `PRIMARY KEY(...)` |
| forgetting foreign key references | table not linked | add `FOREIGN KEY(...) REFERENCES ...` |
| using `SUM(*)` | invalid for total field | use `SUM(AmountDue)` |
| using `COUNT(Price)` for total price | count counts rows, not sum | use `SUM(Price)` |
| missing `WHERE` in update/delete | changes all rows | always include condition |
| confusing tuple and attribute | row vs column confusion | tuple = row, attribute = field |
| saying normalisation “makes database faster” only | weak and not always true | reduces redundancy and anomalies |
| drawing many-to-many directly without linking table | implementation missing | use linking table |
| saying data dictionary stores “words” | wrong context | stores metadata |

---

## Scenario Answer Bank

### Scenario 1: File-based approach limitation

**Question:**
A shop stores repair data using separate files. Give one limitation and explain how a relational database addresses it.

**Answer template:**

> A file-based approach can cause **data redundancy**, because the same customer details may be stored in several files. A relational database can store customer details once in a CUSTOMER table and link the data to repair records using a **foreign key**, reducing duplication and improving consistency.

---

### Scenario 2: Identify foreign keys

**Question:**
Given:

```text
SALE(SaleID, BatchID, CustomerID, Quantity, Date)
BATCH(BatchID, Type, Flavour)
CUSTOMER(CustomerID, CompanyName)
```

**Answer template:**

> `BatchID` in `SALE` is a foreign key referencing `BATCH(BatchID)`.
> `CustomerID` in `SALE` is a foreign key referencing `CUSTOMER(CustomerID)`.

---

### Scenario 3: Many-to-many relationship

**Question:**
A repair can use many parts. A part can be used in many repairs. Explain how this relationship is implemented.

**Answer template:**

> This is a many-to-many relationship. It can be implemented using a linking table, such as `REPAIR_PART`, which stores `RepairNumber` and `PartID` as foreign keys. These two fields can also form a composite primary key.

---

### Scenario 4: Normalisation benefit

**Question:**
Explain one benefit of normalisation.

**Answer template:**

> Normalisation reduces data redundancy because repeated data is moved into separate linked tables. This also improves data consistency because a value only needs to be updated in one place.

---

### Scenario 5: Write total SQL query

**Question:**
Return the total amount due for supplier `JK675` for unpaid invoices.

**Answer template:**

```sql
SELECT SUM(AmountDue)
FROM INVOICE
WHERE SupplierID = 'JK675'
AND Paid = FALSE;
```

---

### Scenario 6: Create linking table SQL

**Question:**
Write SQL to create `REPAIR_PART(PartID, RepairNumber, Quantity)`.

**Answer template:**

```sql
CREATE TABLE REPAIR_PART (
    PartID VARCHAR(10) NOT NULL,
    RepairNumber VARCHAR(6) NOT NULL,
    Quantity INTEGER,
    PRIMARY KEY (PartID, RepairNumber),
    FOREIGN KEY (PartID) REFERENCES PART(PartID),
    FOREIGN KEY (RepairNumber) REFERENCES REPAIR(RepairNumber)
);
```

---

### Scenario 7: DBMS security

**Question:**
Explain how a DBMS can protect data.

**Answer template:**

> A DBMS can use usernames and passwords to authenticate users. It can also use access rights so that each user can only read or modify the data they are authorised to access.

---

### Scenario 8: Data dictionary

**Question:**
Describe the purpose of a data dictionary.

**Answer template:**

> A data dictionary stores metadata about the database, such as table names, field names, data types, primary keys, foreign keys, relationships and validation rules.

---

## Mermaid Process Diagram: From Scenario to SQL

```mermaid
flowchart TD
A[Read scenario] --> B[Identify entities]
B --> C[Convert entities to tables]
C --> D[Choose primary key for each table]
D --> E[Identify relationships]
E --> F{How many on each side?}
F -- Many-to-many --> G[Linking table with<br/>two foreign keys]
F -- One-to-many --> H[Foreign key on<br/>the many side]
F -- One-to-one --> L[Shared primary key<br/>or unique foreign key]
G --> I[Check references and<br/>mandatory participation]
H --> I
L --> I
I --> J[Write SQL DDL or DML]
J --> K[Check field names, types, conditions]
```

---

---

## Targeted Syllabus Drill

1. Define entity, table, record/tuple, field/attribute, primary key, candidate key, secondary key and foreign key. Distinguish one-to-one, one-to-many and many-to-many relationships, then explain referential integrity and indexing. **[14]**
2. Explain how these DBMS features address file-based problems: data management/data dictionary, data modelling, logical schema, data integrity, data security, backup, individual/group access rights, developer interface and query processor. **[10]**
3. (a) Read this DDL for an empty table. Explain what the second statement changes. The rows `(2, 4, TRUE)`, `(2, 5, FALSE)` and `(2, 4, FALSE)` are then inserted in order, with values for `RoomNo`, `SlotNo` and `Booked` respectively. Identify the rejected row and explain why the other two are allowed. **[3]**

   ```sql
   CREATE TABLE SLOT (
       RoomNo INTEGER,
       SlotNo INTEGER,
       PRIMARY KEY (RoomNo, SlotNo)
   );
   ALTER TABLE SLOT ADD Booked BOOLEAN;
   ```

   (b) Write SQL DDL to create database `FITNESS`, create a `SESSION` table that demonstrates `CHARACTER`, `VARCHAR(n)`, `BOOLEAN`, `INTEGER`, `REAL`, `DATE` and `TIME`, declare a primary key and a foreign key to `COACH(CoachID)`, and alter the table to add `RoomName`. Assume that after database creation you connect to it and an administrator creates `COACH` with primary key `CoachID CHARACTER(5)` before you create `SESSION`. **[12]**
4. Given `MEMBER(MemberID, Region)` and `BOOKING(BookingID, MemberID, Fee, Paid)`, write a two-table query showing region, count and mean fee for paid bookings only, grouped and ordered by region. Use `INNER JOIN`. Member `M104` exists and booking `B301` does not. Insert that booking for this member with fee 18.50 and unpaid status, update only that booking to paid, then delete only that booking. **[12]**
5. Identify the industry-standard language for relational DDL and DML. Explain how each part is used, giving an example of each. **[3]**
6. Using just the `BOOKING` table from question 4, write a query to total the unpaid fees. Predict the result for the following four `(Fee, Paid)` pairs and show your calculation. **[3]**

   `(12.50, FALSE)`, `(24.00, TRUE)`, `(12.50, FALSE)`, `(8.00, FALSE)`

### Targeted Syllabus Drill Answers

1. Entity: distinguishable thing represented **[1]**; table: rows and columns for one entity type/relationship **[1]**; record/tuple: one row **[1]**; field/attribute: one named property/column **[1]**; primary key: selected unique, non-null row identifier **[1]**; candidate key: any minimal field/set able to identify a row uniquely **[1]**; secondary key: non-primary field used to search/order records and not necessarily unique **[1]**; foreign key: field(s) referencing a key in another/related table **[1]**. One-to-one pairs each row with at most one row; one-to-many allows one parent to relate to several child rows; many-to-many allows several on both sides and is resolved with a linking table **[3]**. Referential integrity prevents an unmatched foreign-key value **[1]**. An index stores search keys/pointers to speed retrieval, at the cost of storage and update work **[2]**. **[14]**
2. Data management/data dictionary centrally maintains data and metadata **[1]**; data modelling documents entities/relationships **[1]**; the logical schema defines the organised logical structure independently of user programs **[1]**; constraints/validation support data integrity **[1]**; authentication/authorisation support security **[1]**; backups support recovery **[1]**; individual/group access rights restrict operations by role **[1]**; the developer interface provides tools/API/SQL entry for creating and maintaining applications/database objects **[1]**; the query processor parses, checks, optimises and executes queries **[1]**. One linked comparison with duplicated/inconsistent/insecure file storage earns **[1]**. **[10]**
3. (a) The `ALTER TABLE` statement adds a Boolean column named `Booked` to `SLOT` **[1]**. The third row repeats the first row’s key `(2, 4)`, even though `Booked` differs **[1]**. The first two rows can share `RoomNo = 2` because their slot numbers differ, making each key pair unique **[1]**. **[3]**

   (b) Create the database and table **[2]**. Use the seven requested types appropriately, one mark per distinct type **[7]**. Declare the primary and foreign keys **[2]**. Add the new column **[1]**. **[12]**

   ```sql
   CREATE DATABASE FITNESS;

   CREATE TABLE SESSION (
       SessionID CHARACTER(6),
       CoachID CHARACTER(5),
       SessionName VARCHAR(40),
       Online BOOLEAN,
       Capacity INTEGER,
       Fee REAL,
       SessionDate DATE,
       StartTime TIME,
       PRIMARY KEY (SessionID),
       FOREIGN KEY (CoachID) REFERENCES COACH(CoachID)
   );

   ALTER TABLE SESSION
   ADD RoomName VARCHAR(20);
   ```

4. Count one mark each for an `INNER JOIN` on the member ID, filtering paid rows, **displaying and grouping by region**, counting bookings, averaging fees and ordering by region **[6]**. Grouping without showing the region loses the third mark. Insert into the correct fields with the specified values **[2]**. Set the payment flag and restrict the change to B301 **[2]**. Delete from the booking table with the same restriction **[2]**. **[12]**

   ```sql
   SELECT MEMBER.Region,
          COUNT(BOOKING.BookingID),
          AVG(BOOKING.Fee)
   FROM MEMBER
   INNER JOIN BOOKING
       ON MEMBER.MemberID = BOOKING.MemberID
   WHERE BOOKING.Paid = TRUE
   GROUP BY MEMBER.Region
   ORDER BY MEMBER.Region;

   INSERT INTO BOOKING (BookingID, MemberID, Fee, Paid)
   VALUES ('B301', 'M104', 18.50, FALSE);

   UPDATE BOOKING
   SET Paid = TRUE
   WHERE BookingID = 'B301';

   DELETE FROM BOOKING
   WHERE BookingID = 'B301';
   ```

5. SQL is the industry standard for both **[1]**. DDL defines structure, for example `CREATE TABLE` **[1]**. DML retrieves or changes stored rows, for example `UPDATE` **[1]**. **[3]**
6. Total all qualifying fees with `SUM(Fee)` from `BOOKING` **[1]** and restrict the rows to unpaid bookings **[1]**. Both 12.50 fees count, so `12.50 + 12.50 + 8.00 = 33.00` **[1]**. **[3]**

   ```sql
   SELECT SUM(Fee)
   FROM BOOKING
   WHERE Paid = FALSE;
   ```

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- Do not substitute a related term for the process named in the question.
- Do not list advantages or definitions without linking them to the stated context.

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

**Total: 10 marks**

### Questions

1. Define **primary key**. `[1]`
2. Define **foreign key**. `[1]`
3. State what is meant by **referential integrity**. `[1]`
4. Give one limitation of a file-based approach. `[1]`
5. Give one benefit of normalisation. `[1]`
6. State the purpose of a data dictionary. `[1]`
7. Define **secondary key**. `[1]`
8. State one benefit of **indexing** a frequently searched field. `[1]`
9. Write the SQL aggregate function used to total values. `[1]`
10. State what `DML` is used for. `[1]`

## Quick Check Answers

1. An attribute / set of attributes that uniquely identifies each record.
2. An attribute in one table that references the primary key in another table.
3. A non-null foreign key must match an existing referenced key.
4. Data redundancy / inconsistency / difficult access / poor security.
5. Reduces redundancy / improves consistency / avoids anomalies.
6. Stores metadata / data about data.
7. A field used to retrieve a group of records; its values do not have to be unique.
8. It can locate matching records without scanning the entire table / makes suitable searches faster.
9. `SUM`.
10. Querying and maintaining data stored in a database.

---

## 20-Mark Exam Practice

**Total: 20 marks**

### Question

A sports centre uses a relational database to store data about members, classes and class bookings. Each member can book a particular class at most once per date. A member booking the same class on different dates creates separate bookings. Every booking has a date and a known paid or unpaid status.

The database has the following tables:

```text
MEMBER(MemberID, FirstName, LastName, ContactNumber)

CLASS(ClassID, ClassName, Instructor, Fee)

BOOKING(MemberID, ClassID, BookingDate, Paid)
```

#### (a) Define the term **primary key**. `[1]`

#### (b) Identify the foreign keys in `BOOKING` and state which table each one references. `[2]`

#### (c) Draw an entity-relationship diagram for `MEMBER`, `CLASS` and `BOOKING`, showing the two one-to-many relationships, and explain why the linking entity is needed. `[3]`

#### (d) Write an SQL script to create the table `BOOKING`. Include suitable data types and constraints. `[5]`

#### (e) Write an SQL script to return the number of unpaid bookings for the class with `ClassID = 'YOGA01'`. `[3]`

#### (f) Explain two benefits of using a relational database instead of a file-based approach. `[4]`

#### (g) State the purpose of a data dictionary and explain how a developer interface or query processor is used in practice. `[2]`

---

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### Indicative Marking Points

#### Answer (a) `[1]` :id=a-1

One mark:

> A primary key uniquely identifies each record in a table.

---

#### Answer (b) `[2]` :id=b-2

| Foreign key | References |
| --- | --- |
| `MemberID` | `MEMBER(MemberID)` |
| `ClassID` | `CLASS(ClassID)` |

One mark for each correct foreign key + referenced table.

---

#### Answer (c) `[3]` :id=c-3

    MEMBER  1 ──────< many  BOOKING  many >────── 1  CLASS

Suggested allocation: one mark for each:

+ `MEMBER` shown in a one-to-many relationship with `BOOKING`
+ `CLASS` shown in a one-to-many relationship with `BOOKING`
+ explanation that `BOOKING` resolves the original many-to-many relationship and can store relationship data such as `BookingDate` and `Paid`

---

#### Answer (d) `[5]` :id=d-5

Example answer:

```sql
CREATE TABLE BOOKING (
    MemberID VARCHAR(6) NOT NULL,
    ClassID VARCHAR(10) NOT NULL,
    BookingDate DATE NOT NULL,
    Paid BOOLEAN NOT NULL,
    PRIMARY KEY (MemberID, ClassID, BookingDate),
    FOREIGN KEY (MemberID) REFERENCES MEMBER(MemberID),
    FOREIGN KEY (ClassID) REFERENCES CLASS(ClassID)
);
```

Suggested allocation:

| Mark | Requirement |
| --- | --- |
| 1 | `CREATE TABLE BOOKING` with brackets |
| 1 | suitable types for all four fields with required date and payment status |
| 1 | suitable primary key |
| 1 | foreign key for `MemberID` |
| 1 | foreign key for `ClassID` |

---

#### Answer (e) `[3]` :id=e-3

Example answer:

```sql
SELECT COUNT(*)
FROM BOOKING
WHERE ClassID = 'YOGA01'
AND Paid = FALSE;
```

Suggested allocation:

| Mark | Requirement |
| --- | --- |
| 1 | Count every matching booking row in one overall total, returning a single row with 0 if none match. Use `COUNT(*)` or an equivalent such as counting a non-null column without removing repeated values. |
| 1 | condition for `ClassID = 'YOGA01'` |
| 1 | filter for unpaid bookings, combining both conditions with `AND` or equivalent logic |

If a member owes fees for this class on two dates, count both bookings. `COUNT(DISTINCT MemberID)` counts only one and loses the first mark. Returning separate counts with `GROUP BY MemberID` also loses that mark. Using `OR` admits paid bookings for this class and unpaid bookings for other classes. It loses the final mark.

---

#### Answer (f) `[4]` :id=f-4

Each of two distinct benefits earns one mark, with one further mark per benefit for explaining how it arises. Two names alone score at most 2/4.

+ Reduced redundancy `[1]`. Instead of copying contact numbers into several booking files, store each once in `MEMBER` and link bookings by `MemberID` `[1]`.
+ Better integrity `[1]`. Enforce a foreign key so a booking cannot refer to a missing class `[1]`.

Accept other justified benefits, such as better consistency because a single update avoids conflicting copies, or access control through database permissions.

---

#### Answer (g) `[2]` :id=g-2

+ A data dictionary stores metadata such as table/field names, data types, keys, relationships and validation rules. `[1]`
+ A developer interface lets a developer enter SQL to define, query or maintain the database, or a query processor parses, checks, optimises and executes an SQL statement. `[1]`

---

## Final Revision Checklist

- [ ] I can model entities, keys, relationships and referential integrity.
- [ ] I can normalise data to 3NF using dependencies.
- [ ] I can explain secondary keys, indexing and DBMS functions.
- [ ] I can write the required SQL DDL and DML accurately.
- [ ] I can complete and self-mark both chapter practices.
