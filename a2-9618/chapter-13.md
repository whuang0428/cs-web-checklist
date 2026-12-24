# A2 9618 Chapter 13: Data Representation

<div class="chapter-meta"><strong>A2 9618 · Paper 3</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: user-defined types; file organisation and access; floating-point representation and normalisation.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


<span id="_3-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to define data types, choose file access, calculate floating point and control errors.

### Define data types

<span lang="zh-CN">先判断类型是否由其他类型组合，再写出准确声明。</span>

- Enumerated and pointer types are user-defined non-composite types.
- Records, sets and class objects combine or refer to other data types.
- A clear declaration gives the type name, allowed values or component fields.

**Exam cue:** Use syllabus pseudocode and explain why the type suits the data.

### Choose file access

<span lang="zh-CN">文件组织方式决定记录顺序和查找方法。</span>

- Serial files store records in arrival order and are normally searched sequentially.
- Sequential files store records in key order and support ordered processing.
- Random files use a record key and hashing to support direct access.

**Exam cue:** Justify the organisation using update frequency, access pattern and search speed.

### Calculate floating point

<span lang="zh-CN">分别处理尾数和指数，并始终保留给定的位数。</span>

- Interpret the mantissa and exponent as two's-complement binary values.
- Shift the binary point according to the exponent to recover the represented number.
- Normalise positive mantissas to begin `01` and negative mantissas to begin `10`.

**Exam cue:** Show sign handling, binary-point movement and the final value.

### Control range and error

<span lang="zh-CN">增加尾数位改善精度，增加指数位扩大范围。</span>

- Mantissa length controls precision, while exponent length controls range.
- Rounding can introduce a representation error when bits are discarded.
- Overflow and underflow occur when a magnitude cannot be represented in the available format.

**Exam cue:** Name the error and link it to the field that is too short.

---

## 13.1 User-Defined Data Types

### Why user-defined data types are necessary

Sources: [9618/31 · May/June 2021 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s21_ms_31.pdf#page=4). The older question directly assesses why a programmer defines a new type.

#### Exam-style answer
> A programmer defines a new type when the language does not provide the required type. Existing types can be combined or used to construct the new type, extending the language to represent the problem data.

#### Required ideas / marking points
+ **user-defined**
+ **new type not provided by the language**
+ **constructed by the programmer**
+ **existing types where appropriate**
+ **extends the language’s flexibility**

#### Common weak answer
> They are used because the programmer wants a new type.

Too vague. You need to explain **why** a built-in type is not enough.

---

### Composite vs non-composite data types

Sources: [9618/31 · May/June 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=6); [9618/32 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=5); [9618/32 · October/November 2023 · Q2](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=3); [9618/32 · May/June 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=5).

| Type | Meaning | Examples |
| --- | --- | --- |
| Non-composite data type | Holds one value, such as one address or one enumerated option | enumerated, pointer |
| Composite data type | Groups component values under one identifier | record, set, class/object |

#### Exam-style wording
> A non-composite value is a single item. A pointer stores one address even though its declaration names the type it points to. A composite data type is a collection of data that may contain multiple elements of the same or different data types, grouped under one identifier.

#### Common mistake
| Mistake | Correction |
| --- | --- |
| saying composite means “harder data type” | a composite type groups components, which may all have the same type |
| saying non-composite cannot be user-defined | enumerated and pointer can be user-defined non-composite types |
| saying a record is non-composite | record is composite because it contains fields |

---

### Enumerated type

Sources: [9618/33 · October/November 2025 · Q1(a)(i), 1(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=6); [9618/32 · May/June 2025 · Q1(b)(i), 1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=4); [9618/31 · May/June 2023 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=4); [9618/31 · October/November 2025 · Q1(b)(i), 1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=6); [9618/31 · May/June 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=6). The ordered list and absence of duplicate values are distinct features.

#### Definition
> An enumerated data type is a user-defined non-composite type whose definition lists all permitted values in order. The list has no duplicates; a variable of the type takes one value from that list.

#### Important exam points
+ Values are chosen from a **fixed, ordered list** with no duplicates.
+ It is useful when a field has a **limited range of possible values**.
+ The values should usually be written as identifiers, not strings.

#### Pseudocode pattern
```text
TYPE <TypeName> = (<Value1>, <Value2>, <Value3>)
```

#### Example 1: vehicle type
```text
TYPE Vehicle = (M100, M230, T101, T102, T120, T150)
```

#### Example 2: gate type
```text
TYPE GateID = (N01, N02, N03, W01, W02, W03, W04)
DECLARE Gate : GateID
```

#### When to choose enumerated type
| Scenario | Good enumerated field? | Why |
| --- | --- | --- |
| video format: DVD, BluRay, MP4, FourK | Yes | fixed range of possible values |
| student name | No | too many possible values |
| day of week | Yes | fixed list of seven values |
| telephone number | No | should be stored as string, not limited list |

---

### Pointer type

Sources: [9618/31 · October/November 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4); [9618/31 · May/June 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=4).

#### Definition
> A pointer data type is a user-defined non-composite data type that stores a memory address and indicates the type of data stored at that location.

#### Pseudocode pattern
```text
TYPE <PointerType> = ^<DataType>
DECLARE <PointerVariable> : <PointerType>
```

#### Example
```text
TYPE TNamePointer = ^STRING
DECLARE CurrentName : TNamePointer
```

#### Key exam terms
+ **stores address / memory location**
+ **points to data**
+ **indicates type of data stored at the memory location**
+ **dereference** means access the data at the address

---

### Record type

Sources: [9618/41 · October/November 2023 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_41.pdf#page=16); [9618/41 · October/November 2023 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_41.pdf#page=17); [9618/41 · October/November 2023 · Q2(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_41.pdf#page=18); [9618/41 · October/November 2023 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_41.pdf#page=21); [9618/42 · May/June 2025 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=19); [9618/42 · May/June 2025 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=21); [9618/42 · May/June 2025 · Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=22); [9618/42 · May/June 2025 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=28); [9618/41 · October/November 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=26); [9618/41 · October/November 2025 · Q3(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=31); [9618/32 · October/November 2024 · Q3(a), 3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=5); [9618/42 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=18); [9618/42 · October/November 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_42.pdf#page=19).

#### Definition
> A record is a user-defined composite data type that contains a fixed number of fields, where the fields may be of different data types.

#### Pseudocode pattern
```text
TYPE <RecordName>
    DECLARE <Field1> : <DataType>
    DECLARE <Field2> : <DataType>
ENDTYPE
```

#### Example: booking record
```text
TYPE Booking
    DECLARE BookingNumber : STRING
    DECLARE Destination : STRING
    DECLARE ClientName : STRING
    DECLARE ClientTelephone : STRING
    DECLARE DateOfDeparture : DATE
    DECLARE PickupAddress : STRING
    DECLARE TaxiUsed : Vehicle
ENDTYPE
```

#### Example: video library record
```text
TYPE VideoLibrary
    DECLARE VideoID : STRING
    DECLARE Title : STRING
    DECLARE ReleaseYear : INTEGER
    DECLARE PurchaseDate : DATE
    DECLARE VideoFormat : STRING
    DECLARE RunningTime : INTEGER
ENDTYPE
```

#### Field assignment pattern
```text
Flight1.FlightNumber ← "SB2789"
Flight1.Destination ← "Dublin"
Flight1.FlightDate ← 30/07/2025
Flight1.Gate ← "N03"
Flight1.Airline ← "Cambridge Airways"
```

#### Exam warning
| Field | Better data type | Reason |
| --- | --- | --- |
| telephone number | STRING | may contain leading zero / spaces / + symbol; not used for arithmetic |
| ID code | STRING | may contain letters and numbers |
| year | INTEGER | whole number |
| price | REAL / CURRENCY | contains decimal value |
| date | DATE | date value |

---

### Set type

Sources: [9618/31 · October/November 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=7); [9618/31 · October/November 2024 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=8); [9618/32 · May/June 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=5).

#### Definition
> A set is a user-defined composite data type that contains an unordered collection of distinct elements. Set theory operations such as union and intersection can be applied. All elements are of the same data type.

#### Required ideas / marking points
+ **composite data type**
+ **unordered elements**
+ **same data type**
+ **set theory operations**
+ **union / intersection / difference**

#### Pseudocode pattern
```text
TYPE <SetType> = SET OF <DataType>
DEFINE <VariableName> (<values>) : <SetType>
```

#### Example: mathematical operators
```text
TYPE SymbolSet = SET OF CHAR
DEFINE Operators ('+', '–', '*', '/', '^') : SymbolSet
```

#### Common mistake
| Mistake | Correction |
| --- | --- |
| writing `TYPE SymbolSet = ('+', '-', '*')` | that looks like an enumerated type, not a set |
| forgetting `SET OF CHAR` | set type needs the element data type |
| saying set elements are ordered | sets are unordered |
| mixing data types inside one set | all elements should be same data type |

---

### Class and object types

Sources: [9618/42 · May/June 2025 · Q3(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=33); [9618/42 · May/June 2025 · Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=37); [9618/42 · May/June 2025 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=39); [9618/42 · May/June 2025 · Q3(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=40); [9618/42 · May/June 2025 · Q3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=42); [9618/42 · May/June 2025 · Q3(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=43); [9618/41 · October/November 2024 · Q2(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=12); [9618/41 · October/November 2024 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=13); [9618/41 · October/November 2024 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=14); [9618/41 · October/November 2024 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=15); [9618/41 · October/November 2024 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=17); [9618/41 · May/June 2023 · Q2(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=12); [9618/41 · May/June 2023 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=14); [9618/41 · May/June 2023 · Q2(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=16); [9618/41 · May/June 2023 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=18); [9618/41 · May/June 2023 · Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=20); [9618/41 · May/June 2023 · Q2(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=24); [9618/41 · October/November 2025 · Q2(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=15); [9618/41 · October/November 2025 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=16); [9618/41 · October/November 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=17); [9618/41 · October/November 2025 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=18); [9618/41 · October/November 2025 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=20); [9618/41 · October/November 2025 · Q2(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=21); [9618/41 · October/November 2025 · Q2(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=22); [9618/43 · October/November 2025 · Q1(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=7); [9618/43 · October/November 2025 · Q1(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=8); [9618/43 · October/November 2025 · Q1(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=9); [9618/43 · October/November 2025 · Q1(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=10); [9618/43 · October/November 2025 · Q1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=11); [9618/43 · October/November 2025 · Q1(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=12); [9618/43 · October/November 2025 · Q1(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=15); [9618/32 · October/November 2024 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=11); [9618/32 · October/November 2024 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=12).

A class defines the properties and methods shared by its objects. Each object is one instance of the class and stores its own property values.

```text
CLASS Reading
    PRIVATE SensorID : STRING
    PRIVATE Value : REAL

    PUBLIC PROCEDURE NEW(GivenID : STRING, GivenValue : REAL)
        SensorID <- GivenID
        Value <- GivenValue
    ENDPROCEDURE

    PUBLIC FUNCTION GetValue() RETURNS REAL
        RETURN Value
    ENDFUNCTION

    PUBLIC PROCEDURE SetValue(NewValue : REAL)
        Value <- NewValue
    ENDPROCEDURE
ENDCLASS

DECLARE CurrentReading : Reading
CurrentReading <- NEW Reading("S17", 18.5)
CurrentReading.SetValue(19.0)
OUTPUT CurrentReading.GetValue()
```

`PRIVATE` prevents code outside the class from changing a property directly. The constructor `NEW` creates and initialises an object; public methods provide controlled access to its state.

---

## 13.2 File Organisation and Access

### File organisation overview

Sources: [9618/32 · May/June 2024 · Q7(a), 7(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=8); [9618/32 · May/June 2024 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=9); [9618/31 · May/June 2024 · Q4(a), 4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=7); [9618/31 · October/November 2023 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4); [9618/32 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=4); [9618/32 · October/November 2024 · Q2(a), 2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=5).

| File organisation | How records are stored | Common access method | Good for |
| --- | --- | --- | --- |
| Serial | no key order; often chronological order / order of arrival | sequential access | transaction logs, backup, batch processing |
| Sequential | ordered by a key field | sequential access or direct access | master files, sorted customer/account records |
| Random | record location based on record key / hashing | direct access | fast lookup, update, delete of individual records |

---

### Serial file organisation

Sources: [9618/32 · October/November 2024 · Q2(a), 2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=5); [9618/31 · May/June 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=7).

#### Exam-style answer
> In a serial file, records are stored in the order they are added, often chronological order. There is no ordering by key field, so records must be checked one after another until the required record is found or all records have been checked.

#### Suitable uses
+ transaction file
+ log file
+ backup file
+ data collected before sorting

#### Common mistake
> Serial means one record only.

Wrong. Serial means records are stored **without key order**.

---

### Sequential file organisation

Sources: [9618/32 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=4); [9618/31 · May/June 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=7); [9618/32 · May/June 2024 · Q7(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=8); [9618/31 · October/November 2023 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4).

#### Exam-style answer
> In a sequential file, records are stored in order of a key field. The key field is compared as the file is searched, and the search can stop when the required key is found or when the current key is greater than the target key.

#### Key points
+ Records are **ordered**.
+ Order is based on a **key field**.
+ Sequential access reads records from the start.
+ Updating may require creating a **new version of the file**.

#### Serial vs sequential
| Point | Serial file | Sequential file |
| --- | --- | --- |
| Order | order of arrival / chronological | order of key field |
| Search | check every record until found / EOF | check until found or key exceeded |
| Key field | not required for order | required for order |
| Efficiency | usually slower for search | can stop earlier if key exceeded |

---

### Random file organisation

Sources: [9618/31 · October/November 2023 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4); [9618/32 · May/June 2024 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=9).

#### Exam-style answer
> In a random file, records are stored in no particular sequence. There is a relationship between the record key and its location in the file, often using a hashing algorithm, so records can be accessed directly.

#### Suitable uses
+ fast account lookup
+ stock item lookup
+ updating individual records
+ deleting / overwriting records

---

### Sequential access

Sources: [9618/31 · May/June 2024 · Q4(a), 4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=7); [9618/32 · October/November 2023 · Q12(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=9); [9618/32 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=4); [9618/31 · May/June 2023 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=8); [9618/31 · October/November 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4).

#### Exam-style answer
> Sequential access searches records one after another from the physical start of the file until the record is found or the end of file is reached.

#### Pseudocode idea

Each line of `Customer.txt` contains an integer ID, a comma and a name, for example `12,Patel`. The search key `SearchID` is an integer. For this example, `FirstField(Line : STRING) RETURNS STRING` returns the text before the first comma and `STRING_TO_INTEGER(Text : STRING) RETURNS INTEGER` converts a valid decimal string.

```text
DECLARE Line : STRING
DECLARE CurrentID : INTEGER
DECLARE Found : BOOLEAN
Found ← FALSE
OPENFILE "Customer.txt" FOR READ
WHILE NOT EOF("Customer.txt") AND Found = FALSE
    READFILE "Customer.txt", Line
    CurrentID ← STRING_TO_INTEGER(FirstField(Line))
    IF CurrentID = SearchID THEN
        Found ← TRUE
    ENDIF
ENDWHILE
CLOSEFILE "Customer.txt"
OUTPUT Found
```

---

### Direct access

Sources: [9618/32 · May/June 2024 · Q7(a), 7(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=8); [9618/32 · May/June 2024 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=9); [9618/33 · May/June 2025 · Q11](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=14); [9618/31 · May/June 2025 · Q12](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=15); [9618/32 · May/June 2025 · Q13](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=12); [9618/32 · May/June 2023 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=7). The question distinguishes indexed sequential access from random-file hashing.

**Distinguish the organisation:** in indexed sequential access, search the key index for the record address. In random access, calculate an address from the key and follow the collision-resolution rule if that location holds another record. Do not describe every direct-access file as an unindexed sequential scan.

#### Exam-style answer
> Direct access allows a record to be accessed without reading every previous record. A calculation or index can be used to identify the likely record location.

#### Typical pseudocode keywords
```text
OPENFILE "AccountRecords.dat" FOR RANDOM
Location ← Hash(AccountNumber)
SEEK "AccountRecords.dat", Location
GETRECORD "AccountRecords.dat", Customer
```

---

### Hashing algorithm

Sources: [9618/41 · October/November 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=28); [9618/41 · October/November 2025 · Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=29); [9618/41 · October/November 2025 · Q3(f)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=33); [9618/32 · May/June 2024 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=8); [9618/32 · May/June 2024 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=9); [9618/42 · May/June 2025 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=24); [9618/42 · May/June 2025 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=25); [9618/31 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=7); [9618/31 · May/June 2023 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=4).

#### Definition
> A hashing algorithm maps a record key to an initial slot in a random file or a separate index. Compare keys and resolve any collisions before using the slot.

**Hash index for a sequential file:** keep fixed-length records in key order. In a separate table, hash each key and store its `(key, record number)` pair. For a lookup, probe the table until the key matches and use the stored record number to read the file directly. If an insertion moves records, update their index entries or rebuild the index. The hash slot and file record number can differ.

#### Example
```text
Location ← AccountNumber MOD 1000
```

#### Key exam terms
+ **record key**
+ **hash value**
+ **storage location**
+ **same key gives same location**
+ **used for direct access**

---

### Collision and collision resolution

Sources: [9618/32 · October/November 2023 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=3); [9618/32 · October/November 2023 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=4); [9618/31 · May/June 2023 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=4); [9618/41 · October/November 2025 · Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=29); [9618/41 · October/November 2025 · Q3(f)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=33); [9618/42 · May/June 2025 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=25); [9618/32 · May/June 2024 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=9). Storage seeks a free slot; retrieval seeks the matching key. These are different stopping conditions.

#### Definition
> A collision occurs when two different record keys are processed by the hashing algorithm and produce the same hash value / storage location.

#### Methods of overcoming collisions
| Method | How it works |
| --- | --- |
| Linear probing / closed hashing | Start at original hash location, then check following locations until a free slot is found |
| Overflow area / open hashing | Store collided records in a separate overflow area and search it linearly |
| Chaining | Each storage location holds a reference to a chain / collection of records with the same hash value |

#### Common mistake
| Weak answer | Better answer |
| --- | --- |
| collision means the file crashes | collision means two keys produce the same storage location |
| just “try another place” | search linearly from original hash location until first available slot |
| hashing guarantees unique addresses | hashing can produce collisions |

---

## 13.3 Floating-Point Numbers

### Format of floating-point representation

Sources: [9618/32 · May/June 2025 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=4); [9618/32 · May/June 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=5); [9618/32 · October/November 2024 · Q4(a), 4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=6); [9618/31 · May/June 2024 · Q1(a), 1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=4); [9618/32 · October/November 2025 · Q2(a), 2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=7); [9618/31 · October/November 2024 · Q1(a), 1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=4).

A binary floating-point number is stored using:

1. **Mantissa**: stores the significant digits / value.  
2. **Exponent**: stores how far the binary point is moved.  
3. **Two's complement**: used for both mantissa and exponent in this syllabus.

#### General idea
```text
Number = Mantissa × 2^Exponent
```

#### Important assumption
The binary point is normally placed immediately after the sign bit in the mantissa.

Example mantissa:
```text
0.101101...
```

---

### Normalisation

Sources: [9618/33 · May/June 2025 · Q2(a), 2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=7); [9618/31 · October/November 2025 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=6); [9618/31 · October/November 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=7); [9618/31 · May/June 2025 · Q2(a), 2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=7); [9618/31 · May/June 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=3); [9618/32 · October/November 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=6); [9618/31 · October/November 2021 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w21_ms_31.pdf#page=3). Recent questions apply normalisation; the older question supplies the maximum-precision explanation.

#### Rule
For non-zero numbers a normalised mantissa uses the available bits efficiently. A zero mantissa has no leading change of bit, so zero cannot be normalised. Use all zeros for both fields here unless the question specifies another convention.

| Number type | Normalised mantissa starts with |
| --- | --- |
| Positive | `01` |
| Negative | `10` |

#### Why normalise?
> Normalisation gives the maximum precision for the number of bits available in the mantissa.

#### Key exam terms
+ **maximum precision**
+ **full use of mantissa bits**
+ **two most significant mantissa bits differ for a normalised non-zero value**
+ positive starts **01**
+ negative starts **10**

---

### Positive denary to floating-point

Sources: [9618/31 · May/June 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=3); [9618/32 · May/June 2024 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=4); [9618/32 · October/November 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=7); [9618/31 · October/November 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=4); [9618/31 · October/November 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=3).

#### Example: +54.8125 using 12-bit mantissa and 4-bit exponent

Step 1: Convert to binary.

```text
54 = 32 + 16 + 4 + 2 = 110110
0.8125 = 0.5 + 0.25 + 0.0625 = .1101
54.8125 = 110110.1101
```

Step 2: Move binary point to normalised form.

```text
110110.1101 = 0.1101101101 × 2^6
```

Step 3: Fill mantissa and exponent.

```text
Mantissa: 011011011010
Exponent: 0110
```

#### Exam warning
If the question gives 10 mantissa bits, write 10 bits. If it gives 12 mantissa bits, write 12 bits.

---

### Negative denary to floating-point

Sources: [9618/31 · October/November 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=7); [9618/33 · May/June 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=7); [9618/32 · October/November 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=6); [9618/31 · May/June 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=7); [9618/31 · May/June 2024 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=4).

#### Method
1. Convert the positive version to binary.  
2. Convert to negative using two's complement.  
3. Normalise.  
4. Write mantissa and exponent with the required number of bits.

#### Example: –25.3125 using 10-bit mantissa and 6-bit exponent

Step 1: Positive version.

```text
25.3125 = 11001.0101
```

Step 2: Negative two's complement form.

```text
-25.3125 = 100110.1011
```

Step 3: Normalise.

```text
100110.1011 = 1.001101011 × 2^5
```

Step 4: Store in 10-bit mantissa and 6-bit exponent.

```text
Mantissa: 1001101011
Exponent: 000101
```

#### Common mistake
| Mistake | Correction |
| --- | --- |
| normalising negative number as `01...` | negative normalised mantissa starts `10...` |
| converting exponent as unsigned when negative exponent needed | exponent is two's complement too |
| forgetting fractional bits | binary fractions use 1/2, 1/4, 1/8, 1/16... |

---

### Floating-point to denary

Sources: [9618/32 · May/June 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=5); [9618/31 · October/November 2024 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=4); [9618/31 · May/June 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=4); [9618/32 · October/November 2025 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=7); [9618/32 · October/November 2024 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=6).

#### Method
1. Read the exponent. If MSB is 1, convert from two's complement.  
2. Move the binary point by the exponent value.  
3. Convert the mantissa value to denary.  
4. If mantissa starts with 1, treat it as negative two's complement.

With an 8-bit mantissa and 4-bit exponent, `10100000 1110` means −0.75 × 2⁻² = −0.1875. A negative exponent moves the point left. Extend the sign bit on the left when needed. A zero mantissa gives zero for every exponent and cannot be normalised by shifting.

#### Example: 12-bit mantissa, 4-bit exponent

```text
Mantissa: 101000101011
Exponent: 0110
```

Exponent:
```text
0110 = 6
```

Move binary point 6 places right:
```text
1010001.01011
```

Convert as two's complement:
```text
= -64 + 16 + 1 + 0.25 + 0.0625 + 0.03125
= -46.65625
```

#### Exam-style answer structure
1. Show exponent conversion.  
2. Show binary point movement.  
3. Show denary calculation.  
4. Give final denary answer.

---

### Precision, range, rounding, overflow and underflow

Sources: [9618/32 · May/June 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=4); [9618/32 · October/November 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=3); [9618/33 · October/November 2025 · Q2(a), 2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=7); [9618/31 · October/November 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=4); [9618/32 · May/June 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=4); [9618/32 · October/November 2022 · Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w22_ms_32.pdf#page=4). The precision/range trade-off assumes a fixed total word length; the older question supplies underflow evidence.

| Concept | Meaning | Exam phrase |
| --- | --- | --- |
| Precision | Level of detail the format can represent | more mantissa bits give finer spacing at a fixed exponent |
| Range | Size of numbers that can be represented | more exponent bits gives greater range |
| Rounding error | Difference between the exact value and its stored approximation | a value between two representable numbers must be rounded or truncated |
| Overflow | Number too large to be represented | exponent / storage range not enough |
| Underflow | Number too close to zero to be represented | very small value cannot be stored |

#### Exam-style wording
> More mantissa bits increase precision; more exponent bits increase range. With a fixed total word length, allocating more bits to one field leaves fewer for the other. If the mantissa cannot hold every significant bit, truncation or rounding loses precision; overflow means an arithmetic result is outside the format’s representable range.

#### Common mistake
| Student writes | Why weak |
| --- | --- |
| more exponent bits means more accurate | exponent affects range, not precision |
| rounding error only happens in denary | binary fractions often cannot exactly represent denary fractions |
| underflow means negative number | underflow means too small / too close to zero |
| overflow means syntax error | overflow means too large to store |

---

## Key exam terms

### User-defined data types
+ **user-defined data type**
+ **non-composite**
+ **composite**
+ **does not refer to another data type**
+ **contains multiple elements**
+ **grouped under a single identifier**
+ **fixed list of possible values**
+ **fixed range of possible values**
+ **stores addresses / memory locations**
+ **record contains fields**
+ **fields may be of different data types**
+ **set is unordered**
+ **set theory operations**

### File organisation and access
+ **records stored in chronological order**
+ **records stored in order of a key field**
+ **sequential access searches records one after another**
+ **from the physical start of the file**
+ **until the record is found / EOF**
+ **direct access**
+ **record key**
+ **hashing algorithm**
+ **hash value / storage location**
+ **collision**
+ **linear probing**
+ **overflow area**
+ **chaining**

### Floating-point
+ **mantissa**
+ **exponent**
+ **two's complement**
+ **normalised**
+ **binary point moved**
+ **positive starts 01**
+ **negative starts 10**
+ **precision**
+ **range**
+ **rounding error / truncation**
+ **overflow**
+ **underflow**

---

## Type Operations and File Selection Drill

Pointers store addresses. In Cambridge notation `^Score` obtains an address and `Current^` accesses the value at the stored address. Assigning one pointer to another copies an address, so both can refer to the same variable. Do not dereference an uninitialised pointer.

```text
TYPE TIntPointer = ^INTEGER
DECLARE Score : INTEGER
DECLARE Current, Other : TIntPointer
Score <- 12
Current <- ^Score
Other <- Current
Other^ <- Other^ + 5
OUTPUT Score, Current^, Other^
```

All three outputs are 17. No separate copy of `Score` was created.

A set has no order and contains no duplicate elements. Union includes elements in either set; intersection includes elements in both; difference `A − B` includes elements in A but not B. The mathematical symbols ∪, ∩, − and ∈ below specify set operations and membership for this exercise.

1. Define an enumerated type for states `Waiting`, `Running` and `Complete`; declare a variable and assign `Running` to it. **[2]**
2. Define a pointer to `REAL`, declare `Price` and two pointers to it, initialise `Price` to 8.5, and use the second pointer to increase the referenced value by 1.5. State the final value read through each pointer. **[6]**
3. Define an integer set type and sets `A={2,4,6}` and `B={4,7}`. Give `A ∪ B`, `A ∩ B`, `A − B`, and the truth value of `7 ∈ A`. **[5]**
4. Select file organisation for (a) appending events in arrival order, (b) processing all customer records in customer-ID order, and (c) locating one fixed-size record directly from a key. For (b) and (c), choose sequential or direct access and justify each choice. **[4]**

**Total: 17 marks**

### Type Operations and File Selection Drill Answers

1. `TYPE JobState = (Waiting, Running, Complete)` **[1]**; `DECLARE State : JobState` and `State <- Running` **[1]**.
2. A suitable solution is below. Define the pointer type **[1]** and declare the variable and both pointers **[1]**. Initialise `Price` and point `First` at it **[1]**. Point `Second` at the same variable, using either `Second <- First` or `Second <- ^Price` **[1]**. Increase the value through `Second^` **[1]**. Both final dereferences give 10.0 **[1]**.

```text
TYPE TRealPointer = ^REAL
DECLARE Price : REAL
DECLARE First, Second : TRealPointer
Price <- 8.5
First <- ^Price
Second <- First
Second^ <- Second^ + 1.5
OUTPUT First^, Second^
```

3. `TYPE IntSet = SET OF INTEGER`, `DEFINE A (2, 4, 6) : IntSet`, `DEFINE B (4, 7) : IntSet` **[1]**. Union `{2,4,6,7}` **[1]**; intersection `{4}` **[1]**; difference `{2,6}` **[1]**; membership is FALSE **[1]**. Set display order is irrelevant; the union contains 4 only once.
4. (a) Serial **[1]**; (b) sequential **[1]**; (c) random, with a key-to-location calculation and a collision policy where hashing is used **[1]**. Read the whole customer file sequentially to follow key order. Use direct access to jump to a single target record. Both access choices with reasons **[1]**.

## Ordered File Processing Drill

`Keys.txt` contains unique integer keys, one per line, in ascending order. `NewKey` is an integer that is not already present. The input may be empty.

For this drill, use the supplied functions `STRING_TO_INTEGER(Text : STRING) RETURNS INTEGER` and `INTEGER_TO_STRING(Value : INTEGER) RETURNS STRING` to convert between decimal text and integers.

1. Write pseudocode to create `UpdatedKeys.txt`, inserting `NewKey` while preserving ascending order. Process the input sequentially; do not load all keys into an array. Close both files. **[6]**
2. A random file has slots 0–9. Its hash is `Key MOD 10`; collisions use linear probing with wrap-around. Starting empty, trace writes of keys 18, 28 and 38, then a read of key 38. Give the stored slots and the complete read probe sequence. **[4]**
3. A sequential file contains fixed-length records with keys 18 and 38 in that order. Insert key 28 in key order. Rebuild a separate, empty hash index in file order using the rule in part 2. Show each slot used and its `(key, record number)` pair, numbering records from zero. Trace a lookup of 38 to the record in the file. **[2]**

**Total: 12 marks**

### Ordered File Processing Drill Answers

1. Opens both files in appropriate modes **[1]**. Reads each line as a string to EOF and converts the key to an integer for comparison **[1]**. Writes the new key as text once before the first greater key **[1]**. Copies each original line once **[1]**. Writes the new key as text at the end if still needed, including for empty input **[1]**. Closes both files **[1]**.

```text
DECLARE Key : INTEGER
DECLARE Line, NewLine : STRING
DECLARE Inserted : BOOLEAN
Inserted <- FALSE
NewLine <- INTEGER_TO_STRING(NewKey)
OPENFILE "Keys.txt" FOR READ
OPENFILE "UpdatedKeys.txt" FOR WRITE
WHILE NOT EOF("Keys.txt")
    READFILE "Keys.txt", Line
    Key <- STRING_TO_INTEGER(Line)
    IF Inserted = FALSE AND NewKey < Key THEN
        WRITEFILE "UpdatedKeys.txt", NewLine
        Inserted <- TRUE
    ENDIF
    WRITEFILE "UpdatedKeys.txt", Line
ENDWHILE
IF Inserted = FALSE THEN
    WRITEFILE "UpdatedKeys.txt", NewLine
ENDIF
CLOSEFILE "Keys.txt"
CLOSEFILE "UpdatedKeys.txt"
```

If the two input lines contain `2` and `10`, inserting `7` produces three lines in the order `2, 7, 10`. Comparing the strings `"7"` and `"10"` would put the new key last. Also test empty input and insertion before the first or after the last key. Writing a new file avoids overwriting unread source data.

2. 18 → slot 8 **[1]**; 28 → slot 9 **[1]**; 38 → slot 0 **[1]**. Reading 38 probes 8, 9, 0 and compares the stored key at each slot **[1]**. A read must use the same hash and probe rule as a write. An unsuccessful search stops at an unused slot or after ten probes; deletions would require a marker that preserves probe chains.

3. Slot 8 stores `(18, 0)`, slot 9 stores `(28, 1)` and slot 0 stores `(38, 2)` **[1]**. Compare the keys at slots 8, 9 and 0, then read file record 2 **[1]**. The old record number 1 now points to key 28.

## Class Object and Hashing Methods Drill

1. Write a class `Stock` with two private integer properties for the available and reserved unit counts. Its constructor takes a non-negative initial quantity, all available. A public procedure `Reserve` must move a positive number of available units to reserved stock only if enough are available. A public function `Available` returns the remaining count. Create an object with 12 units, request 5 and then 8, and output the final available count. **[8]**
2. For key `123456` and 100 file slots, calculate the address using (a) remainder hashing with `Key MOD 100`, and (b) folding into two-digit groups followed by `MOD 100`. Explain one rule that both reading and writing must follow. **[4]**

**Total: 12 marks**

### Class Object and Hashing Methods Drill Answers

1. Class with both private integer properties **[1]**. Constructor initialises both counts **[1]**. Public procedure checks positivity and availability, including exact equality **[1]**, decreases available units **[1]** and increases reserved units by the same amount, leaving both unchanged on rejection **[1]**. Function returns the available count **[1]**. Declare and construct the object **[1]**, then make both calls and output 7 **[1]**. **[8]**

   ```text
   CLASS Stock
       PRIVATE Units : INTEGER
       PRIVATE Held : INTEGER

       PUBLIC PROCEDURE NEW(Initial : INTEGER)
           Units <- Initial
           Held <- 0
       ENDPROCEDURE

       PUBLIC PROCEDURE Reserve(Quantity : INTEGER)
           IF Quantity > 0 AND Quantity <= Units THEN
               Units <- Units - Quantity
               Held <- Held + Quantity
           ENDIF
       ENDPROCEDURE

       PUBLIC FUNCTION Available() RETURNS INTEGER
           RETURN Units
       ENDFUNCTION
   ENDCLASS

   DECLARE Batch : Stock
   Batch <- NEW Stock(12)
   Batch.Reserve(5)
   Batch.Reserve(8)
   OUTPUT Batch.Available()
   ```

2. Remainder hashing gives `123456 MOD 100 = 56` **[1]**. Folding gives `(12 + 34 + 56) MOD 100 = 102 MOD 100 = 2` **[2]**. A read must use the same hashing algorithm and collision-resolution rule as the corresponding write **[1]**. **[4]**

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

| Topic | Common mistake | Correction |
| --- | --- | --- |
| Record | Missing `ENDTYPE` | Always close a record declaration |
| Record | Wrong data type for phone number | Use `STRING`, not `INTEGER` |
| Enumerated type | Quoting enum values as strings | Use identifiers like `DVD`, `MP4`, `BluRay` |
| Set | Forgetting `SET OF` | A set type must state element type |
| Set | Saying elements are ordered | Sets are unordered |
| Composite | Saying all composite fields must be same type | Record fields may be different types; set elements are same type |
| Sequential file | Saying sequential file means random order | Sequential file is ordered by key field |
| Serial file | Saying serial file is sorted | Serial file is stored in order of arrival / chronological order |
| Hashing | Saying no collisions occur | Collisions can occur and must be handled |
| Floating-point | Forgetting to show working | show the binary conversion / point movement |
| Floating-point | Wrong normalisation pattern | Positive starts `01`, negative starts `10` |
| Mantissa/exponent | Mixing precision and range | Mantissa → precision; exponent → range |

---

## Scenario Answer Bank

### Describe a record data type
> A record is a user-defined composite data type. It contains a fixed number of fields, and the fields can be of different data types. The fields are grouped under one identifier.

### Declare a record
```text
TYPE Order
    DECLARE AccountNumber : STRING
    DECLARE OrderNumber : STRING
    DECLARE OrderPrice : REAL
    DECLARE OrderDate : DATE
ENDTYPE
```

### Explain why a field should be enumerated
> This field has a fixed range of possible values, so an enumerated type would restrict the values to valid options and make the program less error-prone.

### Describe a set
> A set is a user-defined composite data type containing unordered elements of the same data type. Set theory operations such as union, intersection and difference can be applied.

### Describe sequential access
> Sequential access searches records one after another from the physical start of the file until the required record is found or the end of file is reached.

### Explain serial vs sequential file search
> In a serial file, records are stored in chronological order, so every record may need to be checked. In a sequential file, records are stored in order of a key field, so the key can be compared and the search can stop when the current key exceeds the target key.

### Explain hashing
> Hash the key to find the initial slot. Resolve collisions and check the stored key. The matching slot holds the record in a random file or its record number in a separate index for a sequential file.

### Explain collision resolution
> A collision occurs when two record keys generate the same hash value. It can be resolved by linear probing, by searching an overflow area, or by using a chain of records from the hashed location.

### Explain precision and range
> Increasing the number of bits in the mantissa increases precision. Increasing the number of bits in the exponent increases the range of numbers that can be represented.

### Explain rounding error
> Some denary fractions cannot be represented exactly in binary. Because the number of bits is fixed, the value may be rounded or truncated, causing a loss of precision.

---

## Process Diagrams

### Choosing a user-defined type

```mermaid
flowchart TD
A[Need to store problem-specific data?] --> B{One value or grouped data?}
B -->|One fixed list| C[Enumerated type]
B -->|Memory address| D[Pointer type]
B -->|Multiple fields| E[Record]
B -->|Unordered same-type collection| F[Set]
B -->|Object with attributes and methods| G[Class/Object]
```

### Floating-point conversion process

```mermaid
flowchart TD
A[Read question: mantissa bits + exponent bits] --> B[Convert denary to binary]
B --> C{Sign of value?}
C -->|Zero| Z[Use all zeros in both fields]
Z --> H
C -->|Positive| D[Normalise so mantissa starts 01]
C -->|Negative| E[Use two's complement then normalise so mantissa starts 10]
D --> F[Count binary point movement]
E --> F
F --> G[Convert exponent to two's complement]
G --> H[Fill mantissa and exponent boxes]
```

---

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

**Total: 10 marks**

### Questions

1. State the difference between composite and non-composite data types. [2]  
2. Write an enumerated type called `Day` for Monday, Tuesday and Wednesday. [2]  
3. State why `TelephoneNumber` should usually be stored as `STRING`. [1]  
4. Describe sequential access. [2]  
5. State what a collision is in hashing. [1]  
6. In floating-point representation, what is the effect of increasing mantissa bits? [1]  
7. What should the first two bits of a normalised positive mantissa be? [1]

## Quick Check Answers

1. A composite type groups components, such as members of a set [1]. A non-composite type holds a single value, such as one address [1].
2. `TYPE Day = (Monday, Tuesday, Wednesday)` [2].  
3. It may contain leading zeros / symbols / spaces and is not used for arithmetic [1].  
4. Records are searched one after another [1] from the physical start of the file until found / EOF [1].  
5. When two different keys produce the same hash value / storage location [1].  
6. Precision increases because more significant bits are available. [1]
7. `01` [1].

---

## 20-Mark Exam Practice

**Total: 20 marks**

### Question 1: User-defined data types [8]

A monitoring station records one sample per visit. It stores six items.

+ station code, including any leading zeros
+ date of the visit
+ number of readings taken
+ mean temperature, which may include a fraction
+ whether the instrument was calibrated
+ sample medium, chosen from `AIR`, `SOIL`, `WATER`

(a) Define an enumerated type `Medium` for the sample medium. [2]

(b) Define a record type `Sample` for all six items. Declare one sample, assign station code `"007"` and medium `SOIL`, then output both fields. [4]

(c) Explain why `Medium` suits an enumerated type. [2]

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points

(a)
```text
TYPE Medium = (AIR, SOIL, WATER)
```
`TYPE Medium =` [1], correct list of values [1]

(b)
```text
TYPE Sample
    DECLARE StationCode : STRING
    DECLARE VisitDate : DATE
    DECLARE ReadingCount : INTEGER
    DECLARE MeanTemperature : REAL
    DECLARE Calibrated : BOOLEAN
    DECLARE SampleMedium : Medium
ENDTYPE
```
Record declaration with a code that preserves leading zeros and a date [1], integer count and real mean [1], Boolean calibration flag and enumerated medium [1]. Declare an instance, assign both specified values and read them back [1].

```text
DECLARE Visit : Sample
Visit.StationCode ← "007"
Visit.SampleMedium ← SOIL
OUTPUT Visit.StationCode, Visit.SampleMedium
```

(c) Fixed range/list of possible values [1]; restricts values to valid options / makes program less error-prone [1]

---

### Question 2: File organisation and hashing [6]

A stock file stores 100 000 records. Each stock item has a unique stock code. The system often needs to find and update one individual record.

(a) State the most suitable file organisation. [1]  
(b) Explain how a hashing algorithm can be used to access a stock record. [3]  
(c) Describe one way to deal with a collision. [2]

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points

(a) Random file organisation [1]. This supports direct access.

(b) The stock code / record key is input to the hashing algorithm [1]; the algorithm calculates a hash value / location [1]; `SEEK` / direct access is used to go to that location and read/update the record [1]

(c) Linear probing: start at the original hash location [1], then try successive slots with wrap-around until a match, an empty slot or one complete pass [1]

Alternative: an overflow area or chaining is also valid when explained correctly.

---

### Question 3: Floating-point representation [6]

A number is stored using:

+ 10 bits for the mantissa
+ 6 bits for the exponent
+ two's complement for both mantissa and exponent

(a) Convert `+26.5` into normalised floating-point representation. Show working. [4]  
(b) Keep the exponent at 5 and shorten the mantissa to a sign bit and five fractional bits. Explain how this changes precision and why rounding `26.5` to the nearest representable value causes an error. [2]

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points

(a)
```text
26.5 = 11010.1
11010.1 = 0.110101 × 2^5
Mantissa = 0110101000
Exponent = 000101
```
Convert to binary [1], correct normalisation / exponent 5 [1], correct mantissa [1], correct exponent [1]

(b) Fewer fractional bits reduce precision. Adjacent values are now `2^5 × 2^−5 = 1` apart [1]. `26.5` lies midway between `26` and `27`, so either tie rule changes the value by `0.5` [1]. Accept either neighbour with the correct explanation. Repeating that precision falls does not explain the rounding error.

---

## Final Revision Checklist

- [ ] I can define and apply enumerated, record, set and pointer types.
- [ ] I can compare serial, sequential and random file organisation.
- [ ] I can apply hashing and explain collision handling.
- [ ] I can normalise and reason about floating-point range/precision.
- [ ] I can complete and self-mark both chapter practices.
