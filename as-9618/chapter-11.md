# AS 9618 Chapter 11: Programming

<div class="chapter-meta"><strong>AS 9618 · Paper 2</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: expressions; selection and iteration; procedures, functions and parameter passing.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

> **Paper 2 focus:** translate a design into correct, efficient pseudocode using declarations, expressions, suitable control structures and well-defined subroutines.

---

## Syllabus Map

| Syllabus objective | Where it is covered |
|---|---|
| Implement pseudocode from a flowchart or structured English | Programming Basics; Iteration and Loop Choice |
| Declare and initialise constants | Programming Basics |
| Declare variables and assign values | Programming Basics |
| Use arithmetic and logical expressions | Expressions and Operators |
| Input from keyboard and output to console | Programming Basics |
| Use supplied built-in/library/string routines | Built-In and Library Routines |
| Write IF/ELSE, nested IF and CASE | Selection |
| Write count-, pre- and post-condition loops | Iteration and Loop Choice |
| Justify the choice of loop | Iteration and Loop Choice |
| Define and use procedures | Procedures |
| Pass parameters by value and by reference | Parameters: By Value and By Reference |
| Define and use functions in expressions | Functions |
| Use subroutine terminology correctly | Subroutine Terminology |
| Write efficient pseudocode | Efficient Pseudocode and Worked Example 3 |

---

## Programming Basics

### Constants

Sources: [9618/21 · October/November 2024 · Q1(b)(i), Q1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_21.pdf#page=4); [9618/22 · May/June 2023 · Q1(a)(i), Q1(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_22.pdf#page=3); [9618/21 · May/June 2025 · Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=7); [9618/21 · May/June 2023 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=5).

```text
CONSTANT MAX_ITEMS = 50
CONSTANT TAX_RATE = 0.08
```

A constant is named and assigned once; it cannot be changed during execution. Reusing its identifier avoids inconsistent literal values and accidental alteration. A later change is made at one definition, improving maintenance.

### Variables

Sources: [9618/21 · May/June 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=6); [9618/22 · October/November 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_22.pdf#page=4); [9618/21 · October/November 2023 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_21.pdf#page=4).

```text
DECLARE ItemCount : INTEGER
DECLARE TotalCost : REAL
DECLARE MenuChoice : CHAR
DECLARE IsValid : BOOLEAN
```

### Local and global variables

Sources: [9618/23 · May/June 2025 · Q1(a)(ii), Q1(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=6); [9618/21 · October/November 2023 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_21.pdf#page=8).

A **local variable** belongs to its subroutine and is available only there; each call has its own local state. A **global variable** is declared outside the subroutines and can be accessed across the program. Local variables reduce name clashes and unintended changes by other routines.

### Assignment

Sources: [9618/21 · October/November 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_21.pdf#page=4); [9618/21 · May/June 2025 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=6).

```text
ItemCount <- 0
TotalCost <- TotalCost + CurrentPrice
IsValid <- Score >= 0 AND Score <= 100
```

The assignment arrow stores a new value. The equals sign is used for comparison inside a condition.

### Input and output

Sources: [9618/23 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_23.pdf#page=5); [9618/21 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=4); [9618/22 · May/June 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_22.pdf#page=4); [9618/23 · May/June 2023 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=3).

```text
OUTPUT "Enter quantity"
INPUT Quantity
OUTPUT "Total: ", Total
```

Prompts should make the required input clear when user interaction is part of the design.

### Flowchart to pseudocode

Read each flowchart symbol in control-flow order and preserve every branch:

```mermaid
flowchart TD
    A([Start]) --> B[/Input Score/]
    B --> C{Score >= 50?}
    C -- Yes --> D[/"Pass"/]
    C -- No --> E[/"Not yet"/]
    D --> F([Stop])
    E --> F
```

```text
INPUT Score
IF Score >= 50 THEN
    OUTPUT "Pass"
ELSE
    OUTPUT "Not yet"
ENDIF
```

For structured English, apply the same rule: preserve the stated input, processing order, conditions, repetition and output without adding new behaviour.

---

## Expressions and Operators

Sources: [9618/21 · May/June 2023 · Q1(c)(i), Q1(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=3); [9618/23 · October/November 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_23.pdf#page=4); [9618/22 · October/November 2025 · Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=5); [9618/21 · May/June 2024 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_21.pdf#page=4); [9618/21 · October/November 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=6).

### Arithmetic

| Operator | Meaning | Example |
|---|---|---|
| `+` | addition | `A + B` |
| `-` | subtraction | `A - B` |
| `*` | multiplication | `A * B` |
| `/` | real division | `7 / 2 = 3.5` |
| `DIV` | integer quotient | `7 DIV 2 = 3` |
| `MOD` | remainder | `7 MOD 2 = 1` |

### Relational

```text
=   <>   <   <=   >   >=
```

### Logical

```text
AND   OR   NOT
```

Use brackets when several operations are combined:

```text
IsEligible <- (Age >= 16 AND Age <= 18) OR HasPermit = TRUE
```

Do not assume ambiguous precedence when brackets can state the intention.

---

## Built-In and Library Routines

Sources: [9618/23 · May/June 2025 · Q7(a)(i), Q7(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=12); [9618/23 · May/June 2025 · Q7(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=13); [9618/23 · May/June 2025 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=14); [9618/23 · October/November 2025 · Q1(a), Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=6); [9618/22 · May/June 2023 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_22.pdf#page=3); [9618/22 · May/June 2023 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_22.pdf#page=4); [9618/23 · May/June 2025 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=6); [9618/22 · October/November 2025 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=11).

The question or pseudocode guide defines the routines available. Use their stated:

- name
- parameter order
- parameter type
- return type

Examples of purposes:

- string length
- substring extraction
- upper/lower-case conversion
- rounding
- random value generation

If a question provides:

```text
LENGTH(Text)
SUBSTRING(Text, Start, Count)
```

use exactly that interface. Do not invent a different parameter order.

String manipulation routines needed for a question will be supplied.

---

## Selection

Sources: [9618/22 · October/November 2025 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=11); [9618/23 · May/June 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_23.pdf#page=9); [9618/21 · October/November 2023 · Q1(a), Q1(b), Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_21.pdf#page=4); [9618/23 · May/June 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=5); [9618/22 · May/June 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_22.pdf#page=6).

### IF / ELSE

```text
IF Temperature < 0 THEN
    OUTPUT "Frozen"
ELSE
    OUTPUT "Not frozen"
ENDIF
```

### Nested IF

```text
IF Mark >= 40 THEN
    IF Mark >= 70 THEN
        Grade <- "Distinction"
    ELSE
        Grade <- "Pass"
    ENDIF
ELSE
    Grade <- "Fail"
ENDIF
```

### CASE

```text
CASE OF Choice
    1 : CALL AddItem()
    2 : CALL FindItem()
    3 : OUTPUT "Exit"
    OTHERWISE : OUTPUT "Invalid"
ENDCASE
```

A `CASE` can match separate values or an inclusive range such as `1 TO 5`. Use `IF` for compound Boolean conditions.

---

## Iteration and Loop Choice

Sources: [9618/21 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=10); [9618/21 · May/June 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=6); [9618/22 · May/June 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_22.pdf#page=6); [9618/21 · October/November 2025 · Q5(b)(i), Q5(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=12); [9618/22 · October/November 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_22.pdf#page=5); [9618/23 · May/June 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_23.pdf#page=8).

### Count-controlled loop

```text
FOR Index <- 1 TO 20
    OUTPUT Value[Index]
NEXT Index
```

Choose `FOR` when the number of repetitions is known.

### Pre-condition loop

```text
WHILE Index <= UpperBound AND Found = FALSE
    ...
ENDWHILE
```

Choose `WHILE` when:

- the condition must be checked before the first iteration
- zero iterations may be correct
- the number of repetitions is not known

### Post-condition loop

```text
REPEAT
    INPUT Choice
UNTIL Choice >= 1 AND Choice <= 4
```

Choose `REPEAT ... UNTIL` when:

- the body must execute at least once
- the stopping condition is checked afterwards

### Justification pattern

Weak:

> A WHILE loop is best.

Strong:

> A WHILE loop is suitable because the file may contain zero lines, the number of lines is unknown, and the end-of-file condition must be checked before reading.

---

## Procedures

Sources: [9618/23 · May/June 2024 · Q1(a)(i), Q1(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_23.pdf#page=4); [9618/21 · October/November 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_21.pdf#page=7); [9618/23 · May/June 2025 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=11); [9618/23 · May/June 2025 · Q1(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=6); [9618/23 · October/November 2025 · Q1(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=6).

A **procedure** performs a task and does not return a value through a function result.

```text
PROCEDURE DisplayResult(Name : STRING, Score : INTEGER)
    OUTPUT Name, " scored ", Score
ENDPROCEDURE

CALL DisplayResult("Ravi", 72)
```

Use a procedure when:

- a named action is required
- several statements belong together
- the task may be reused
- the main algorithm becomes clearer by hiding detail

---

## Parameters: By Value and By Reference

Sources: [9618/23 · May/June 2024 · Q7(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_23.pdf#page=11); [9618/22 · May/June 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_22.pdf#page=5); [9618/23 · May/June 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=11); [9618/23 · May/June 2025 · Q7(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=12); [9618/23 · October/November 2023 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_23.pdf#page=9).

A procedure or function may need no parameters, one parameter or several. Keep the empty parentheses in a definition and call with no parameters.

```text
PROCEDURE ShowHeading()
    OUTPUT "Parcel report"
ENDPROCEDURE
```

### By value

A copy of the argument is passed. Changing the parameter does not change the original variable.

```text
PROCEDURE AddOne(BYVAL Number : INTEGER)
    Number <- Number + 1
ENDPROCEDURE
```

If `Score = 8`, calling `AddOne(Score)` leaves `Score = 8`.

### By reference

The parameter refers to the original variable. Changing it changes the argument.

```text
PROCEDURE AddOne(BYREF Number : INTEGER)
    Number <- Number + 1
ENDPROCEDURE
```

If `Score = 8`, calling `AddOne(Score)` changes `Score` to 9.

### Swap using reference parameters

```text
PROCEDURE Swap(BYREF First : INTEGER, BYREF Second : INTEGER)
    Temp <- First
    First <- Second
    Second <- Temp
ENDPROCEDURE
```

Use reference parameters only when the subroutine is intended to update the caller's data.

---

## Functions

Sources: [9618/23 · October/November 2025 · Q1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=6); [9618/23 · May/June 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=11); [9618/22 · October/November 2025 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=11); [9618/23 · May/June 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=5); [9618/21 · May/June 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=6).

A **function** returns one value and its call is used in an expression.

```text
FUNCTION IsEvenBatch(Quantity : INTEGER) RETURNS BOOLEAN
    RETURN Quantity >= 2 AND Quantity <= 40 AND Quantity MOD 2 = 0
ENDFUNCTION
```

Call:

```text
IF IsEvenBatch(18) = TRUE THEN
    OUTPUT "Accepted"
ENDIF
```

Another example:

```text
FUNCTION CalculateArea(Width : REAL, Height : REAL) RETURNS REAL
    RETURN Width * Height
ENDFUNCTION

TotalArea <- CalculateArea(4.5, 3.0) + CalculateArea(2.0, 1.0)
```

The returned values replace the function calls in the expression.

---

## Subroutine Terminology

Sources: [9618/23 · May/June 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=11); [9618/23 · October/November 2025 · Q1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=6); [9618/22 · October/November 2025 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=12); [9618/21 · May/June 2024 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_21.pdf#page=10).

| Term | Meaning |
|---|---|
| header | first line defining the name, parameters and return type if applicable |
| interface | how other code communicates with the subroutine |
| parameter | named input in the subroutine definition |
| argument | actual value or variable supplied in a call |
| return value | result produced by a function |
| call | instruction that transfers control to the subroutine |

Consider this header.

```text
FUNCTION Larger(First : INTEGER, Second : INTEGER) RETURNS INTEGER
```

- `First` and `Second` are parameters
- in `Larger(Age1, Age2)`, `Age1` and `Age2` are arguments
- the header forms part of the interface

### Subroutine precision drill

1. Define and call both procedures. `ShowReady` has no parameters and outputs `"Ready"`. `ShowCount` has one integer parameter and outputs its value. Call it with `3`. **[4]**
2. Define a function `Double` with one integer parameter that returns twice its value. Call it with `7` in the expression `Result <- ... + 1` and state the final value of `Result`. **[2]**
3. The procedure `AddMark(Mark, Total, Count)` adds `Mark` to `Total` and increments `Count`. It receives a copy of the mark and updates the other two caller variables. State each parameter mode. Given `Today = 9`, `Running = 20` and `Entries = 2`, write the call and state all three caller values afterwards. **[4]**
4. A function header is `FUNCTION Triple(N : INTEGER) RETURNS INTEGER`. The body returns `3 * N`. For `Result <- Triple(7) + 1`, describe the interface given by the header, identify the parameter and argument, and distinguish the return value from `Result`. **[4]**

#### Subroutine precision drill answers

1. Give one mark for each correct definition including its output, and one for each matching call. **[4]**

   ```text
   PROCEDURE ShowReady()
       OUTPUT "Ready"
   ENDPROCEDURE

   PROCEDURE ShowCount(BYVAL Number : INTEGER)
       OUTPUT Number
   ENDPROCEDURE

   CALL ShowReady()
   CALL ShowCount(3)
   ```

2. Define the function with one integer parameter and an integer result **[1]**. Use the returned `14` in the expression so `Result` becomes `15` **[1]**. **[2]**

   ```text
   FUNCTION Double(Value : INTEGER) RETURNS INTEGER
       RETURN Value * 2
   ENDFUNCTION

   Result <- Double(7) + 1
   ```

3. `Mark` is passed by value **[1]**. `Total` and `Count` are passed by reference **[1]**. Use `CALL AddMark(Today, Running, Entries)` **[1]**. The caller now has `Today = 9`, `Running = 29` and `Entries = 3` **[1]**. **[4]**
4. The header specifies a function called `Triple` taking one integer and returning an integer **[1]**. `N` is the parameter **[1]**, `7` the argument **[1]**. The return value is 21, so `Result` becomes 22 **[1]**. **[4]**

---

## Efficient Pseudocode

Sources: [9618/23 · May/June 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_23.pdf#page=8); [9618/21 · October/November 2025 · Q5(b)(i), Q5(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=12); [9618/21 · May/June 2023 · Q8(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=11); [9618/21 · May/June 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=11).

Efficiency includes using fewer unnecessary operations and writing a solution that is clear enough to maintain.

Improve efficiency by:

- using one traversal when several results can be calculated together
- stopping a search when a match is found
- moving calculations outside a loop when they do not change
- avoiding repeated code by using a subroutine
- choosing a suitable loop and data structure
- avoiding unnecessary nested loops

Inefficient:

```text
Total <- 0
Highest <- Value[1]
FOR Index <- 1 TO 100
    Total <- Total + Value[Index]
NEXT Index

FOR Index <- 1 TO 100
    IF Value[Index] > Highest THEN
        Highest <- Value[Index]
    ENDIF
NEXT Index
```

One traversal:

```text
Total <- 0
Highest <- Value[1]

FOR Index <- 1 TO 100
    Total <- Total + Value[Index]
    IF Value[Index] > Highest THEN
        Highest <- Value[Index]
    ENDIF
NEXT Index
```

Do not sacrifice correctness or readability for a tiny reduction in instructions.

---

## Worked Example 1 — Structured English to Pseudocode

Design:

> Display a menu at least once. Input a choice from 1 to 3. For choice 1, input a positive radius and display its area. For choice 2, display help. Choice 3 exits. Reject all other choices.

```text
CONSTANT PI = 3.142

REPEAT
    OUTPUT "1 Circle area"
    OUTPUT "2 Help"
    OUTPUT "3 Exit"
    INPUT Choice

    CASE OF Choice
        1 :
            REPEAT
                INPUT Radius
            UNTIL Radius > 0
            Area <- PI * Radius * Radius
            OUTPUT Area
        2 :
            OUTPUT "Enter a positive radius"
        3 :
            OUTPUT "Goodbye"
        OTHERWISE :
            OUTPUT "Invalid choice"
    ENDCASE
UNTIL Choice = 3
```

The post-condition loop is justified because the menu must appear at least once.

---

## Worked Example 2 — Trace Value and Reference Parameters

```text
PROCEDURE Change(BYVAL A : INTEGER, BYREF B : INTEGER)
    A <- A + 2
    B <- B + A
ENDPROCEDURE

X <- 3
Y <- 4
CALL Change(X, Y)
OUTPUT X, Y
```

Trace:

| Step | A | B / Y | X |
|---|---:|---:|---:|
| before call | 3 | 4 | 3 |
| `A <- A + 2` | 5 | 4 | 3 |
| `B <- B + A` | 5 | 9 | 3 |
| after return | local parameter ends | 9 | 3 |

Output: `3, 9`.

`A` was a copy of `X`; `B` referred to `Y`.

---

## Worked Example 3 — Refactor Repeated Logic

Repeated design:

```text
INPUT FirstMark
WHILE FirstMark < 0 OR FirstMark > 100
    INPUT FirstMark
ENDWHILE

INPUT SecondMark
WHILE SecondMark < 0 OR SecondMark > 100
    INPUT SecondMark
ENDWHILE
```

Refactored:

```text
FUNCTION GetValidMark() RETURNS INTEGER
    REPEAT
        INPUT Mark
    UNTIL Mark >= 0 AND Mark <= 100
    RETURN Mark
ENDFUNCTION

FirstMark <- GetValidMark()
SecondMark <- GetValidMark()
```

The function:

- removes duplicated validation
- has one clear purpose
- can be tested once and reused
- keeps the main program concise

---

## Java Constructs and Parameter Behaviour

| Cambridge pseudocode | Java | Difference to retain |
|---|---|---|
| `INTEGER`, `REAL`, `BOOLEAN`, `CHAR`, `STRING` | `int`, `double`, `boolean`, `char`, `String` | use `.equals()` for string contents |
| `FOR Index <- 1 TO 5` | `for (int index = 0; index < 5; index++)` | Java array indexes begin at zero |
| `REPEAT ... UNTIL Valid` | `do { ... } while (!valid);` | Java repeats while its condition is true |
| `CASE OF` | `switch` | a traditional case needs `break` to prevent fall-through |
| `MID(Code, 2, 3)` | `code.substring(1, 4)` | Java's second argument is the exclusive end index |
| `DIV`, `MOD`, `&` | `/` on integers, `%`, `+` for strings | cast before division when a fractional answer is required |
| procedure / function | `void` method / method with a result type | a result is returned with `return` |

**Java always passes arguments by value.** For an object or array, the copied value is a reference to the same object. Changing that object's fields or array elements is visible to the caller; assigning the parameter a different object is not. This is different from Cambridge `BYREF`, which gives a procedure access to the caller's variable itself.

```java
class Ch11JavaParameters {
    static class Statistics {
        int total;
        int count;
        int highest = -1;
    }

    static int increment(int value) {
        value++;
        return value;
    }

    static void addMark(int mark, Statistics statistics) {
        if (mark < 0 || mark > 100) throw new IllegalArgumentException("invalid mark");
        statistics.total += mark;
        statistics.count++;
        if (mark > statistics.highest) statistics.highest = mark;
        mark = 0; // Only the local copy changes.
    }

    static void replaceLocally(Statistics statistics) {
        statistics = new Statistics(); // Does not replace the caller's variable.
        statistics.total = 999;
    }

    static String resultCode(int mark) {
        if (mark < 0 || mark > 100) throw new IllegalArgumentException();
        return mark >= 40 ? "PASS" : "FAIL";
    }

    public static void main(String[] args) {
        int value = 7;
        int changed = increment(value);
        if (value != 7 || changed != 8) throw new AssertionError();
        Statistics statistics = new Statistics();
        int mark = 72;
        addMark(mark, statistics);
        addMark(0, statistics);
        replaceLocally(statistics);
        if (mark != 72 || statistics.total != 72 || statistics.count != 2
                || statistics.highest != 72) throw new AssertionError();
        if (!resultCode(0).equals("FAIL") || !resultCode(39).equals("FAIL")
                || !resultCode(40).equals("PASS") || !resultCode(100).equals("PASS"))
            throw new AssertionError();
        String code = "aB73x";
        if (!code.substring(1, 4).equals("B73") || code.length() != 5
                || !code.toUpperCase().equals("AB73X")) throw new AssertionError();
        double average = (double) statistics.total / statistics.count;
        if (average != 36.0) throw new AssertionError();
        addMark(100, statistics);
        if (statistics.total != 172 || statistics.count != 3 || statistics.highest != 100)
            throw new AssertionError();
        System.out.println("Parameter tests passed");
    }
}
```

Before running the program, predict all caller values after `addMark` and `replaceLocally`. Then write the equivalent pseudocode procedure with `BYVAL Mark` and `BYREF Total`, `Count` and `Highest`. Use the [Paper 2 parameter exercise](paper-2-review.md#question-5-structured-programming-12) to practise the examination notation.

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- [ ] I declare values before using them.
- [ ] I distinguish assignment from equality.
- [ ] I bracket compound expressions clearly.
- [ ] I can use `CASE` for discrete choices and non-overlapping ranges.
- [ ] I justify loop choice using execution behaviour.
- [ ] I ensure `WHILE` loops make progress.
- [ ] I write the valid stopping condition after `UNTIL`.
- [ ] I distinguish parameters from arguments.
- [ ] I use `BYREF` only when caller data should change.
- [ ] I use a function call inside an expression.
- [ ] I remove unnecessary traversals without changing behaviour.

---

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

1. Write pseudocode to declare and initialise integer constant `MAX_ITEMS` to 50, then declare integer variable `ItemCount`. **[2]**
2. Write the opening and closing lines for: a count-controlled loop from 1 to 10; a pre-condition loop while `Found = FALSE`; a post-condition input loop that stops when `Choice = "X"`. **[3]**
3. Write a `CASE` structure that outputs `"Add"` for choice 1, `"Exit"` for choice 2 and `"Invalid"` otherwise. **[2]**
4. Write pseudocode for this flowchart using nested `IF ... ELSE` statements. **[2]**

   ```mermaid
   flowchart TD
       S([Start]) --> I[/Input Paid and Seats/]
       I --> A{Paid?}
       A -- No --> B[/Output Pay/]
       A -- Yes --> C{Seats greater than 0?}
       C -- Yes --> D[/Output Admit/]
       C -- No --> E[/Output Wait/]
       B --> F([Stop])
       D --> F
       E --> F
   ```

5. The supplied routine is `ROUND(Value, Places)`. Write one statement that outputs `Average` rounded to two decimal places. **[1]**

**Total: 10 marks**

## Quick Check Answers

1. `CONSTANT MAX_ITEMS = 50` **[1]**; `DECLARE ItemCount : INTEGER` **[1]**. **[2]**
2. `FOR Index <- 1 TO 10` ... `NEXT Index` **[1]**; `WHILE Found = FALSE` ... `ENDWHILE` **[1]**; `REPEAT` / `INPUT Choice` ... `UNTIL Choice = "X"` **[1]**. **[3]**
3. Correct `CASE OF Choice` with cases `1` and `2` **[1]** and `OTHERWISE`, output statements and `ENDCASE` **[1]**. **[2]**
4. Input and outer payment decision with the unpaid output **[1]**. Nested seat decision with both paid outputs and correct closing statements **[1]**. **[2]**

   ```text
   INPUT Paid
   INPUT Seats
   IF Paid THEN
       IF Seats > 0 THEN
           OUTPUT "Admit"
       ELSE
           OUTPUT "Wait"
       ENDIF
   ELSE
       OUTPUT "Pay"
   ENDIF
   ```

5. `OUTPUT ROUND(Average, 2)`. **[1]**

---

## 20-Mark Exam Practice

A delivery program processes an unknown number of parcel masses. Entry stops when `-1` is entered. Valid masses are greater than 0 and at most 25.0 kg.

1. Explain why a `WHILE` loop is more suitable than a `FOR` loop for the main input process. **[2]**
2. Write a function `IsValidMass` that receives a real mass and returns a Boolean. **[3]**
3. Write a procedure `UpdateTotals` with:
   - mass passed by value
   - total mass and parcel count passed by reference
   - correct updates to both reference parameters. **[5]**
4. Write the main pseudocode using a pre-condition `WHILE` loop. Make one pass without storing the list of masses. Use the function from part 2 once per non-sentinel input. Your program must
   - initialise total and count
   - input masses until `-1`
   - reject other invalid values with a message
   - call `UpdateTotals` for valid values
   - output the count and average, avoiding division by zero. **[8]**
5. Explain why `UpdateTotals` is appropriately a procedure and why `IsValidMass` is appropriately a function. **[2]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

1. The number of parcels is unknown **[1]**, and the stopping value must be tested during execution rather than repeating a fixed number of times **[1]**. **[2]**
2.

   ```text
   FUNCTION IsValidMass(Mass : REAL) RETURNS BOOLEAN
       RETURN Mass > 0 AND Mass <= 25.0
   ENDFUNCTION
   ```

   Correct header and types **[1]**. Accept exactly the interval above zero up to and including 25.0, including equivalent tests such as `NOT (Mass <= 0 OR Mass > 25.0)` **[1]**. Return a Boolean on every path **[1]**. **[3]**

3.

   ```text
   PROCEDURE UpdateTotals(
       BYVAL Mass : REAL,
       BYREF TotalMass : REAL,
       BYREF ParcelCount : INTEGER
   )
       TotalMass <- TotalMass + Mass
       ParcelCount <- ParcelCount + 1
   ENDPROCEDURE
   ```

   Procedure/header **[1]**; correct value parameter **[1]**; two reference parameters **[1]**; total update **[1]**; count update **[1]**. **[5]**

4.

   ```text
   DECLARE Mass, TotalMass : REAL
   DECLARE ParcelCount : INTEGER
   TotalMass <- 0
   ParcelCount <- 0
   INPUT Mass

   WHILE Mass <> -1
       IF IsValidMass(Mass) = TRUE THEN
           CALL UpdateTotals(Mass, TotalMass, ParcelCount)
       ELSE
           OUTPUT "Invalid mass"
       ENDIF
       INPUT Mass
   ENDWHILE

   OUTPUT ParcelCount
   IF ParcelCount > 0 THEN
       OUTPUT TotalMass / ParcelCount
   ELSE
       OUTPUT "No parcels"
   ENDIF
   ```

   Initialise both accumulators **[1]**. Read the first and all subsequent inputs **[1]**. Use a `WHILE` loop and stop at the sentinel before processing it **[1]**. Use the validation function for selection **[1]**. Call the update procedure for valid data **[1]** and display an invalid message otherwise **[1]**. Output the count and a safe average or no-data message **[1]**. For efficiency, accumulate in one pass with a single validation call per non-sentinel value and no stored input list **[1]**. **[8]**

5. `UpdateTotals` is appropriately a procedure because it performs updates through reference parameters and no function result is required **[1]**. `IsValidMass` is appropriately a function because it returns one Boolean value that replaces the call in the `IF` expression **[1]**. **[2]**

---

## Final Revision Checklist

- [ ] I can translate structured English or a flowchart into pseudocode.
- [ ] I can declare constants and variables and build expressions.
- [ ] I can choose and justify every selection and loop construct.
- [ ] I can define procedures and functions with clear interfaces.
- [ ] I can trace value and reference parameters.
- [ ] I can use subroutine terminology accurately.
- [ ] I can improve pseudocode efficiency without changing its result.
- [ ] I completed both practice sets before checking the answers.
