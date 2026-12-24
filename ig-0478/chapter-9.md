# IGCSE 0478 Chapter 9: Databases

<div class="chapter-meta"><strong>IGCSE 0478 · Paper 2</strong><span>0478 · 2026–2028 · Version 6</span></div>

## Official Syllabus Checklist

Revise: single-table database design; primary keys; data types; SELECT, WHERE, ORDER BY, SUM and COUNT.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

> **Paper 2 focus:** design a suitable single-table database, choose fields and data types, select a primary key, and read or complete SQL queries.

---

## Syllabus Map

| Objective | Where it is covered |
|---|---|
| Define a single-table database from storage requirements | Database Structure; From Requirements to a Table Design |
| Choose suitable field names and data types | From Requirements to a Table Design |
| Select and explain a primary key | Primary Keys |
| Read and complete single-table SQL | SQL Building Blocks; Constructing a Query |
| Use `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `SUM`, `COUNT`, `AND` and `OR` | SQL Building Blocks; Constructing a Query |
| Identify the output of a query | Predicting Query Output and Worked Example 2 |

---

## Database Structure

Sources: [0478/23 · October/November 2024 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=5); [0478/22 · February/March 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=13); [0478/23 · May/June 2023 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=12); [0478/23 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=11); [0478/23 · October/November 2023 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=11).


A **database** is an organised collection of data. In Topic 9, questions use a **single table**.

| Term | Meaning |
|---|---|
| Table | The complete set of related records |
| Record | All stored fields about one item or entity |
| Field | One category of data within every record |
| Field name | The identifier used for a field |
| Data type | The kind of value a field may store |
| Primary key | A field that uniquely identifies each record |

Example table: `Equipment`

| EquipmentID | ItemName | Category | PurchaseDate | Cost | Available |
|---|---|---|---|---:|---|
| EQ101 | Tripod | Camera | 03/09/2025 | 45.50 | TRUE |
| EQ102 | Microphone | Audio | 18/10/2025 | 29.99 | FALSE |
| EQ103 | Light panel | Camera | 07/01/2026 | 61.00 | TRUE |

Each row is one record. `Cost` is one field. `EquipmentID` is a suitable primary key.

---

## From Requirements to a Table Design

Sources: [0478/23 · May/June 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=12); [0478/21 · October/November 2023 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=9).


Use this method:

1. identify the entity represented by one record
2. list each item of data that must be stored
3. give every field a concise, meaningful name
4. choose the narrowest suitable data type
5. select a field that is unique and always present as the primary key

### Data types

Sources: [0478/23 · May/June 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=12); [0478/22 · February/March 2023 · Q9(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=10); [0478/22 · May/June 2025 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=12); [0478/22 · October/November 2024 · Q11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=10); [0478/21 · October/November 2025 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=16).


| Data type | Suitable example | Important distinction |
|---|---|---|
| Text / alphanumeric | `"AB107"` | letters, digits or mixed text |
| Character | `'Y'` | exactly one character |
| Boolean | `TRUE` | two logical states |
| Integer | `27` | whole-number quantity |
| Real | `19.95` | value with a fractional part |
| Date/time | `22/07/2026` | date or time value that may be sorted/compared chronologically |

Choose the type according to use:

- a code containing letters or significant leading zeroes needs text; some questions accept either text or integer for a numeric ID
- use integer for a whole-number quantity, real when fractional values are required
- a price given to two decimal places needs real; a whole-number rate may use integer
- a true/false availability state suits Boolean
- date/time is appropriate for dates; use the representation specified in the question, since some mark schemes also accept text

### Example design

A sports centre stores each court's code, sport, hourly charge, indoor status and number of bookings this month.

| Field name | Data type | Reason |
|---|---|---|
| CourtCode | Text | may contain letters and digits |
| Sport | Text | stores a word or phrase |
| HourlyCharge | Real | may contain decimal places |
| IsIndoor | Boolean | only true or false |
| MonthlyBookings | Integer | a whole-number count |

`CourtCode` can be the primary key if every court has a code and no two courts share one.

---

## Primary Keys

Sources: [0478/23 · October/November 2023 · Q9(b)(i), Q9(b)(ii), Q9(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=11); [0478/21 · May/June 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=14); [0478/22 · February/March 2025 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=13); [0478/21 · May/June 2023 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=12); [0478/22 · October/November 2023 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=9).


A primary key **uniquely identifies each record**. Its value must be present (non-null) in every record and must never be shared by two records.

Prefer a value that is unlikely to change. Stability makes references easier to maintain, but the two required properties are uniqueness and a non-null value.

Good primary keys:

- `StudentID`
- `BookCode`
- `VehicleRegistration`

Weak choices:

- name, because two people or products may share it
- price, because many records may have the same price
- availability, because it has only two possible values

If no natural field is reliably unique, create an ID field.

---

## SQL Building Blocks

SQL queries retrieve or calculate information from a table.

### SELECT and FROM

Sources: [0478/22 · February/March 2023 · Q9(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=10); [0478/23 · May/June 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=12); [0478/22 · February/March 2025 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=14); [0478/23 · May/June 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=13); [0478/22 · May/June 2025 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=12).


```sql
SELECT ItemName, Cost
FROM Equipment;
```

This returns the `ItemName` and `Cost` fields from every record.

Use `*` when all fields are required:

```sql
SELECT *
FROM Equipment;
```

### WHERE

Sources: [0478/23 · October/November 2024 · Q11(b)(i), Q11(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=10); [0478/21 · October/November 2024 · Q10(d)(i), Q10(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=11); [0478/22 · February/March 2023 · Q9(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=10); [0478/23 · May/June 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=12); [0478/22 · May/June 2025 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=12).


```sql
SELECT ItemName
FROM Equipment
WHERE Available = TRUE;
```

`WHERE` filters records before the selected fields are displayed.

### AND and OR

Sources: [0478/22 · May/June 2024 · Q10(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=11); [0478/23 · October/November 2023 · Q9(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=11).

OR example: [0478 syllabus §9.4](https://www.cambridgeinternational.org/Images/697167-2026-2028-syllabus.pdf#page=30).


```sql
SELECT ItemName, Cost
FROM Equipment
WHERE Category = 'Camera' AND Cost < 60;
```

Both conditions must be true.

```sql
SELECT ItemName
FROM Equipment
WHERE Category = 'Camera' OR Category = 'Audio';
```

At least one condition must be true.

Text values use quotation marks. Numeric and Boolean values normally do not.

### ORDER BY

Sources: [0478/23 · May/June 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=12); [0478/22 · October/November 2025 · Q7(c), Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=16); [0478/22 · February/March 2025 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=14); [0478/23 · October/November 2024 · Q11(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=9); [0478/21 · October/November 2025 · Q1](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=7).


```sql
SELECT ItemName, Cost
FROM Equipment
ORDER BY Cost ASCENDING;
```

`ASCENDING` means ascending and `DESCENDING` means descending. Ascending is normally the default, but writing the required direction makes the intention clear.

This chapter follows the SQL notation printed in the active 0478 syllabus. Some database products use the shorter keywords `ASC` and `DESC`; use the syllabus form in IGCSE answers.

```sql
SELECT ItemName, Cost
FROM Equipment
ORDER BY Cost DESCENDING;
```

### SUM and COUNT

Sources: [0478/22 · May/June 2023 · Q10(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=10); [0478/22 · May/June 2024 · Q10(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=11); [0478/21 · October/November 2025 · Q1](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=7); [0478/21 · May/June 2024 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=14).


```sql
SELECT SUM(Cost)
FROM Equipment;
```

This produces the total of all values in `Cost`.

```sql
SELECT COUNT(EquipmentID)
FROM Equipment
WHERE Available = TRUE;
```

This produces the number of available equipment records. `COUNT(field)` skips null values, so count the primary key when every matching record must contribute.

---

## Constructing a Query

Sources: [0478/23 · May/June 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=12); [0478/23 · May/June 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=13); [0478/22 · May/June 2025 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=12); [0478/22 · February/March 2025 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=14); [0478/23 · October/November 2024 · Q11(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=10).


Translate the request in a fixed order.

> Show the item names and costs of available camera equipment, ordered from highest to lowest cost.

1. output fields: `ItemName, Cost`
2. table: `Equipment`
3. conditions: category is Camera **and** available is true
4. order: cost descending

```sql
SELECT ItemName, Cost
FROM Equipment
WHERE Category = 'Camera' AND Available = TRUE
ORDER BY Cost DESCENDING;
```

Check that:

- every selected field exists
- the table name is correct
- string values are quoted
- the logical connector matches the wording
- sorting uses the requested field and direction

---

## Predicting Query Output

Sources: [0478/22 · October/November 2024 · Q11(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=10); [0478/23 · May/June 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=12); [0478/22 · February/March 2025 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=14); [0478/22 · October/November 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=16); [0478/23 · May/June 2023 · Q10(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=13).


Use this sequence:

1. apply the `WHERE` condition to remove records
2. calculate `SUM` or `COUNT` if present
3. apply `ORDER BY` to the remaining records
4. display only the fields named after `SELECT`

For the sample `Equipment` table:

```sql
SELECT ItemName, Cost
FROM Equipment
WHERE Available = TRUE
ORDER BY Cost DESCENDING;
```

Output:

| ItemName | Cost |
|---|---:|
| Light panel | 61.00 |
| Tripod | 45.50 |

`Microphone` is excluded before sorting because its `Available` value is false.

For:

```sql
SELECT COUNT(EquipmentID)
FROM Equipment
WHERE Category = 'Camera' OR Cost < 30;
```

all three records satisfy at least one condition, so the output is `3`.

---

## Worked Example 1 — Design a Single Table

A community garden needs to store:

- a unique plot code such as `P-104`
- the gardener's name
- plot area in square metres
- whether a water connection is installed
- the date the plot was allocated

A suitable design is:

| Field name | Data type | Key? | Reason |
|---|---|---|---|
| PlotCode | Text | Primary key | mixed characters and unique |
| GardenerName | Text | No | names are not guaranteed to be unique |
| Area | Real | No | may include a fractional value |
| HasWater | Boolean | No | two logical states |
| AllocationDate | Date/time | No | supports chronological comparison |

Why `GardenerName` is not the key: two gardeners may share a name, and one person's displayed name may change. The allocated plot code is unique for the record.

### Validation in a database design

Validation rules prevent unacceptable values from being stored. They do not prove that an accepted value is factually correct.

| Field | Suitable validation | Reason |
|---|---|---|
| PlotCode | presence check and format check such as `P-` followed by three digits | every record needs a code in the stated format |
| Area | type check and range check, for example `1.0` to `500.0` | rejects text, zero and unrealistic areas |
| HasWater | Boolean/type check | only the two defined logical values are accepted |
| AllocationDate | type check | ensures a valid date value is stored |

For example, `Area = 24.5` passes the range rule but could still be a mistaken measurement. That is why validation and verification must not be confused.

---

## Worked Example 2 — Query and Output

Use the table `Courses`.

| CourseCode | CourseName | Places | Fee | Online |
|---|---|---:|---:|---|
| C10 | Web Basics | 20 | 35.00 | TRUE |
| C11 | Robotics | 12 | 55.00 | FALSE |
| C12 | Digital Art | 18 | 40.00 | TRUE |
| C13 | Databases | 15 | 30.00 | FALSE |

Query:

```sql
SELECT CourseName, Fee
FROM Courses
WHERE Online = TRUE OR Fee < 35
ORDER BY Fee DESCENDING;
```

Filtering:

- Web Basics: included because `Online = TRUE`
- Robotics: excluded
- Digital Art: included because `Online = TRUE`
- Databases: included because `Fee < 35`

After descending sort and projection:

| CourseName | Fee |
|---|---:|
| Digital Art | 40.00 |
| Web Basics | 35.00 |
| Databases | 30.00 |

The value `35.00` does not satisfy `Fee < 35`, but Web Basics is still included because the two conditions use `OR`.

---

## Targeted Syllabus Drill

Use the table `Items`. Each `Zone` is a single letter.

| ItemCode | Category | Zone | Stock | Price | Active | AddedAt |
|---|---|---|---:|---:|---|---|
| A01 | Cable | A | 8 | 6.50 | TRUE | 09:00 |
| B02 | Adapter | B | 0 | 12.00 | FALSE | 10:15 |
| C03 | Cable | A | 3 | 9.00 | TRUE | 11:30 |
| D04 | Cable | C | 2 | 5.00 | FALSE | 11:40 |
| E05 | Adapter | B | 8 | 3.00 | TRUE | 11:50 |

1. Choose six of the seven fields in `Items`. Give each field name and its data type. Use each type exactly once – text/alphanumeric, character, Boolean, integer, real and date/time. **[6]**
2. Complete the missing clauses so the query displays active cables from highest to lowest price, then state its output rows.

   ```sql
   SELECT ItemCode, Price
   ____ Items
   WHERE Category = "Cable" ____ Active = TRUE
   ORDER BY Price ____;
   ```

   **[6]**
3. State the results of `COUNT(ItemCode)` for inactive items and `SUM(Stock)` for active items. **[2]**

### Targeted Syllabus Drill Answers

1. `ItemCode` or `Category` – text/alphanumeric, `Zone` – character, `Active` – Boolean, `Stock` – integer, `Price` – real, `AddedAt` – date/time. Give one mark per correct pair. Count each field and each type only once. **[6]**
2. `FROM` **[1]**. `AND` **[1]**. `DESCENDING` **[1]**. Output `C03, 9.00` followed by `A01, 6.50` **[2]**, with only those projected fields **[1]**. **[6]**
3. Inactive count = `2` for B02 and D04 **[1]**. Active stock sum = `8 + 3 + 8 = 19` for A01, C03 and E05 **[1]**. **[2]**

---

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- [ ] I design one record around one clearly identified entity.
- [ ] I do not use a non-unique name as a primary key.
- [ ] I store codes as text when leading zeros or letters matter.
- [ ] I use a real type for values that may contain a fractional part.
- [ ] I quote text conditions but not numeric values.
- [ ] I do not confuse `AND` with `OR`.
- [ ] I filter records before predicting the displayed fields.
- [ ] I sort using the requested field and direction.
- [ ] I distinguish `SUM` from `COUNT`.
- [ ] I use only fields that actually exist in the table.

---

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

1. Define a record and a field. **[2]**
2. Each book has a different accession number, but its title may change. Explain one benefit of using the accession number as a key and one reason to reject the title even if titles are currently unique. **[2]**
3. Give suitable data types for a product code `"007A"`, a quantity and an in-stock flag. **[3]**
4. State one suitable validation rule for a quantity and the purpose of `WHERE`. **[2]**
5. State the purpose of `ORDER BY`. **[1]**

**Total: 10 marks**

## Quick Check Answers

1. A record is all stored fields about one entity; a field is one category/item of data in each record. **[2]**
2. The accession number identifies one particular book **[1]**. A change of title would require changing a title-based key and any references to it **[1]**. Also accept that a later book may have the same title. **[2]**
3. Text/alphanumeric; integer; Boolean. **[3]**
4. For example, a type check for integer or a range check such as `Quantity >= 0` **[1]**; `WHERE` filters records using a condition **[1]**. **[2]**
5. `ORDER BY` sorts the result using a field and direction. **[1]**

---

## 20-Mark Exam Practice

A bicycle-hire company needs one table named `Bicycles`. For every bicycle it stores a unique code such as `"BK042"`, model name, hourly rate, number of hires and whether it is currently available. The model name may be null if unknown. All other fields are required.

1. Give a suitable field name and data type for each of the five values. **[5]**
2. Identify the primary key and justify your answer. **[2]**
3. State one suitable validation rule for `HourlyRate` and explain what it prevents. **[2]**
4. Write a query to display the code, model and hourly rate of available bicycles costing less than 12.50 per hour, ordered from lowest to highest rate. **[5]**
5. Use `COUNT` with a field name to write a query that outputs the number of unavailable bicycles. **[2]**
6. Write a query to output the total number of hires for bicycles whose hourly rate is greater than 15.00 or whose hire count is greater than 100. **[4]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

Use your own field names consistently in all three queries. The examples use `BikeCode`, `ModelName`, `HourlyRate`, `HireCount` and `Available`.

1. `BikeCode`: text; `ModelName`: text; `HourlyRate`: real; `HireCount`: integer; `Available`: Boolean. Suggested allocation: one mark for each suitable field/type pair. **[5]**
2. `BikeCode` **[1]** because it is stated to be unique for every bicycle **[1]**. **[2]**
3. A type check requiring a real/numeric value or a range check such as `HourlyRate >= 0` **[1]**; it rejects non-numeric or negative rates before storage **[1]**. **[2]**

4.

   ```sql
   SELECT BikeCode, ModelName, HourlyRate
   FROM Bicycles
   WHERE Available = TRUE AND HourlyRate < 12.50
   ORDER BY HourlyRate ASCENDING;
   ```

   Correct selected fields **[1]**; table **[1]**; availability condition **[1]**; rate condition joined with `AND` **[1]**; ascending rate order **[1]**. **[5]**

5.

   ```sql
   SELECT COUNT(BikeCode)
   FROM Bicycles
   WHERE Available = FALSE;
   ```

   Count a field guaranteed to be non-null, such as the primary key, from `Bicycles` **[1]**. Select exactly the unavailable bicycles **[1]**. **[2]** A nullable field could leave out a matching bicycle because `COUNT(field)` skips nulls.

6.

   ```sql
   SELECT SUM(HireCount)
   FROM Bicycles
   WHERE HourlyRate > 15.00 OR HireCount > 100;
   ```

   `SUM(HireCount)` **[1]**; correct table **[1]**; both conditions **[1]**; correct `OR` connector **[1]**. **[4]**

---

## Final Revision Checklist

- [ ] I can convert storage requirements into a single-table design.
- [ ] I can justify every field's data type.
- [ ] I can choose and explain a primary key.
- [ ] I can construct queries using the complete required keyword set.
- [ ] I can distinguish `AND` from `OR` in a scenario.
- [ ] I can use `SUM` and `COUNT` correctly.
- [ ] I can predict filtered, sorted and projected query output.
- [ ] I completed both practice sets without looking at the answers first.
