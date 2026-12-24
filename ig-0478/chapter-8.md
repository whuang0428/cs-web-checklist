# IGCSE 0478 Chapter 8: Programming

<div class="chapter-meta"><strong>IGCSE 0478 · Paper 2</strong><span>0478 · 2026–2028 · Version 6</span></div>

## Official Syllabus Checklist

Revise: data types and control structures; strings; arrays; subroutines; files and maintainable programs.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

> **Paper 2 focus:** choose suitable data, control structures, arrays, subroutines and file operations. Use pseudocode when requested; the final 15-mark scenario also permits program code. This chapter uses Python for the program-code route.

---

## Syllabus Map

| Objective | Where it is covered |
|---|---|
| Variables, constants and primitive data types | Data and Basic Statements |
| Input, output and assignment | Data and Basic Statements |
| Sequence, selection and iteration | Sequence, Selection and Iteration |
| Arithmetic, relational and logical operators | Operators and Library Routines |
| String handling | String Handling |
| Procedures, functions, parameters and scope | Procedures, Functions and Scope |
| One-dimensional and two-dimensional arrays | Arrays |
| File handling | File Handling |
| Maintainable programs | Maintainable Programs |
| Library routines: MOD, DIV, ROUND and RANDOM | Operators and Library Routines; Worked Example 1 — Menu, Validation and Function |

---

## Data and Basic Statements

### Variables and constants

Sources: [0478/22 · October/November 2023 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=5); [0478/22 · February/March 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=6); [0478/21 · October/November 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=5).


- A **variable** is a named storage location whose value can change.
- A **constant** is a named value that remains unchanged while the program runs.

```text
CONSTANT MaxStudents <- 30
DECLARE StudentCount : INTEGER
StudentCount <- 0
OUTPUT MaxStudents - StudentCount
```

Use a literal such as `30` for the value in a constant declaration. Start a pseudocode identifier with a capital letter, then use letters or digits. Avoid keywords and underscores. Names that differ only in case refer to the same identifier.

### Primitive data types

Sources: [0478/21 · May/June 2024 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=5); [0478/23 · May/June 2024 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=5); [0478/21 · October/November 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=4); [0478/22 · May/June 2023 · Q11(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=10); [0478/22 · February/March 2023 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=11).


| Type | Example | Suitable use |
|---|---|---|
| Integer | `-4`, `27` | counts, whole-number scores |
| Real | `3.75` | measurements, averages |
| Character | `'Y'` | one symbol |
| String | `"Aisha"` | names and text |
| Boolean | `TRUE`, `FALSE` | flags and conditions |

Do not store a phone number as an integer if it may begin with zero or contain formatting characters. A string is safer.

### Input, output and assignment

Sources: [0478/21 · May/June 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=7); [0478/21 · May/June 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=8); [0478/23 · May/June 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=7); [0478/23 · October/November 2023 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=4); [0478/22 · February/March 2023 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=7); [0478/23 · October/November 2025 · Q2](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_23.pdf#page=7).


```text
INPUT Width
Area <- Width * Width
OUTPUT "Area = ", Area
```

Assignment replaces the previous value of a variable. It is not the same as mathematical equality.

---

## Sequence, Selection and Iteration

Sources: [0478/22 · May/June 2023 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=6); [0478/22 · May/June 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=7); [0478/21 · May/June 2024 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=8); [0478/21 · May/June 2025 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_21.pdf#page=14); [0478/21 · May/June 2025 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_21.pdf#page=8); [0478/23 · May/June 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=7).


### Sequence

Statements run in order.

```text
INPUT Price
Discount <- Price * 0.10
FinalPrice <- Price - Discount
OUTPUT FinalPrice
```

### IF selection

```text
IF Temperature < 0
THEN
    OUTPUT "Freezing"
ELSE
    OUTPUT "Not freezing"
ENDIF
```

Nested selections may be used, but keep the indentation clear.
Questions may include statements nested up to three levels. Indent once for each
open block and close the blocks in reverse order.

```text
IF Mark >= 40
THEN
    IF Mark >= 70
    THEN
        Grade <- "Distinction"
    ELSE
        Grade <- "Pass"
    ENDIF
ELSE
    Grade <- "Retry"
ENDIF
```

### CASE selection

Use `CASE` when one expression is compared with several distinct choices.

```text
CASE OF MenuChoice
    1 : OUTPUT "Add"
    2 : OUTPUT "Search"
    3 : OUTPUT "Exit"
    OTHERWISE OUTPUT "Invalid"
ENDCASE
```

### Count-controlled loop

Use `FOR` when the number of repetitions is known.

```text
FOR Index <- 1 TO 10
    OUTPUT Index
NEXT Index
```

With the default step, equal bounds give one iteration and a start above the end gives none. `FOR Index <- 5 TO 1 STEP -2` visits 5, 3, 1.

### Pre-condition loop

A `WHILE` loop may run zero times because its condition is tested first. In this example `Payment` must be positive so that the balance falls.

```text
WHILE Balance > 0 DO
    Balance <- Balance - Payment
ENDWHILE
```

### Post-condition loop

A `REPEAT ... UNTIL` loop runs at least once because its condition is tested after the body.

```text
REPEAT
    INPUT Choice
UNTIL Choice >= 1 AND Choice <= 3
```

---

## Operators and Library Routines

### Arithmetic operators

Sources: [0478/21 · October/November 2025 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=14); [0478/21 · October/November 2025 · Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=15); [0478/21 · October/November 2025 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=17); [0478/21 · May/June 2025 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_21.pdf#page=10); [0478/21 · May/June 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=6); [0478/23 · May/June 2023 · Q2](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=4).


| Operator | Meaning | Example result |
|---|---|---|
| `+` | addition | `7 + 2 = 9` |
| `-` | subtraction | `7 - 2 = 5` |
| `*` | multiplication | `7 * 2 = 14` |
| `/` | real division | `7 / 2 = 3.5` |
| `^` | exponent | `3 ^ 2 = 9` |
| `DIV(Value1, Value2)` | integer quotient | `DIV(7, 2) = 3` |
| `MOD(Value1, Value2)` | remainder | `MOD(7, 2) = 1` |

### Relational and logical operators

Sources: [0478/22 · May/June 2023 · Q7(a), Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=6); [0478/22 · May/June 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=7); [0478/22 · February/March 2023 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=7); [0478/22 · May/June 2024 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=6); [0478/21 · October/November 2024 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=10); [0478/22 · May/June 2024 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=8).


- relational: `=`, `<`, `<=`, `>`, `>=`, `<>`
- logical: `AND`, `OR`, `NOT`

```text
IF Age >= 12 AND Age <= 17
THEN
    OUTPUT "Teen ticket"
ENDIF
```

`AND` requires both conditions to be true. `OR` requires at least one. `NOT` reverses a Boolean value.

### ROUND and RANDOM

Sources: [0478/21 · May/June 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=6); [0478/23 · May/June 2023 · Q2](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=4); [0478/21 · May/June 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=7); [0478/22 · May/June 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=7); [0478/22 · February/March 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=11).


- `ROUND(Number, Places)` rounds a value to a stated number of decimal places.
- `RANDOM()` returns a pseudo-random real number between `0` and `1` inclusive.

```text
IF Count > 0
THEN
    Average <- ROUND(Total / Count, 2)
ENDIF

RandomValue <- RANDOM()
DiceValue <- 1
IF RandomValue >= 1 / 6
THEN
    DiceValue <- 2
ENDIF
IF RandomValue >= 2 / 6
THEN
    DiceValue <- 3
ENDIF
IF RandomValue >= 3 / 6
THEN
    DiceValue <- 4
ENDIF
IF RandomValue >= 4 / 6
THEN
    DiceValue <- 5
ENDIF
IF RandomValue >= 5 / 6
THEN
    DiceValue <- 6
ENDIF
```

The second example divides the `0` to `1` range into six equal intervals, so `DiceValue` is always from `1` to `6`. Do not confuse IGCSE `RANDOM()` with the 9618 routine `RAND(x)`, which has a different name and range.

---

## String Handling

Sources: [0478/22 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=10); [0478/22 · May/June 2025 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=9); [0478/22 · October/November 2024 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=9); [0478/21 · May/June 2025 · Q4(a), Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_21.pdf#page=9); [0478/23 · May/June 2025 · Q4(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=11).


Common string operations include:

| Operation | Example purpose |
|---|---|
| Length | find the number of characters |
| Substring | extract part of a string |
| Upper case | convert letters to upper case |
| Lower case | convert letters to lower case |

```text
CodeLength <- LENGTH(Code)
Prefix <- SUBSTRING(Code, 1, 2)
UpperCode <- UCASE(Code)
LowerName <- LCASE(Name)
```

Questions may number the first character as position 0 or position 1. Use the convention stated in the question and do not mix conventions.

Example: if the first character is position 1, then:

```text
Code <- "AB407"
Prefix <- SUBSTRING(Code, 1, 2)
```

gives `"AB"`.

---

## Procedures, Functions and Scope

### Procedure

Sources: [0478/23 · May/June 2025 · Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=9); [0478/23 · May/June 2025 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=10); [0478/21 · May/June 2024 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=4); [0478/21 · May/June 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=5); [0478/22 · October/November 2023 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=7); [0478/22 · October/November 2025 · Q2(b)(i), Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=8); [0478/21 · October/November 2025 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=17).


A procedure performs a task and does not return a value directly.

```text
PROCEDURE DisplayResult(Name : STRING, Score : INTEGER)
    OUTPUT Name, " scored ", Score
ENDPROCEDURE
```

Call:

```text
CALL DisplayResult("Mina", 72)
```

### Function

Sources: [0478/22 · February/March 2023 · Q10(b), Q10(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=11); [0478/21 · May/June 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=4); [0478/21 · May/June 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=5); [0478/21 · May/June 2025 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_21.pdf#page=13); [0478/23 · May/June 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=4).


A function returns one value.

```text
FUNCTION IsValidMark(Mark : INTEGER) RETURNS BOOLEAN
    RETURN Mark >= 0 AND Mark <= 100
ENDFUNCTION
```

Call:

```text
Valid <- IsValidMark(InputMark)
```

### Parameters

Sources: [0478/23 · May/June 2025 · Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=9); [0478/23 · May/June 2025 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=10); [0478/22 · October/November 2023 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=7); [0478/21 · May/June 2024 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=4); [0478/22 · February/March 2023 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=11); [0478/23 · May/June 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=4).


Parameters carry values into a procedure or function. Use their order and data types consistently. Paper 2 tasks may use up to three parameters. Put definitions before the main program. For a procedure without parameters, use `PROCEDURE ShowMenu` and `CALL ShowMenu`. For a function without parameters, give the return type, for example `FUNCTION ReadChoice RETURNS INTEGER`. Use its result in an expression such as `Choice <- ReadChoice()`.

### Local and global variables

Sources: [0478/23 · May/June 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=10); [0478/23 · October/November 2023 · Q7](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=9); [0478/21 · May/June 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=4).


- a **local variable** is declared in a subroutine and can be accessed only within that subroutine
- a **global variable** can be accessed throughout the program unless a local declaration hides its name

When a local variable has the same name as a global variable, the local name takes priority inside that subroutine. This is called **shadowing**. Assigning to the local variable leaves the global value unchanged.

Prefer local variables unless several subroutines genuinely need shared state. For example, a function can read a global array of scores and use a local `Total`. Initialise `Total` each time so a second call starts a fresh sum.

---

## Arrays

Sources: [0478/23 · May/June 2024 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=6); [0478/23 · May/June 2024 · Q4(b), Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=7); [0478/22 · October/November 2025 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=7); [0478/22 · October/November 2025 · Q2(b)(i), Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=8); [0478/22 · October/November 2025 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=9); [0478/22 · October/November 2023 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=4); [0478/22 · October/November 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=5); [0478/22 · October/November 2025 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=13); [0478/22 · May/June 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=7).


An array stores multiple values of the same type under one identifier. Use one when you need to revisit individual values by position. If only the sum is needed, a running total and the current value may be enough.

### One-dimensional array

```text
DECLARE Scores : ARRAY[1:5] OF INTEGER

FOR Index <- 1 TO 5
    INPUT Scores[Index]
NEXT Index
```

The index may begin at 0 or 1. Follow the declaration given.

### Two-dimensional array

A two-dimensional array uses a row index and a column index.

```text
DECLARE Rainfall : ARRAY[1:4, 1:7] OF REAL

FOR Week <- 1 TO 4
    FOR Day <- 1 TO 7
        INPUT Rainfall[Week, Day]
    NEXT Day
NEXT Week
```

Nested loops are normally required to process every cell. The inner loop completes all columns for one row before the outer loop advances.

### Variable indexes

```text
Highest <- Scores[1]
HighestIndex <- 1

FOR Index <- 2 TO 5
    IF Scores[Index] > Highest
    THEN
        Highest <- Scores[Index]
        HighestIndex <- Index
    ENDIF
NEXT Index
```

Here, `Index` is a variable index. `HighestIndex` preserves the position of the best value.

---

## File Handling

Sources: [0478/22 · October/November 2024 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=9); [0478/21 · October/November 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=8); [0478/21 · October/November 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=9); [0478/23 · October/November 2023 · Q3(a), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=4); [0478/21 · May/June 2024 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=11); [0478/23 · October/November 2025 · Q9(a), Q9(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_23.pdf#page=15).


Files preserve data after a program stops.

Opening and closing control access to the file. Reading and writing may handle either a single data item or a complete line of text. Keep the intended record layout clear: a single numeric item can be read into a numeric variable, while a complete text line may include spaces and is read into a string.

### Read and write single items

```text
OPENFILE "score.txt" FOR READ
READFILE "score.txt", Score
CLOSEFILE "score.txt"

OPENFILE "result.txt" FOR WRITE
WRITEFILE "result.txt", Score
CLOSEFILE "result.txt"
```

Here one file item is transferred to or from one variable.

### Write lines

```text
OPENFILE "results.txt" FOR WRITE
WRITEFILE "results.txt", StudentName
WRITEFILE "results.txt", Score
CLOSEFILE "results.txt"
```

Each `WRITEFILE` statement writes the supplied item as one line in this layout. A program can instead write a complete prepared string, such as `SummaryLine`, as one line of text.

### Read lines until end of file

Sources: [0478/21 · May/June 2024 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=11); [0478/21 · October/November 2025 · Q9](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=17).

**Supplementary programming technique:** the current 0478 pseudocode reference specifies opening, reading, writing and closing files; it does not list `EOF()` as a required routine. Use the file operations stated in the question. These related questions support file reading; neither assesses the EOF-controlled loop below.


```text
OPENFILE "results.txt" FOR READ

WHILE NOT EOF("results.txt") DO
    READFILE "results.txt", DataLine
    OUTPUT DataLine
ENDWHILE

CLOSEFILE "results.txt"
```

Always:

1. open the file in the correct mode
2. read or write using the same file identifier
3. stop at end of file when reading an unknown number of records
4. close the file

In this pseudocode, opening an existing file for WRITE replaces its contents. Use the mode stated in the question.

### File-operation check

1. The file `names.txt` contains exactly four lines. Each is a full name or an empty string. Write pseudocode to copy only the non-empty lines to `copy.txt` in their original order. Preserve spaces in names such as `Sam Li`. Close both files. **[3]**
2. The single integer in `count.txt` is the number of tickets already sold. One more ticket has just been sold. Write pseudocode to read the count, update it and save the new integer in `saved-count.txt`. Close both files. **[3]**

#### File-operation check answers

1. Open both files in the correct modes and close both **[1]**. Read exactly four complete lines, including any spaces **[1]**. Write only non-empty lines, one per output line in input order **[1]**. **[3]**

   ```text
   DECLARE FullName : STRING
   DECLARE Index : INTEGER
   OPENFILE "names.txt" FOR READ
   OPENFILE "copy.txt" FOR WRITE
   FOR Index <- 1 TO 4
       READFILE "names.txt", FullName
       IF FullName <> ""
       THEN
           WRITEFILE "copy.txt", FullName
       ENDIF
   NEXT Index
   CLOSEFILE "names.txt"
   CLOSEFILE "copy.txt"
   ```

2. Read the single integer in read mode and close the input **[1]**. Increment the count once **[1]**. Write the updated count in write mode and close the output **[1]**. **[3]**

   ```text
   DECLARE Count : INTEGER
   OPENFILE "count.txt" FOR READ
   READFILE "count.txt", Count
   CLOSEFILE "count.txt"
   Count <- Count + 1
   OPENFILE "saved-count.txt" FOR WRITE
   WRITEFILE "saved-count.txt", Count
   CLOSEFILE "saved-count.txt"
   ```

---

## Maintainable Programs

Sources: [0478/21 · May/June 2023 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=8); [0478/21 · May/June 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=5); [0478/22 · October/November 2023 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=5); [0478/22 · February/March 2024 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_22.pdf#page=12); [0478/22 · May/June 2023 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=6).


A maintainable program is easier to understand, test and change.

Use:

- meaningful identifiers such as `TotalPrice`, not `x`
- consistent indentation
- short procedures and functions with one purpose
- comments that explain non-obvious intent
- named constants for fixed values
- local variables where practical

Avoid comments that merely repeat an instruction.

```text
// Apply loyalty reduction after all item prices have been totalled
FinalCost <- TotalCost * LoyaltyRate
```

This comment adds useful context.

---

## Worked Example 1 — Menu, Validation and Function

A program repeatedly displays three menu options. It must reject other choices and use a function to calculate the area of a rectangle.

```text
FUNCTION RectangleArea(Width : REAL, Height : REAL) RETURNS REAL
    RETURN Width * Height
ENDFUNCTION

PROCEDURE DisplayArea
    DECLARE Width : REAL
    DECLARE Height : REAL
    REPEAT
        INPUT Width
    UNTIL Width > 0
    REPEAT
        INPUT Height
    UNTIL Height > 0
    OUTPUT ROUND(RectangleArea(Width, Height), 2)
ENDPROCEDURE

DECLARE Choice : INTEGER
REPEAT
    OUTPUT "1 Area"
    OUTPUT "2 Help"
    OUTPUT "3 Exit"
    INPUT Choice

    CASE OF Choice
        1 :
            CALL DisplayArea
        2 :
            OUTPUT "Enter positive dimensions"
        3 :
            OUTPUT "Goodbye"
        OTHERWISE
            OUTPUT "Invalid choice"
    ENDCASE
UNTIL Choice = 3
```

Why it is robust:

- the menu is post-condition controlled, so it appears at least once
- `DisplayArea` validates its local width and height before calling `RectangleArea`
- `CASE` matches one variable against several choices
- calculation is isolated in a reusable function

---

## Worked Example 2 — Two-Dimensional Array

`Sales[1:3, 1:4]` stores four weekly sales totals for three stores. Find each store total and the largest single value.

```text
Largest <- Sales[1, 1]

FOR Store <- 1 TO 3
    StoreTotal <- 0

    FOR Week <- 1 TO 4
        StoreTotal <- StoreTotal + Sales[Store, Week]

        IF Sales[Store, Week] > Largest
        THEN
            Largest <- Sales[Store, Week]
        ENDIF
    NEXT Week

    OUTPUT "Store ", Store, StoreTotal
NEXT Store

OUTPUT "Largest weekly value ", Largest
```

`StoreTotal` is reset inside the outer loop because each store needs a separate total. `Largest` is initialised once because it covers the whole array.

---

## Worked Example 3 — Read a File with a Procedure

The file `temperatures.txt` contains one real temperature per line. Display each temperature with the word `"Cold"` if it is below 10.

```text
PROCEDURE DisplayTemperature(Value : REAL)
    IF Value < 10
    THEN
        OUTPUT Value, " Cold"
    ELSE
        OUTPUT Value
    ENDIF
ENDPROCEDURE

OPENFILE "temperatures.txt" FOR READ

WHILE NOT EOF("temperatures.txt") DO
    READFILE "temperatures.txt", Temperature
    CALL DisplayTemperature(Temperature)
ENDWHILE

CLOSEFILE "temperatures.txt"
```

The file loop handles an unknown number of lines. The procedure separates display logic from file access.

---

## Python Programming Route

Write the algorithm in pseudocode first, then implement it in Python 3. Save each complete block below in its own `.py` file and run it. The assertions check the stated outcomes. For Paper 2, Python is an option for the final 15-mark scenario; use the notation requested in other questions.

| Cambridge pseudocode | Python | Point to check |
|---|---|---|
| `INPUT Value` | `value = input()` | `input()` returns a string; convert before arithmetic |
| `DIV`, `MOD`, `^` | `//`, `%`, `**` | use integer operands for integer division/remainder |
| `AND`, `OR`, `NOT` | `and`, `or`, `not` | Boolean values are `True` and `False` |
| `FOR Index <- 1 TO 5` | `for index in range(5):` | Python indexes here are 0–4; the stop is excluded |
| `SUBSTRING(Code, 2, 3)` | `code[1:4]` | IGCSE start position 2 becomes Python index 1 |
| `LENGTH(Code)` | `len(code)` | Python also permits `len(list)`; Cambridge `LENGTH` is for strings |
| `LCASE(Code)`, `UCASE(Code)` | `code.lower()`, `code.upper()` | the methods return a new string |
| function / procedure | `def`, with / without a result | use `return` for a result; keep names and indentation clear |

### Python Example 1 — Input, Validation and a Menu

This menu repeats until `Q`. Each accepted `A` operation records one integer mark from 0 to 100. The post-condition input loop is written as `while True` with `break` after validation. The two input/output parameters make the same program testable without typing every value again.

```python
def read_mark(read, write):
    while True:
        try:
            mark = int(read("Mark (0–100): "))
            if 0 <= mark <= 100:
                return mark
        except ValueError:
            pass
        write("Invalid mark")


def run_menu(read=input, write=print):
    total = 0
    count = 0
    while True:
        choice = read("A: add mark; Q: quit: ").upper()
        if choice == "Q":
            break
        if choice == "A":
            mark = read_mark(read, write)
            total += mark
            count += 1
            write("Pass" if mark >= 40 else "Fail")
        else:
            write("Unknown option")
    write(total / count if count > 0 else "No marks")
    return count, total


if __name__ == "__main__":
    from sys import argv
    if "--interactive" in argv:
        run_menu()
    else:
        entries = iter("X a bad -1 101 0 A 40 A 100 Q".split())
        output = []
        assert run_menu(lambda prompt: next(entries), output.append) == (3, 140)
        assert output == ["Unknown option", "Invalid mark", "Invalid mark",
                          "Invalid mark", "Fail", "Pass", "Pass", 140 / 3]
        output = []
        assert run_menu(lambda prompt: "Q", output.append) == (0, 0)
        assert output == ["No marks"]
        print("Menu tests passed")
```

Run with `python example.py --interactive` to enter your own data. `try/except` handles a conversion failure; the range check handles a converted integer outside the permitted interval.

### Python Example 2 — Arrays, Search and Sort

Use a list to implement the one-dimensional array. A list of separate row lists represents the two-dimensional array. Do not initialise a matrix with `[[0] * 3] * 4`: its rows refer to the same list.

```python
def linear_search(values, target):
    for index in range(len(values)):
        if values[index] == target:
            return index
    return -1


def bubble_sort(values):
    high = len(values) - 1
    swapped = True
    while high > 0 and swapped:
        swapped = False
        for index in range(high):
            if values[index] > values[index + 1]:
                temporary = values[index]
                values[index] = values[index + 1]
                values[index + 1] = temporary
                swapped = True
        high -= 1


def row_totals(matrix):
    totals = []
    for row in matrix:
        total = 0
        for value in row:
            total += value
        totals.append(total)
    return totals


if __name__ == "__main__":
    for original, expected in [([], []), ([4], [4]), ([2, 1], [1, 2]),
                               ([3, -1, 3, 0], [-1, 0, 3, 3])]:
        values = original.copy()
        bubble_sort(values)
        assert values == expected
    assert linear_search([7, 2, 7], 7) == 0
    assert linear_search([2, 7], 7) == 1
    assert linear_search([7, 2], 8) == -1
    assert linear_search([], 7) == -1
    assert row_totals([[2, 0, 4], [1, 3, 5]]) == [6, 9]
    assert row_totals([]) == []
    print("Array tests passed")
```

### Python Example 3 — File Processing

The input contains one integer mark per line. Count rejected lines, copy valid marks to a new file and return their count and average. Use a different output path: opening a file in `w` mode replaces its previous contents. `with` closes a file when its block finishes, including when an exception is raised.

```python
def summarise_marks(source_path, destination_path):
    count = 0
    total = 0
    rejected = 0
    with open(source_path, "r", encoding="utf-8") as source:
        with open(destination_path, "w", encoding="utf-8") as destination:
            for line in source:
                try:
                    mark = int(line.strip())
                    if not 0 <= mark <= 100:
                        raise ValueError("out of range")
                except ValueError:
                    rejected += 1
                    continue
                destination.write(str(mark) + "\n")
                total += mark
                count += 1
    average = total / count if count > 0 else None
    return count, average, rejected


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as directory:
        source = Path(directory) / "marks.txt"
        destination = Path(directory) / "accepted.txt"
        source.write_text("0\nwrong\n-1\n101\n100\n\n", encoding="utf-8")
        assert summarise_marks(source, destination) == (2, 50.0, 4)
        assert destination.read_text(encoding="utf-8") == "0\n100\n"
        source.write_text("", encoding="utf-8")
        assert summarise_marks(source, destination) == (0, None, 0)
        assert destination.read_text(encoding="utf-8") == ""
    print("File tests passed")
```

### Python Transfer Drill

1. Adapt Example 1 to accept 1–50 and pass marks of 25 or more. Update the prompt and replace the first automated test with inputs covering both endpoints, adjacent invalid values and both sides of the pass threshold. Run both tests. Show the assertions and the results, including what happens for 24, 25 and an immediate quit. **[4]**
2. Write a function that returns the index of the row with the greatest total, retaining the first row on a tie and returning `-1` for an empty matrix. **[4]**
3. Adapt the file program to append a single summary line to a separate log, including `No marks` for an empty input. Explain why the log must use append mode. **[4]**

**Total: 12 marks**

#### Python Transfer Drill Answers

1. Set the prompt to `"Mark (1–50): "` and validate with `1 <= mark <= 50` **[1]**. Use `mark >= 25` **[1]**. The replacement automated test must show that 1 and 50 are accepted and that 0 and 51 are rejected and retried **[1]**. Show both tests passing, with 24 producing `Fail`, 25 producing `Pass` and the separate immediate quit producing `No marks` **[1]**. **[4]**

   In the non-interactive branch, replace the first test from `entries =` through its two assertions with the following lines, keeping the surrounding indentation. Leave the separate quit-only test in place. The final two input values, 24 and 25, check the pass threshold. A successful run prints `Menu tests passed`.

   ```text
   entries = iter("A 0 1 A 51 50 A 24 A 25 Q".split())
   output = []
   assert run_menu(lambda prompt: next(entries), output.append) == (4, 100)
   assert output == ["Invalid mark", "Fail", "Invalid mark", "Pass",
                     "Fail", "Pass", 25.0]
   ```

2. Return `-1` for an empty matrix **[1]**. Compute every row total **[1]**. Find the greatest total even when all totals are negative **[1]**. Return its lowest row index on a tie **[1]**. A forward scan can update on `>` after the first row. A reverse scan can update on `>=` so an earlier row replaces a later one on a tie.

```python
def greatest_row(matrix):
    best_index = -1
    best_total = 0
    for index in range(len(matrix)):
        total = 0
        for value in matrix[index]:
            total += value
        if best_index == -1 or total > best_total:
            best_index = index
            best_total = total
    return best_index


if __name__ == "__main__":
    assert greatest_row([]) == -1
    assert greatest_row([[-4, -2], [-1, -3], [-2, -2]]) == 1
    assert greatest_row([[2], [2]]) == 0
    assert greatest_row([[7, 0], [4, 4]]) == 1
```

3. Open the separate log with `with open(log_path, "a", encoding="utf-8") as log:` **[1]**; select the average or `No marks` according to the count **[1]**; write the result plus `"\n"` and close via `with` **[1]**. Append preserves previous summaries; write mode would replace them **[1]**. The log must differ from both the input and accepted-mark output paths.

## Targeted Syllabus Drill

1. Write an `IF` statement to display whether an integer `Zone` is from 4 to 6 inclusive. Write a `CASE` statement that maps zones 4, 5 and 6 to `"North"`, `"East"` and `"West"` respectively, and rejects other inputs. **[4]**
2. Use a count-controlled loop to output 6, 4 and 2 in that order. Write two more loops, one pre-condition and one post-condition, each reading integer values of `Size` until an even value from 4 to 12 inclusive is entered. **[6]**
3. For `Code <- "Ab407"`, counting from position 1, write statements that obtain its length, extract three characters from position 2, convert it to upper case and convert it to lower case. **[4]**
4. State the results of `DIV(17, 5)`, `MOD(17, 5)` and `ROUND(7 / 3, 2)`, then use `RANDOM()` to generate a real delay from 3 to 9 seconds inclusive. **[4]**
5. Distinguish a procedure from a function, explain the purpose of a parameter, and distinguish local from global scope. **[4]**
6. A parcel scale reports an integer `Mass`. Only readings from 1 to 25 inclusive are accepted. Write pseudocode to update `TotalMass` and `AcceptedCount` for this reading. Leave both unchanged for a rejected reading. Assume both are initialised. **[2]**
7. A coach must keep six integer scores for later retrieval by position, starting at position 0. Choose and declare a suitable structure called `Scores`. Explain why one running total would be insufficient. Input every score using a variable index. Add one to each score that is at least 40 but below 50, leaving the other scores unchanged. **[4]**

8. Write pseudocode to process three integer readings. Declare the variables and a constant for the maximum reading of 50. Use a loop with a nested selection. If a reading is negative or above the maximum, output `"Invalid"`. Otherwise, if it is not zero, output its square. Give the output for `−1, 0, 50`. Use `OR` and `NOT`. **[8]**
9. A club has 12 places. The global integer `Booked` starts at 8. Write the following pseudocode using meaningful identifiers and a comment explaining why the limit is checked.
   - Define a function `Fits` with three integer parameters (current bookings, requested places and capacity). Return true only for a positive request that fits.
   - Define a procedure `Reserve` with no parameters. Input a local request, use `Fits` and update `Booked` only if the request fits.
   - Define a parameterless function `SpacesLeft` that returns the number of free places. Call `Reserve` twice, then output the result of `SpacesLeft`. For requests of 3 then 2, state `Booked` after each call and explain why the main program cannot read the local request. **[8]**

10. Trace this program. Give the outputs in order and explain the effect of the local declaration. **[3]**

    ```text
    DECLARE Stock : INTEGER
    PROCEDURE Preview
        DECLARE Stock : INTEGER
        Stock <- 6
        OUTPUT Stock
    ENDPROCEDURE
    Stock <- 15
    CALL Preview
    OUTPUT Stock
    ```

11. An integer `Count` holds 23 and `Ready` is Boolean. For each faulty statement below, explain the error and correct it to meet the requirement. **[4]**
    - Store a comparison result using `Count <- Count > 20`.
    - Count complete packs of five and leftovers using `DIV(Count, 5.5)` and `MOD(Count, 5.5)`.
    - Test for a positive count divisible by five using `Ready <- Count AND MOD(Count, 5) = 0`.
    - Triple the sum of Count and two using `Count <- Count + 2 * 3`.
12. Give the sequence of values taken by `I` inside each loop body. Use `none` if the loop body never runs. **[3]**
    - `FOR I <- 4 TO 4`
    - `FOR I <- 7 TO 2`
    - `FOR I <- 8 TO 1 STEP -3`

**Total: 54 marks**

### Targeted Syllabus Drill Answers

1. Test both limits and display the appropriate message **[2]**. Handle all three distinct choices and the default branch **[2]**.

   ```text
   IF Zone >= 4 AND Zone <= 6
   THEN
       OUTPUT "Valid"
   ELSE
       OUTPUT "Invalid"
   ENDIF

   CASE OF Zone
       4 : OUTPUT "North"
       5 : OUTPUT "East"
       6 : OUTPUT "West"
       OTHERWISE OUTPUT "Invalid"
   ENDCASE
   ```

2. Use a count-controlled loop to generate the output **[1]** and display exactly 6, 4, 2 in order **[1]**. Counting `I` from 1 to 3 and using `OUTPUT 8 - 2 * I` works. So does counting down from 6 to 2 in steps of 1 and outputting only even values. For `WHILE`, ensure an initial read and a new read on each retry **[1]** and stop at the first in-range even integer **[1]**. Accept either a first input before the loop or an invalid initial value such as `Size <- 0` with all input inside the loop. For `REPEAT`, input inside the loop **[1]** and stop at the first in-range even integer **[1]**. These are three separate fragments.

   ```text
   FOR Value <- 6 TO 2 STEP -2
       OUTPUT Value
   NEXT Value

   INPUT Size
   WHILE Size < 4 OR Size > 12 OR MOD(Size, 2) <> 0 DO
       INPUT Size
   ENDWHILE

   REPEAT
       INPUT Size
   UNTIL Size >= 4 AND Size <= 12 AND MOD(Size, 2) = 0
   ```

3. `LENGTH(Code)`; `SUBSTRING(Code, 2, 3)`; `UCASE(Code)`; `LCASE(Code)`. One mark for each correct operation and arguments. **[4]**
4. The results are `3`, `2` and `2.33`. Use `Delay <- 3 + 6 * RANDOM()` to scale the range from 0–1 to 0–6 and shift it to 3–9. One mark for each result and one for the complete delay expression. **[4]**
5. A procedure performs a task without directly returning a value **[1]**; a function returns one value **[1]**; a parameter passes a value into a subroutine **[1]**; local scope is restricted to its subroutine while global scope is accessible more widely **[1]**. **[4]**
6. Add the mass to the total only for accepted readings **[1]** and count only accepted readings **[1]**. **[2]**

   ```text
   IF Mass >= 1 AND Mass <= 25
   THEN
       TotalMass <- TotalMass + Mass
       AcceptedCount <- AcceptedCount + 1
   ENDIF
   ```

7. Choose a one-dimensional array because a total loses the individual scores and their positions **[1]**. Declare six integer elements with indices 0–5 **[1]**. Input all six with a variable index **[1]**. Increment just the scores in the stated range **[1]**. **[4]**

   ```text
   DECLARE Scores : ARRAY[0:5] OF INTEGER
   FOR Index <- 0 TO 5
       INPUT Scores[Index]
       IF Scores[Index] >= 40 AND Scores[Index] < 50
       THEN
           Scores[Index] <- Scores[Index] + 1
       ENDIF
   NEXT Index
   ```

8. Declare and use the constant **[1]** and integer variables **[1]**. Loop and input three times **[1]**. Reject either invalid range with `OR` **[1]**. Nest the non-zero test using `NOT` **[1]**. Square the accepted non-zero value **[1]**. The output is `Invalid`, then `2500` **[1]**, with no output for zero **[1]**.

   ```text
   CONSTANT Maximum <- 50
   DECLARE Reading : INTEGER
   DECLARE Index : INTEGER
   FOR Index <- 1 TO 3
       INPUT Reading
       IF Reading < 0 OR Reading > Maximum
       THEN
           OUTPUT "Invalid"
       ELSE
           IF NOT (Reading = 0)
           THEN
               OUTPUT Reading ^ 2
           ENDIF
       ENDIF
   NEXT Index
   ```

9. Define a typed three-parameter function **[1]** with both tests **[1]**. Define a parameterless procedure with local input **[1]**. Use the function result to guard the global update **[1]**. Initialise and call `Reserve` twice. The global value becomes 11, then stays 11 **[1]**. Define and use `SpacesLeft` to output 1 **[1]**. The local request belongs only to that procedure call **[1]**. Use descriptive names and a comment giving the reason for the check **[1]**.

   ```text
   DECLARE Booked : INTEGER
   CONSTANT Capacity <- 12

   FUNCTION Fits(Current : INTEGER, Needed : INTEGER, Limit : INTEGER) RETURNS BOOLEAN
       RETURN Needed > 0 AND Current + Needed <= Limit
   ENDFUNCTION

   PROCEDURE Reserve
       DECLARE Request : INTEGER
       INPUT Request
       // Prevent a request from overbooking the club.
       IF Fits(Booked, Request, Capacity)
       THEN
           Booked <- Booked + Request
       ENDIF
   ENDPROCEDURE

   FUNCTION SpacesLeft RETURNS INTEGER
       RETURN Capacity - Booked
   ENDFUNCTION

   Booked <- 8
   CALL Reserve
   CALL Reserve
   OUTPUT SpacesLeft()
   ```

10. The procedure prints 6 **[1]**. The main program prints 15 **[1]**. Inside `Preview`, the declaration makes `Stock` local, so the assignment cannot change the global `Stock` **[1]**. **[3]**
11. Give one mark per correct explanation and repair. **[4]**
    - The comparison produces a Boolean. Use `Ready <- Count > 20`.
    - Both arguments must be integers. Use `DIV(Count, 5)` and `MOD(Count, 5)`, giving 4 packs and 3 left over.
    - Both inputs to `AND` must be Boolean. Use `Ready <- (Count > 0) AND (MOD(Count, 5) = 0)`.
    - Multiplication would occur first. Use `Count <- (Count + 2) * 3` to get 75.
12. Equal bounds give `4` once **[1]**. The default positive step gives `none` for 7 to 2 **[1]**. Stepping down by three gives `8, 5, 2` **[1]**. **[3]**

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- [ ] I choose a data type based on how data is used, not how it looks.
- [ ] I use assignment and equality in the correct contexts.
- [ ] I choose `FOR`, `WHILE` or `REPEAT` deliberately.
- [ ] I write the valid stopping condition after `UNTIL`.
- [ ] I use brackets so mixed logical conditions are unambiguous.
- [ ] I follow the stated string and array indexing convention.
- [ ] I reset a subtotal at the correct loop level.
- [ ] I distinguish a procedure from a value-returning function.
- [ ] I distinguish local from global scope.
- [ ] I open and close files and test for end of file.

---

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

1. State a suitable data type for each value: number of students, average height, one menu letter and a login flag. **[4]**
2. For `Code <- "AB219"`, state the results of `LENGTH(Code)` and `SUBSTRING(Code, 2, 3)` when the first character is position 1. **[2]**
3. Calculate `DIV(46, 7)` and `MOD(46, 7)`. **[2]**
4. State one benefit of a local variable and one benefit of using a function. **[2]**

**Total: 10 marks**

## Quick Check Answers

1. Integer; real; character; Boolean. **[4]**
2. `5`; `"B21"`. **[2]**
3. `DIV(46, 7) = 6` and `MOD(46, 7) = 4`. **[2]**
4. A local variable reduces unintended access/change outside its subroutine; a function packages reusable logic and returns a value. **[2]**

---

## 20-Mark Exam Practice

A wildlife station stores the number of birds seen at four sites on seven days in `Birds[1:4, 1:7]`. Input values are integers. A valid daily count is from 0 to 500 inclusive.

1. Declare the two-dimensional integer array. **[2]**
2. Write pseudocode to input and validate every count. Use nested loops, one for sites and one for days. Repeat each invalid entry until it is valid. **[5]**
3. Write a function `SiteTotal` that receives a site number and returns the total for its seven days. **[4]**
4. Use the function to output the total for each of the four sites. **[3]**
5. Output the site number with the highest total. If totals are equal, keep the first site. **[4]**
6. State two ways to make the program maintainable. **[2]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

1.

   ```text
   DECLARE Birds : ARRAY[1:4, 1:7] OF INTEGER
   ```

   Correct dimensions **[1]** and type **[1]**. **[2]**

2.

   ```text
   FOR Site <- 1 TO 4
       FOR Day <- 1 TO 7
           REPEAT
               INPUT Birds[Site, Day]
           UNTIL Birds[Site, Day] >= 0 AND Birds[Site, Day] <= 500
       NEXT Day
   NEXT Site
   ```

   Loop over one dimension **[1]** and nest a loop over the other to cover all 28 positions **[1]**. Either dimension can come first. Read into `Birds[Site, Day]` **[1]**. Check both inclusive limits **[1]** and repeat the same entry until valid **[1]**. **[5]**

3.

   ```text
   FUNCTION SiteTotal(SiteNumber : INTEGER) RETURNS INTEGER
       Total <- 0
       FOR Day <- 1 TO 7
           Total <- Total + Birds[SiteNumber, Day]
       NEXT Day
       RETURN Total
   ENDFUNCTION
   ```

   Function header/parameter **[1]**; initialise total **[1]**; correct traversal and accumulation **[1]**; return value **[1]**. **[4]**

4.

   ```text
   FOR Site <- 1 TO 4
       CurrentTotal <- SiteTotal(Site)
       OUTPUT Site, CurrentTotal
   NEXT Site
   ```

   Correct loop **[1]**; function call with site argument **[1]**; both outputs **[1]**. **[3]**

5.

   ```text
   HighestSite <- 1
   HighestTotal <- SiteTotal(1)

   FOR Site <- 2 TO 4
       CurrentTotal <- SiteTotal(Site)
       IF CurrentTotal > HighestTotal
       THEN
           HighestTotal <- CurrentTotal
           HighestSite <- Site
       ENDIF
   NEXT Site

   OUTPUT HighestSite
   ```

   Use a safe initial maximum **[1]**. Cover all four sites **[1]**. Track the maximum and keep the lowest site number on a tie **[1]**. Output that site number **[1]**. **[4]** Accept starting from site 1 and scanning sites 2–4, or starting with `HighestTotal <- -1` and scanning sites 1–4 because every total is non-negative. A reverse scan from 4 to 1 with the same initial value and `>=` also retains the lowest number on a tie.

6. Any two: meaningful identifiers, consistent indentation, useful comments, named constants, small procedures/functions, appropriate local variables. **[2]**

---

## Final Revision Checklist

- [ ] I can select and justify primitive data types.
- [ ] I can write sequence, `IF`, `CASE` and all three loop types.
- [ ] I can apply arithmetic, relational and logical operators.
- [ ] I can handle strings using length, substring and case conversion.
- [ ] I can write procedures and functions with up to three parameters.
- [ ] I can reason about local and global scope.
- [ ] I can process one-dimensional and two-dimensional arrays.
- [ ] I can read and write file data safely.
- [ ] I can improve maintainability without changing program behaviour.
- [ ] I completed both practice sets without looking at the answers first.
