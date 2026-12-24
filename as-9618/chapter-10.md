# AS 9618 Chapter 10: Data Types and Structures

<div class="chapter-meta"><strong>AS 9618 · Paper 2</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: records and arrays; file processing; stacks, queues and linked lists.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

> **Paper 2 focus:** select, declare and process records, arrays and text files, then reason accurately about stack, queue and linked-list operations.

---

## Syllabus Map

| Syllabus objective | Where it is covered |
|---|---|
| Select suitable data types | Data Types |
| Define, read and update records | Records |
| Use array terminology, bounds and indexes | Arrays |
| Select and write 1D/2D arrays | Arrays |
| Bubble sort and linear search array data | Processing Array Data |
| Explain the need for files and process text files | Text Files |
| Define an abstract data type | Abstract Data Types |
| Describe the key features of stacks, queues and linked lists | Stacks; Queues; Linked Lists |
| Justify a suitable ADT for a given situation | Stacks; Queues; Linked Lists; Quick Check |
| Add, edit and delete data in each required ADT | Stacks; Queues; Linked Lists and Worked Example 3 |
| Describe separate array implementations of stacks, queues and linked lists | Array Implementations of ADTs |

---

## Data Types

Sources: [9618/21 · May/June 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=6); [9618/22 · October/November 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_22.pdf#page=4); [9618/22 · October/November 2024 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_22.pdf#page=4); [9618/21 · May/June 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_21.pdf#page=4); [9618/23 · October/November 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_23.pdf#page=4).

Choose a data type from what the value represents and how it will be processed.

| Type | Example | Suitable use |
|---|---|---|
| `INTEGER` | `-12`, `40` | counts and whole numbers |
| `REAL` | `18.75` | measurements and averages |
| `CHAR` | `'Y'` | one character |
| `STRING` | `"AB014"` | text and mixed-character codes |
| `BOOLEAN` | `TRUE` | two-state flags |
| `DATE` | `22/07/2026` | dates that need date operations |
| `ARRAY` | multiple same-type elements | lists and grids |
| `FILE` | persistent line data | data retained between runs |

Examples:

- store a telephone number as `STRING`, because arithmetic is not required and leading zeros matter
- store a count as `INTEGER`
- store a measured mass as `REAL`
- store one menu letter as `CHAR`

---

## Records

Sources: [9618/22 · May/June 2024 · Q3(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_22.pdf#page=6); [9618/22 · May/June 2024 · Q3(a)(ii), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_22.pdf#page=7); [9618/21 · October/November 2025 · Q3(a)(i), Q3(a)(ii), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=9); [9618/23 · May/June 2024 · Q3(a)(i), Q3(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_23.pdf#page=5); [9618/22 · May/June 2025 · Q7(c)(i), Q7(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=20); [9618/22 · October/November 2023 · Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_22.pdf#page=4).

A **record** stores related fields of different data types under one identifier.

```text
TYPE BookRecord
    DECLARE BookCode : STRING
    DECLARE Title : STRING
    DECLARE Price : REAL
    DECLARE Available : BOOLEAN
ENDTYPE

DECLARE CurrentBook : BookRecord
```

### Read and update fields

```text
INPUT CurrentBook.BookCode
INPUT CurrentBook.Title
INPUT CurrentBook.Price
CurrentBook.Available <- TRUE

OUTPUT CurrentBook.Title
CurrentBook.Price <- CurrentBook.Price + 1.50
```

### Array of records

```text
DECLARE Catalogue : ARRAY[1:100] OF BookRecord

Catalogue[1].BookCode <- "BK101"
Catalogue[1].Available <- TRUE
```

Use a record for one entity’s related fields, which can have different types. An array of records permits indexed access and iteration through entities, reducing duplicated code and simplifying testing and maintenance.

---

## Arrays

Sources: [9618/22 · May/June 2024 · Q3(a)(ii), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_22.pdf#page=7); [9618/22 · May/June 2025 · Q7(c)(i), Q7(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=20); [9618/23 · May/June 2024 · Q4(b)(i), Q4(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_23.pdf#page=7); [9618/22 · May/June 2023 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_22.pdf#page=4); [9618/22 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=9).

An array stores elements of the same data type.

### Terminology

| Term | Meaning |
|---|---|
| index | position used to access an element |
| lower bound | smallest valid index |
| upper bound | largest valid index |
| element | one stored value |
| dimension | number of indexes required |

### One-dimensional array

```text
DECLARE Score : ARRAY[1:30] OF INTEGER

FOR Index <- 1 TO 30
    INPUT Score[Index]
NEXT Index
```

### Two-dimensional array

```text
DECLARE Temperature : ARRAY[1:4, 1:7] OF REAL

FOR Week <- 1 TO 4
    FOR Day <- 1 TO 7
        INPUT Temperature[Week, Day]
    NEXT Day
NEXT Week
```

Select:

- 1D for a single sequence
- 2D for rows and columns
- an array of records for repeated entities with mixed field types

Always use the declared bounds. A dimension with bounds `L:U` has `U - L + 1` elements. Do not assume the first index is 0 or 1; a not-found/null sentinel must not be a valid index.

---

## Processing Array Data

### Linear search

Sources: [9618/22 · May/June 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=16); [9618/21 · October/November 2025 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=18); [9618/21 · May/June 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=10); [9618/21 · May/June 2023 · Q8(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=11); [9618/22 · October/November 2025 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=14); [9618/23 · October/November 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=16).

Compare the search value with each successive element. For a first-match search, stop at the first match or the end of the occupied range. Suppose only the first `Used` cells of `StudentID[1:30]` contain data, where `0 <= Used <= 30`. Search for `SearchID` and use 0 for an absent ID because the first legal index is 1.

```text
DECLARE Index, Position : INTEGER
Position <- 0
Index <- 1

WHILE Index <= Used AND Position = 0
    IF StudentID[Index] = SearchID THEN
        Position <- Index
    ENDIF
    Index <- Index + 1
ENDWHILE
OUTPUT Position
```

If `Used = 0`, the loop skips every cell. If the first match is in cell 3, `Position` holds 3 even though `Index` advances to 4. The loop stops before inspecting that next cell.

### Bubble sort

Sources: [9618/21 · May/June 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=11).

Compare adjacent items and swap those in the wrong order. Repeat passes, reducing the unsorted range as the largest remaining item reaches the end. An optimised version resets a swap flag before each pass and stops after a complete pass with no swaps.

```text
FOR Pass <- 1 TO 29
    FOR Index <- 1 TO 30 - Pass
        IF Score[Index] > Score[Index + 1] THEN
            Temp <- Score[Index]
            Score[Index] <- Score[Index + 1]
            Score[Index + 1] <- Temp
        ENDIF
    NEXT Index
NEXT Pass
```

For ascending order, the largest unsorted value reaches its final position after each pass.

If parallel arrays or records are used, swap the entire associated item, not just the sort key.

---

## Text Files

Sources: [9618/23 · May/June 2023 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=8); [9618/23 · May/June 2023 · Q8(b), Q8(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=9); [9618/23 · May/June 2023 · Q8(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=10); [9618/22 · May/June 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_22.pdf#page=12); [9618/21 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_21.pdf#page=5); [9618/21 · October/November 2024 · Q3(b), Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_21.pdf#page=6); [9618/21 · May/June 2025 · Q7(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=13); [9618/21 · May/June 2025 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=14); [9618/21 · October/November 2023 · Q8(a), Q8(b), Q8(c)(i), Q8(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_21.pdf#page=9).

A text file preserves data after a program ends and can store more items than a fixed-size array, subject to storage capacity. `READ` reads existing data; `WRITE` creates/replaces output; `APPEND` adds to the end without replacing existing contents. Convert non-string values when the specified text-file interface requires strings.

### Read every line

```text
DECLARE DataLine : STRING

OPENFILE "Readings.txt" FOR READ

WHILE NOT EOF("Readings.txt")
    READFILE "Readings.txt", DataLine
    OUTPUT DataLine
ENDWHILE

CLOSEFILE "Readings.txt"
```

### Write lines

```text
OPENFILE "Summary.txt" FOR WRITE
WRITEFILE "Summary.txt", ReportTitle
WRITEFILE "Summary.txt", Total
CLOSEFILE "Summary.txt"
```

### Append a line

```text
OPENFILE "Audit.txt" FOR APPEND
WRITEFILE "Audit.txt", NewEntry
CLOSEFILE "Audit.txt"
```

File checklist:

- correct filename
- correct mode
- read/write uses the opened file
- `EOF` prevents reading beyond the file
- file is closed
- empty-file cases are handled before division or average calculations

---

## Abstract Data Types

Sources: [9618/21 · May/June 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_21.pdf#page=6); [9618/22 · May/June 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=15). Related application questions assess a linked list implemented with arrays and pointers, and identify an operation that inserts a node. They support the examples and operations below, rather than the standalone ADT definition.

An **abstract data type (ADT)** is:

- a collection of data
- together with a defined set of operations on that data

The logical behaviour is separated from the implementation.

Examples:

- stack
- queue
- linked list

At AS Level, you must:

- describe their features
- justify their use
- trace adding, editing and deleting data
- describe how arrays and pointers can implement them

You are not required to write full pseudocode implementations for these ADTs.

---

## Stacks

Sources: [9618/23 · May/June 2023 · Q3(a)(i), Q3(a)(ii), Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=4); [9618/22 · October/November 2024 · Q3(a)(i), Q3(a)(ii), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_22.pdf#page=6); [9618/23 · October/November 2025 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=7); [9618/21 · October/November 2023 · Q3(a), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_21.pdf#page=5); [9618/23 · May/June 2025 · Q2(a)(i), Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=7).

A stack is **LIFO**: last in, first out.

| Operation | Effect |
|---|---|
| push | add an item at the top |
| pop | remove and return the top item |
| peek | inspect the top item without removing it |
| is empty | test whether no item is stored |
| is full | test whether a fixed implementation has no free position |

Example:

```text
Start: [A, B] where B is top
PUSH C: [A, B, C]
POP: returns C, leaves [A, B]
```

When a question allows an edit, check that the stack is non-empty and change only the top item. Leave the pointer unchanged. Adding uses `PUSH` and deleting uses `POP`. Do not bypass LIFO order to edit a buried item.

Suitable uses:

- undo history
- browser back history
- matching brackets
- returning from nested subroutine calls

Errors:

- **overflow:** push when full
- **underflow:** pop when empty

---

## Queues

Sources: [9618/22 · May/June 2023 · Q3(a)(i), Q3(a)(ii), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_22.pdf#page=4); [9618/23 · October/November 2023 · Q3(a), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_23.pdf#page=6); [9618/21 · May/June 2025 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=10); [9618/23 · May/June 2025 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=8); [9618/22 · October/November 2023 · Q8(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_22.pdf#page=14).

A queue is **FIFO**: first in, first out.

| Operation | Effect |
|---|---|
| enqueue | add an item at the rear |
| dequeue | remove and return the front item |
| inspect front | view the next item without removing it |
| is empty | test whether no item is stored |
| is full | test whether a fixed implementation has no free position |

Example:

```text
Front -> [A, B] <- Rear
ENQUEUE C: [A, B, C]
DEQUEUE: returns A, leaves [B, C]
```

Suitable uses:

- print jobs
- network packets awaiting processing
- customer requests
- keyboard buffers

A circular queue reuses array positions released at the front.

Editing a located queued record preserves the queue's positions, size and processing order. Adding uses `ENQUEUE` and deleting uses `DEQUEUE`.

---

## Linked Lists

Sources: [9618/22 · May/June 2025 · Q6(a)(i), Q6(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=14); [9618/22 · May/June 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=15); [9618/23 · October/November 2024 · Q3(a)(i), Q3(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_23.pdf#page=5); [9618/23 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_23.pdf#page=6); [9618/23 · October/November 2024 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_23.pdf#page=7); [9618/21 · May/June 2024 · Q3(a), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_21.pdf#page=6); [9618/22 · October/November 2023 · Q3(a), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_22.pdf#page=6); [9618/23 · May/June 2025 · Q2(b)(i), Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=8).

A linked list contains nodes. Each node stores:

- data
- a pointer to the next node

A start pointer identifies the first node. A null pointer marks the end.

```text
Start -> [A | 4] -> [C | 1] -> [F | NULL]
```

The physical array positions do not have to match the logical order.

### Insert

To insert `B` between `A` and `C`:

1. obtain a free node
2. store `B`
3. set `B.Next` to the node containing `C`
4. set `A.Next` to the new node

### Delete

To delete `C`:

1. find the previous node `B`
2. set `B.Next` to `C.Next`
3. return the removed node to the free list

### Edit

Change the data field of the target node without changing pointers unless its logical order also needs to change.

Benefits:

- nodes can be inserted/deleted without shifting every following element
- storage need not be contiguous

Costs:

- pointer storage is required
- direct indexed access is not available
- traversal must follow links from the start

---

## Array Implementations of ADTs

Sources: [9618/21 · May/June 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_21.pdf#page=6); [9618/23 · October/November 2025 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=7); [9618/23 · October/November 2024 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_23.pdf#page=7); [9618/23 · October/November 2023 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_23.pdf#page=6); [9618/22 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_22.pdf#page=6).

### Stack

Required components:

- `StackData` array
- `TopPointer`

For a stack that grows towards higher indices, check the pointer convention before accessing the top. Suppose cells 1 and 2 contain A and B. Both conventions below edit B in cell 2.

| Meaning of `TopPointer` | Pointer value | Cell to edit in a non-empty stack |
|---|---:|---|
| Last occupied position | 2 | `StackData[TopPointer]` |
| Next free position | 3 | `StackData[TopPointer - 1]` |

### Queue

One circular queue uses `QueueData[0:N-1]` with positive capacity `N`, a `FrontPointer` for the next removal, a `RearPointer` for the last insertion and a `Count`. The queue is empty at `Count = 0` and full at `Count = N`. Advancing past the last cell wraps to cell 0.

Another implementation stores just `Front` and `Count` alongside the array. It calculates the rear position when needed.

- If there is space, insert at `(Front + Count) MOD N` and increase `Count` by one.
- If there is an item, remove it at `Front`, set `Front <- (Front + 1) MOD N` and decrease `Count` by one.
- For a non-empty queue the last item is at `(Front + Count - 1) MOD N`.

### Linked list

One possible node record:

```text
TYPE Node
    DECLARE Data : STRING
    DECLARE NextPointer : INTEGER
ENDTYPE

DECLARE List : ARRAY[1:10] OF Node
DECLARE StartPointer : INTEGER
DECLARE FreeListPointer : INTEGER
```

The active list and free list are both chains of array positions.

Pointer diagrams should show:

- array index
- data
- next pointer
- start pointer
- free-list pointer
- null-pointer value

---

## Worked Example 1 — Array of Records

Store four runners. Each runner has an ID, name and time. Display the ID of the fastest runner.

```text
TYPE RunnerRecord
    DECLARE RunnerID : STRING
    DECLARE Name : STRING
    DECLARE Time : REAL
ENDTYPE

DECLARE Runner : ARRAY[1:4] OF RunnerRecord

FOR Index <- 1 TO 4
    INPUT Runner[Index].RunnerID
    INPUT Runner[Index].Name
    REPEAT
        INPUT Runner[Index].Time
    UNTIL Runner[Index].Time > 0
NEXT Index

FastestIndex <- 1

FOR Index <- 2 TO 4
    IF Runner[Index].Time < Runner[FastestIndex].Time THEN
        FastestIndex <- Index
    ENDIF
NEXT Index

OUTPUT Runner[FastestIndex].RunnerID
```

The complete record remains together, while `FastestIndex` identifies the winning entity.

---

## Worked Example 2 — File Summary

`Codes.txt` contains one workshop code string per line. Copy every non-empty
code to `CleanCodes.txt` and output how many codes were copied.

```text
DECLARE CodeLine : STRING
DECLARE Count : INTEGER

Count <- 0

OPENFILE "Codes.txt" FOR READ
OPENFILE "CleanCodes.txt" FOR WRITE

WHILE NOT EOF("Codes.txt")
    READFILE "Codes.txt", CodeLine
    IF CodeLine <> "" THEN
        WRITEFILE "CleanCodes.txt", CodeLine
        Count <- Count + 1
    ENDIF
ENDWHILE

CLOSEFILE "Codes.txt"
CLOSEFILE "CleanCodes.txt"

OUTPUT Count
IF Count = 0 THEN
    OUTPUT "No codes"
ENDIF
```

The variable receiving `READFILE` data is a string, matching the official text-file model.

---

## Worked Example 3 — Trace Three ADTs

### Stack trace

Start bottom-to-top: `[K, L]`

| Operation | Result | Returned value |
|---|---|---|
| PUSH M | [K, L, M] | |
| POP | [K, L] | M |
| PUSH N | [K, L, N] | |
| PEEK | [K, L, N] | N |

### Queue trace

Start front-to-rear: `[P, Q]`

| Operation | Result | Returned value |
|---|---|---|
| ENQUEUE R | [P, Q, R] | |
| DEQUEUE | [Q, R] | P |
| ENQUEUE S | [Q, R, S] | |

### Linked-list deletion

Before:

```text
Start -> A -> B -> C -> NULL
```

Delete `B`:

```text
A.Next <- B.Next
return B node to free list
```

After:

```text
Start -> A -> C -> NULL
```

Only links change; `C` does not need to move physically.

---

## Java Records, Arrays and Files

An ordinary class can represent an AS record: each object groups related fields. The example uses a `Result[]` array of records and swaps whole records when sorting. Both file fields are integers; the specified text format is exactly `id,mark` per line. Malformed lines are rejected individually, while an unreadable file raises `IOException` for the caller to handle.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

class Ch10JavaData {
    static class Result {
        final int id;
        final int mark;
        Result(int id, int mark) {
            if (id < 1 || mark < 0 || mark > 100) throw new IllegalArgumentException();
            this.id = id;
            this.mark = mark;
        }
    }

    static int find(Result[] results, int target) {
        for (int index = 0; index < results.length; index++)
            if (results[index].id == target) return index;
        return -1;
    }

    static void sortByMark(Result[] results) {
        boolean swapped = true;
        int high = results.length - 1;
        while (high > 0 && swapped) {
            swapped = false;
            for (int index = 0; index < high; index++) {
                if (results[index].mark > results[index + 1].mark) {
                    Result temporary = results[index];
                    results[index] = results[index + 1];
                    results[index + 1] = temporary;
                    swapped = true;
                }
            }
            high--;
        }
    }

    static Result[] load(Path path) throws IOException {
        List<Result> accepted = new ArrayList<>();
        for (String line : Files.readAllLines(path)) {
            try {
                String[] fields = line.split(",", -1);
                if (fields.length != 2) throw new IllegalArgumentException();
                accepted.add(new Result(Integer.parseInt(fields[0]), Integer.parseInt(fields[1])));
            } catch (IllegalArgumentException error) {
                System.out.println("Rejected: " + line);
            }
        }
        return accepted.toArray(new Result[0]);
    }

    static void save(Path path, Result[] results) throws IOException {
        List<String> lines = new ArrayList<>();
        for (Result result : results) lines.add(result.id + "," + result.mark);
        Files.write(path, lines);
    }

    static int[] rowTotals(int[][] marks) {
        int[] totals = new int[marks.length];
        for (int row = 0; row < marks.length; row++)
            for (int column = 0; column < marks[row].length; column++)
                totals[row] += marks[row][column];
        return totals;
    }

    public static void main(String[] args) throws IOException {
        Path directory = Files.createTempDirectory("as-data-");
        Path input = directory.resolve("input.txt");
        Path output = directory.resolve("output.txt");
        try {
            Files.write(input, List.of("3,80", "wrong", "4,101", "1,0", "2,80", "5,70,"));
            Result[] results = load(input);
            sortByMark(results);
            if (results.length != 3 || results[0].id != 1 || results[1].id != 3
                    || results[2].id != 2 || find(results, 1) != 0
                    || find(results, 2) != 2 || find(results, 9) != -1)
                throw new AssertionError();
            Result[] pair = {results[2], results[0]};
            sortByMark(pair);
            if (pair[0].id != 1 || pair[1].id != 2) throw new AssertionError();
            save(output, results);
            if (!Files.readAllLines(output).equals(List.of("1,0", "3,80", "2,80")))
                throw new AssertionError();
            Result[] empty = new Result[0];
            sortByMark(empty);
            if (find(empty, 1) != -1) throw new AssertionError();
            save(output, empty);
            if (load(output).length != 0) throw new AssertionError();
            if (!java.util.Arrays.equals(rowTotals(new int[][]{{2, 3}, {0, 4}}), new int[]{5, 4}))
                throw new AssertionError();
            System.out.println("Data tests passed");
        } finally {
            Files.deleteIfExists(input);
            Files.deleteIfExists(output);
            Files.delete(directory);
        }
    }
}
```

`ArrayList` temporarily collects an unknown number of file records; the algorithm then receives a fixed-length array. `Files.readAllLines` and `Files.write` open and close their resources. `Files.write` replaces an existing output file by default. For large files, use buffered line-by-line processing, as in [A2 Chapter 20](../a2-9618/chapter-20.md).

Transfer task: write the search and sort in Cambridge pseudocode, using the declared array bounds and a `BYREF` array parameter for the sorting procedure. Explain why a swap of only `mark` would corrupt the association with `id`.

---

## Targeted Syllabus Drill

1. A sports club stores nine items. Select the most suitable type for each, in order, from `DATE`, `CHAR`, `RECORD`, `FILE`, `BOOLEAN`, `INTEGER`, `STRING`, `REAL` and `ARRAY`. Types may repeat or go unused. Justify your choice for the membership code. **[10]**
   - Club name, paid flag and number of entrants
   - Mass in kg to one decimal place, date of birth for age calculations and a single team letter
   - Thirty times indexed by lap, a text stream kept between runs and a membership code such as `0072`
2. Define a record type `CrateRecord` to store a package code such as `0042`, the number of bottles packed, the crate's capacity in bottles and a sealed flag. Declare `Crate` and input all four fields. Assume valid input. Add one bottle only if the crate is unsealed and has space. In all cases output its code and the number of spaces remaining after this decision. **[10]**
3. Define index, lower bound and upper bound. Choose and justify the number of dimensions for each array. A warehouse stores the integer number of crates in each bay numbered 0 to 17. In a separate array it stores a real humidity reading from each of eight sensors in each of three rooms. Sensors are numbered 1 to 8 within each room, and rooms are numbered 1 to 3. Declare the arrays. Assuming both are populated, total the crates and output every reading. **[12]**
4. An array stack `S[1:5]` has `Top = 2` pointing to the last occupied cell. Describe each array access and change to `Top` for `PUSH("K")` then `POP`. **[2]**
5. A linked list uses `Data` and `Next` arrays, with `−1` meaning null. `Start = 3`, `Next[3] = 1`, `Next[1] = 4`, `Next[4] = −1`. The free list starts at 2. Trace the active indices, then delete the middle node and put it at the head of the free list. Show all pointer changes. **[3]**

### Targeted Syllabus Drill Answers

1. `STRING`, `BOOLEAN`, `INTEGER`, `REAL`, `DATE`, `CHAR`, `ARRAY`, `FILE`, `STRING` in the order given, one mark each **[9]**. A membership code is an identifier whose leading zeros must be preserved, so store it as text **[1]**. **[10]**
2. One mark for the record type structure and one for declaring `Crate` with that type **[2]**. Each correctly typed field read into the record earns one mark **[4]**. Check both the seal and available space **[1]** and increment the stored count exactly once only when both tests pass **[1]**. Output the code **[1]** and the correct remaining capacity **[1]** on every path. **[10]**

   ```text
   TYPE CrateRecord
       DECLARE Code : STRING
       DECLARE Packed : INTEGER
       DECLARE Capacity : INTEGER
       DECLARE Sealed : BOOLEAN
   ENDTYPE

   DECLARE Crate : CrateRecord
   INPUT Crate.Code
   INPUT Crate.Packed
   INPUT Crate.Capacity
   INPUT Crate.Sealed
   IF NOT Crate.Sealed AND Crate.Packed < Crate.Capacity THEN
       Crate.Packed <- Crate.Packed + 1
   ENDIF
   OUTPUT Crate.Code, Crate.Capacity - Crate.Packed
   ```

3. An index identifies a position. The lower and upper bounds are the smallest and largest valid indices respectively **[3]**. Bay number alone identifies a crate count, so one dimension suffices **[1]**. Sensor numbers repeat between rooms, so use two dimensions for room and sensor **[1]**. Each correct array declaration earns one mark **[2]**. Initialise the total and sum all 18 counts **[2]**. Traverse all three rooms and eight sensors, outputting each indexed value **[3]**. Accept transposed dimensions used consistently. **[12]**

   ```text
   DECLARE Crates : ARRAY[0:17] OF INTEGER
   DECLARE Humidity : ARRAY[1:3, 1:8] OF REAL

   Total <- 0
   FOR Bay <- 0 TO 17
       Total <- Total + Crates[Bay]
   NEXT Bay

   FOR Room <- 1 TO 3
       FOR Sensor <- 1 TO 8
           OUTPUT Humidity[Room, Sensor]
       NEXT Sensor
   NEXT Room
   ```

4. Increase `Top` to 3 and store `"K"` in `S[3]` **[1]**. Read and return `"K"` from `S[3]` and reduce `Top` to 2 **[1]**. **[2]**
5. Follow `3 → 1 → 4 → −1` **[1]**. Bypass index 1 with `Next[3] <- 4` **[1]**. Set `Next[1] <- 2` before setting `Free <- 1` **[1]**. `Start` stays at 3. **[3]**

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- [ ] I use a record for related mixed-type fields.
- [ ] I distinguish an array element from its index.
- [ ] I follow the stated lower and upper bounds.
- [ ] I swap complete associated records when sorting by one field.
- [ ] I stop a first-match search on a match and never search beyond the occupied range.
- [ ] I open, process and close text files correctly.
- [ ] I guard against an empty file before division.
- [ ] I distinguish LIFO from FIFO.
- [ ] I update pointers in the correct order when inserting/deleting.
- [ ] I describe array implementation without assuming a hidden pointer convention.

---

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

1. State suitable types for a product code, quantity and measured mass. **[3]**
2. State why a record is suitable for storing one student's ID, name and mark. **[2]**
3. Define an ADT. **[2]**
4. For each situation, select and justify one suitable ADT: undoing the most recent edit; processing print jobs in arrival order; inserting and deleting records without shifting every later record. **[3]**

**Total: 10 marks**

## Quick Check Answers

1. STRING, INTEGER and REAL. **[3]**
2. It groups related fields under one identifier **[1]** and allows the fields to have different data types **[1]**. **[2]**
3. A collection of data **[1]** together with a defined set of operations on the data **[1]**. **[2]**
4. Stack because the most recent action is removed first/LIFO **[1]**; queue because the earliest job is processed first/FIFO **[1]**; linked list because links can be changed without shifting every following record **[1]**. **[3]**

---

## 20-Mark Exam Practice

A clinic stores six appointments in an array of records. Each appointment has a unique code, patient name, duration in minutes and attended flag.

1. Define a suitable record type and declare `Appointment[1:6]`. **[5]**
2. A patient may have several appointments. Input a patient name and search the populated array in index order. Output every appointment code for that name where the patient did not attend. If there are no such appointments, output `"None missed"` once. Write pseudocode. **[6]**
3. A queue contains appointments front-to-rear as `[A1, A2, A3]`. Apply `ENQUEUE A4` and edit the stored code `A3` to `A3R`. State the queue immediately after the edit. Then apply `DEQUEUE` twice. State both returned codes in order and the final queue. **[4]**
4. Name the array and control values you would use to implement each of a stack, a queue and a linked list. For the queue, show how you distinguish empty from full. **[3]**
5. The clinic must reopen its appointments tomorrow. Explain why an array alone is insufficient and how a file solves this problem. **[2]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

1. Example:

   ```text
   TYPE AppointmentRecord
       DECLARE Code : STRING
       DECLARE PatientName : STRING
       DECLARE Duration : INTEGER
       DECLARE Attended : BOOLEAN
   ENDTYPE

   DECLARE Appointment : ARRAY[1:6] OF AppointmentRecord
   ```

   Count one mark for the type structure **[1]**, three for four correct fields, two for three or one for two **[3]**, and one for the array declaration **[1]**. **[5]**

2. Example:

   ```text
   DECLARE SearchName : STRING
   DECLARE Missed, Index : INTEGER
   INPUT SearchName
   Missed <- 0
   FOR Index <- 1 TO 6
       IF Appointment[Index].PatientName = SearchName AND
          Appointment[Index].Attended = FALSE THEN
           OUTPUT Appointment[Index].Code
           Missed <- Missed + 1
       ENDIF
   NEXT Index
   IF Missed = 0 THEN
       OUTPUT "None missed"
   ENDIF
   ```

   Input the name **[1]**. Visit all six records in order **[1]**. Match the name **[1]** and require non-attendance **[1]**. Output every qualifying code and no others **[1]**. Output the message exactly once when none qualify, including when the name matches only attended appointments **[1]**. A flag can replace the count. **[6]**

3. After enqueue and edit: `[A1, A2, A3R, A4]` **[1]**; first dequeue returns `A1` **[1]**; second returns `A2` **[1]**; final queue `[A3R, A4]` **[1]**. **[4]**
4. Stack with a data array and `TopPointer` **[1]**. Queue with a data array, `Front` and `Count` (empty at 0, full at capacity) **[1]**. Accept any equivalent way to locate both ends and distinguish empty from full, including a two-pointer design with a count. Linked list with an array of data and next pointers, a start pointer and a convention for null and free nodes **[1]**. **[3]**
5. The program’s in-memory array is lost when the program ends **[1]**. A saved file persists on secondary storage so records can be read into the next session **[1]**. **[2]**

---

## Final Revision Checklist

- [ ] I can select every required AS pseudocode data type.
- [ ] I can define and process records and arrays of records.
- [ ] I can process 1D and 2D arrays within their bounds.
- [ ] I can write linear-search and bubble-sort pseudocode.
- [ ] I can read, write and append text-file lines.
- [ ] I can trace stack, queue and linked-list operations.
- [ ] I can describe how arrays and pointers implement each ADT.
- [ ] I completed both practice sets before checking the answers.
