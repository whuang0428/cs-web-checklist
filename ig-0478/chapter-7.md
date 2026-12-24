# IGCSE 0478 Chapter 7: Algorithm Design and Problem-Solving

<div class="chapter-meta"><strong>IGCSE 0478 · Paper 2</strong><span>0478 · 2026–2028 · Version 6</span></div>

## Official Syllabus Checklist

Revise: program development; algorithm design; standard methods; validation, testing and trace tables.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

> **Paper 2 focus:** turn a problem into a precise algorithm, test it systematically, trace it accurately, and correct errors.

> **Examination language rule:** for Paper 2 coding solutions, use pseudocode unless the task is the final 15-mark scenario. Only that scenario permits Python, Visual Basic or Java as alternatives to pseudocode. Program-code examples elsewhere in this chapter are transfer practice, not permission to answer other Paper 2 questions in a programming language.

---

## Syllabus Map

Use this chapter to check every Topic 7 objective.

| Objective | Where it is covered |
|---|---|
| Program development life cycle | Program Development Life Cycle |
| Decomposition, abstraction and subsystem design | Program Development Life Cycle; Describing an Algorithm |
| Structure diagrams, flowcharts and pseudocode | Describing an Algorithm |
| Algorithm purpose and input-process-output-storage | Describing an Algorithm |
| Linear search, bubble sort, totalling, counting, maximum, minimum and average | Standard Algorithm Methods |
| Validation and verification | Validation and Verification |
| Normal, abnormal, extreme and boundary test data | Test Data |
| Trace tables | Trace Tables |
| Find and correct algorithm errors | Finding and Correcting Errors |
| Write and amend algorithms | Worked Examples and practice sections |

---

## Program Development Life Cycle

Sources: [0478/22 · October/November 2024 · Q5(a), Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=6); [0478/23 · October/November 2024 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=5); [0478/21 · May/June 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=4); [0478/21 · October/November 2023 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=5); [0478/22 · May/June 2024 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=5).


A reliable program is developed in four broad stages.

| Stage | Main questions | Typical evidence |
|---|---|---|
| Analysis | What problem must be solved? What are the inputs, outputs and constraints? | Requirements, input/output list, validation rules |
| Design | How will the solution work? How can it be divided into smaller parts? | Structure diagram, flowchart, pseudocode, data design |
| Coding | How is the design translated into a programming language and checked as it is built? | Source code with meaningful identifiers, comments and iterative tests |
| Testing | Does every part work for valid and invalid cases? | Test plan, expected results, actual results, corrections |

### Decomposition

Sources: [0478/21 · May/June 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=4); [0478/22 · May/June 2025 · Q2](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=5); [0478/22 · October/November 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=6); [0478/21 · October/November 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=5); [0478/22 · May/June 2024 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=5).


**Decomposition** breaks a complex problem into smaller subsystems. Each subsystem should have one clear purpose and defined inputs and outputs.

For a school event booking system, possible subsystems are:

- enter attendee details
- validate ticket quantity
- calculate price
- save booking
- display confirmation

This makes the design easier to understand, code and test.

### Abstraction

Sources: [0478/21 · October/November 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=5); [0478/22 · October/November 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=6); [0478/22 · May/June 2024 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=5).


**Abstraction** keeps the details needed to solve the problem and removes details that do not affect the solution.

For the event-booking system, the algorithm needs the ticket type, quantity and price. It does not need the attendee's favourite colour or the colour of the payment card. Removing irrelevant details makes the inputs, rules and data structures easier to identify.

Abstraction and decomposition solve different design problems:

| Method | Question answered | Event-booking example |
|---|---|---|
| Decomposition | What smaller subsystems are needed? | input, validation, price calculation, saving and output |
| Abstraction | Which details matter inside those subsystems? | keep ticket type and quantity; ignore unrelated personal preferences |

**Exam cue:** when asked how abstraction helps, name an irrelevant detail that is removed and explain how this simplifies the model or algorithm.

---

## Describing an Algorithm

Sources: [0478/21 · October/November 2025 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=11); [0478/21 · October/November 2024 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=5); [0478/22 · February/March 2023 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=6); [0478/22 · May/June 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=4).


An **algorithm** is a finite sequence of unambiguous steps that solves a problem.

Before writing pseudocode, identify:

| Element | Question |
|---|---|
| Input | What data enters the system? |
| Process | What calculations, decisions or repetitions occur? |
| Output | What information is produced? |
| Storage | What data must be kept for later use? |

### Structure diagrams

Sources: [0478/21 · October/November 2025 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=11); [0478/22 · February/March 2023 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=6); [0478/21 · October/November 2024 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=5); [0478/22 · May/June 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=4).


A structure diagram shows how a problem is decomposed.

```text
Event booking
├── Enter booking
├── Validate quantity
├── Calculate total
├── Save booking
└── Display confirmation
```

It shows the parts of a solution, not the detailed order of every instruction.

### Flowchart symbols

Sources: [0478/22 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=3); [0478/22 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=4); [0478/21 · October/November 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=8); [0478/22 · February/March 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=9); [0478/21 · October/November 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=8); [0478/22 · May/June 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=10).


| Symbol shape | Purpose |
|---|---|
| Oval / rounded rectangle | Start or stop |
| Parallelogram | Input or output |
| Rectangle | Process or assignment |
| Rectangle with a second vertical line near each side | Call a named subroutine. Draw its steps on a separate chart. |
| Diamond | Decision with labelled branches |
| Arrow | Direction of control flow |

When a subroutine finishes, control returns to the next step in the calling chart. Use matching names on the two charts and leave the charts unconnected.

```mermaid
flowchart TD
    A([Start]) --> B[/INPUT Score/]
    B --> C{Score >= 50?}
    C -- Yes --> D[/OUTPUT "Pass"/]
    C -- No --> E[/OUTPUT "Retry"/]
    D --> F([Stop])
    E --> F
```

### Pseudocode essentials

Sources: [0478/22 · February/March 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=4); [0478/22 · February/March 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=5); [0478/21 · May/June 2025 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_21.pdf#page=8); [0478/23 · October/November 2024 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=5); [0478/22 · February/March 2024 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_22.pdf#page=8); [0478/21 · October/November 2024 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=5).


```text
INPUT Age
NextAge <- Age + 1

IF NextAge >= 18
THEN
    OUTPUT "Adult"
ELSE
    OUTPUT "Under 18"
ENDIF
```

Use indentation to make the logic visible. Every selection and loop must have a clear ending.

The same algorithm can be expressed as program code. For example, in Python:

```python
age = int(input())
next_age = age + 1

if next_age >= 18:
    print("Adult")
else:
    print("Under 18")
```

When changing representation, preserve the inputs, calculation, condition and both outputs; language punctuation may change, but behaviour must not.

When explaining a supplied algorithm, separate two ideas:

- **purpose:** state the overall result that the algorithm achieves
- **processes:** describe the important inputs, calculations, decisions, repetitions, storage changes and outputs that produce that result

Do not answer a purpose question by copying one instruction. Do not answer a process question with only a general purpose.

---

## Standard Algorithm Methods

### Linear search

Sources: [0478/22 · October/November 2025 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=8); [0478/22 · October/November 2025 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=9); [0478/23 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_23.pdf#page=11); [0478/23 · October/November 2025 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_23.pdf#page=12); [0478/22 · October/November 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=5); [0478/22 · February/March 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_22.pdf#page=5); [0478/21 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=9); [0478/21 · May/June 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=10).


Check each element in order until the target is found or the array ends.

```text
Found <- FALSE
Index <- 1

WHILE Index <= 6 AND Found = FALSE DO
    IF Names[Index] = Target
    THEN
        Found <- TRUE
    ELSE
        Index <- Index + 1
    ENDIF
ENDWHILE
```

### Bubble sort

Sources: [0478/23 · May/June 2025 · Q3(a), Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=9); [0478/23 · May/June 2025 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=10); [0478/21 · May/June 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=9); [0478/21 · May/June 2024 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=10); [0478/22 · October/November 2024 · Q4(a), Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=5); [0478/22 · May/June 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=10); [0478/22 · May/June 2024 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=11); [0478/22 · May/June 2023 · Q9(a), Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_22.pdf#page=9).


Compare adjacent elements and swap them when they are in the wrong order. Repeat passes until the array is sorted.

```text
FOR Pass <- 1 TO 5
    FOR Index <- 1 TO 6 - Pass
        IF Scores[Index] > Scores[Index + 1]
        THEN
            Temp <- Scores[Index]
            Scores[Index] <- Scores[Index + 1]
            Scores[Index + 1] <- Temp
        ENDIF
    NEXT Index
NEXT Pass
```

The largest unsorted value moves to the right after each ascending pass.

### Totalling, counting and average

Sources: [0478/22 · May/June 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=6); [0478/22 · May/June 2024 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=7); [0478/22 · February/March 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=4); [0478/22 · February/March 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_22.pdf#page=5); [0478/23 · May/June 2025 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=8); [0478/23 · October/November 2024 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=5); [0478/21 · May/June 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=8).


```text
Total <- 0
Count <- 0

FOR Index <- 1 TO 8
    Total <- Total + Values[Index]
    IF Values[Index] >= 50
    THEN
        Count <- Count + 1
    ENDIF
NEXT Index

Average <- Total / 8
```

### Maximum and minimum

Sources: [0478/22 · October/November 2023 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=4); [0478/22 · May/June 2024 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=8); [0478/22 · May/June 2025 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=8); [0478/22 · February/March 2025 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=11); [0478/23 · October/November 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_23.pdf#page=10).


Initialise from the first data item, or use a starting bound that is valid for the entire permitted range. Do not assume zero is suitable when negative data is possible.

```text
Maximum <- Values[1]
Minimum <- Values[1]

FOR Index <- 2 TO 8
    IF Values[Index] > Maximum
    THEN
        Maximum <- Values[Index]
    ENDIF
    IF Values[Index] < Minimum
    THEN
        Minimum <- Values[Index]
    ENDIF
NEXT Index
```

This still works when all values are negative.

---

## Validation and Verification

Sources: [0478/22 · May/June 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=5); [0478/22 · May/June 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=6); [0478/22 · October/November 2025 · Q4(a), Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=10); [0478/22 · February/March 2025 · Q4(a), Q4(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=7); [0478/22 · February/March 2025 · Q4(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=8); [0478/23 · May/June 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=5); [0478/23 · May/June 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=6); [0478/22 · February/March 2024 · Q5(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_22.pdf#page=7); [0478/22 · February/March 2024 · Q5(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_22.pdf#page=8).


**Validation** checks whether input is sensible and follows rules. It does not prove that the value is factually correct.

| Validation check | Example |
|---|---|
| Range | Mark must be from 0 to 100 inclusive |
| Length | Product code must contain 8 characters |
| Type check | Quantity must be an integer |
| Presence | Name must not be empty |
| Format | Date must follow DD/MM/YYYY |
| Check digit | Recalculate and compare the final digit of an identification code |

**Verification** checks that data has been copied or entered accurately.

- **visual check:** the user compares the entered value with the source
- **double entry:** the same data is entered twice and the two versions are compared

### A robust validation loop

```text
REPEAT
    INPUT Mark
UNTIL Mark >= 0 AND Mark <= 100
```

The condition after `UNTIL` describes valid data because the loop stops when that condition is true.

---

## Test Data

Sources: [0478/21 · October/November 2023 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=8); [0478/22 · February/March 2024 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_22.pdf#page=4); [0478/22 · February/March 2025 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=9); [0478/22 · October/November 2025 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=9); [0478/23 · May/June 2025 · Q4(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=10).


| Test type | Meaning | Example for valid range 1–120 |
|---|---|---|
| Normal | Any valid value within the permitted range | 45 |
| Abnormal | Invalid value that should be rejected | 0, 121 or "ten" |
| Extreme | Valid value at the lowest or highest permitted limit | 1 or 120 |
| Boundary | Accepted endpoints and the immediately adjacent rejected values | 0 and 1; 120 and 121 |

The key distinction is:

- extreme values are valid endpoints
- boundary testing checks each accepted endpoint together with the nearest value outside the permitted range

A useful test plan states the input, test type, expected outcome, actual outcome and pass/fail result. During coding, run a small test after each change. If it fails, fix the cause and rerun the same case along with earlier passing tests.

---

## Trace Tables

Sources: [0478/21 · May/June 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=9); [0478/23 · May/June 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=8); [0478/22 · October/November 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=11); [0478/23 · October/November 2024 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=8); [0478/22 · May/June 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=10).


A trace table records how variables and outputs change after each relevant instruction.

For the algorithm:

```text
Total <- 0
FOR Index <- 1 TO 4
    OUTPUT "Value ", Index, ":"
    INPUT Numbers[Index]
    Total <- Total + Numbers[Index]
    IF MOD(Numbers[Index], 2) = 0
    THEN
        OUTPUT Numbers[Index]
    ENDIF
NEXT Index
OUTPUT Total
```

and the inputs `5, 2, 7, 4`:

| Index | Prompt | Numbers[Index] | Total | Output |
|---:|---|---:|---:|---:|
| 1 | `Value 1:` | 5 | 5 | |
| 2 | `Value 2:` | 2 | 7 | 2 |
| 3 | `Value 3:` | 7 | 14 | |
| 4 | `Value 4:` | 4 | 18 | 4 |
| after loop | | | 18 | 18 |

Write a new row only when a relevant value changes or output occurs. A prompt is output too, so give it its own column when the trace must show all output.

---

## Finding and Correcting Errors

Sources: [0478/22 · February/March 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=10); [0478/21 · October/November 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=9); [0478/23 · May/June 2023 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=7); [0478/22 · October/November 2023 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_22.pdf#page=4); [0478/22 · October/November 2025 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=7).


Three useful error categories are:

- **syntax error:** an instruction breaks the language rules
- **logic error:** the algorithm runs but produces the wrong result
- **runtime error:** execution fails, for example because an array index is outside its bounds

Use this correction method:

1. state the intended result
2. trace a small input
3. identify the first row where actual state differs from expected state
4. change only the faulty instruction
5. retest normal, boundary and abnormal cases where relevant

Example error:

```text
Maximum <- 0
```

If all readings are negative, the reported maximum is incorrectly zero. Correct it by using the first reading:

```text
Maximum <- Readings[1]
```

---

## Worked Example 1 — From Requirements to Design

A cinema sells up to six tickets in one booking. Each ticket costs $8. A booking code and ticket quantity are entered. The input control supplies only whole numbers for the quantity. The program checks that the quantity is from 1 to 6. It displays the total and stores the booking.

### Analysis

- input: booking code, ticket quantity
- process: validate quantity; multiply by 8
- output: total charge
- storage: booking code, quantity and total

### Decomposition

```text
Cinema booking
├── Input booking data
├── Validate ticket quantity
├── Calculate total
├── Store booking
└── Display total
```

### Pseudocode design

Assume `BookingCount` holds the number already stored (initially 0). All three matching arrays start at index 1 and have space for another booking.

```text
INPUT BookingCode

REPEAT
    INPUT Quantity
UNTIL Quantity >= 1 AND Quantity <= 6

Total <- Quantity * 8
BookingCount <- BookingCount + 1
BookingCodes[BookingCount] <- BookingCode
TicketQuantities[BookingCount] <- Quantity
BookingTotals[BookingCount] <- Total
OUTPUT Total
```

### Test selection

| Input quantity | Type | Expected result |
|---:|---|---|
| 3 | normal | accepted; total 24 |
| 1 | extreme and boundary | accepted; total 8 |
| 0 | boundary and abnormal | rejected |
| 6 | extreme and boundary | accepted; total 48 |
| 7 | boundary and abnormal | rejected |

---

## Worked Example 2 — Trace a Search and Total

`Codes = ["B4", "A2", "C7", "D1"]` and `Prices = [12, 9, 15, 6]`. The target is `"C7"`.

```text
Index <- 1
Found <- FALSE
Total <- 0

WHILE Index <= 4 AND Found = FALSE DO
    Total <- Total + Prices[Index]
    IF Codes[Index] = "C7"
    THEN
        Found <- TRUE
    ELSE
        Index <- Index + 1
    ENDIF
ENDWHILE
```

| Index | Codes[Index] | Total | Found |
|---:|---|---:|---|
| 1 | B4 | 12 | FALSE |
| 2 | A2 | 21 | FALSE |
| 3 | C7 | 36 | TRUE |

Final state: `Index = 3`, `Total = 36`, `Found = TRUE`. The total includes only the prices inspected before the search stops.

---

## Worked Example 3 — One Bubble-Sort Pass

Sort `[7, 3, 5, 2]` into ascending order. One pass compares positions 1–2, 2–3 and 3–4.

| Comparison | Action | Array after action |
|---|---|---|
| 7 and 3 | swap | [3, 7, 5, 2] |
| 7 and 5 | swap | [3, 5, 7, 2] |
| 7 and 2 | swap | [3, 5, 2, 7] |

After one pass, the largest value is in its final position. The array is not fully sorted, so more passes are required.

A common faulty swap is:

```text
Values[Index] <- Values[Index + 1]
Values[Index + 1] <- Values[Index]
```

The original first value is lost. A temporary variable is necessary.

---

## Targeted Syllabus Drill

These short tasks separate syllabus actions that are easy to merge accidentally.

1. A school wants a program to list pupils who have yet to return a permission slip.
   - (a) During analysis, identify one item of data the program needs and one detail it can ignore. **[1]**
   - (b) At the design stage, how could you represent the decision about which pupils to list? **[1]**
   - (c) Describe one coding task that turns this design into a working program. **[1]**
   - (d) For testing, give a pupil record and its expected effect on the list. **[1]**
2. A library registers members, updates contact details, issues books and records returns.
   - (a) Draw a structure diagram for the system. Group related tasks into at least two subsystems and break each into smaller tasks. **[2]**
   - (b) Give one input, one process, one output and one item of storage for issuing a book. **[4]**
   - (c) Write two lines of pseudocode that record a loan by storing `MemberID` in `Borrower[BookIndex]` and then output a confirmation. **[2]**
3. Read this algorithm. Each input is a name.

   ```text
   DECLARE Names : ARRAY[1:6] OF STRING
   DECLARE Index : INTEGER
   FOR Index <- 1 TO 6
       INPUT Names[Index]
   NEXT Index
   FOR Index <- 1 TO 6
       OUTPUT Names[7 - Index]
   NEXT Index
   ```

   - (a) State the overall purpose of the algorithm. **[1]**
   - (b) Describe how the two loops and their array indices achieve this. **[1]**
4. Select or complete the required standard method:
   - (a) Name a method to find a target in an unsorted list. **[1]**
   - (b) Name the sort that uses repeated adjacent comparisons and swaps. **[1]**
   - (c) Write one totalling statement and one conditional counting statement. **[2]**
   - (d) Write pseudocode that finds the maximum, minimum and average of `Values[1:Count]`, where `Count > 0`. **[4]**
5. State why validation is needed. For each independent case, name the check and show whether the sample passes it. **[7]**
   - Value from 1 to 20 inclusive, sample `20`.
   - Exactly eight characters, sample `BK23740`.
   - Integer only, sample `4.5`.
   - A required field, left empty.
   - Two letters followed by three digits, sample `AR305`.
   - Final digit must equal the units digit of the sum of the other digits, sample `4734`.
6. State why verification is needed. Write short pseudocode fragments to check a copied code by (i) visual comparison with the source and (ii) double entry. In each case, repeat until the user or the program confirms a match. **[3]**
7. A faulty flowchart sends valid marks back to input and displays invalid marks. Draw a corrected main chart that calls `ReadMark`, outputs the accepted `Mark` and stops. Draw a separate chart for `ReadMark` that repeatedly inputs the shared integer `Mark` until it is from 0 to 100 inclusive. Use standard symbols and label both decision branches. **[4]**
8. **Python coding practice.** Use pseudocode for exam questions that require it. The caller has already checked the type and passes only integers to `accepted`. The function should accept marks from 0 to 100 inclusive. Before editing, predict and record actual results for `−1, 0, 50, 100, 101`. Fix one boundary at a time. After each change, rerun all five tests and record which failures remain. Submit your corrected code and test record. **[4]**

   ```python
   def accepted(mark):
       return mark > 0 and mark < 100

   for mark in (-1, 0, 50, 100, 101):
       print(mark, accepted(mark))
   ```

**Total: 40 marks**

### Targeted Syllabus Drill Answers

1. (a) Keep the return status and ignore the pupil's favourite sport **[1]**.
   - (b) Draw a decision diamond with a branch that lists the pupil if the slip is missing **[1]**.
   - (c) Implement the decision as an `IF` statement in a programming language **[1]**.
   - (d) For example, enter a record for Jo with the slip marked as returned and expect Jo to be absent from the list **[1]**. Accept an equivalent plan and test.
2. (a) One possible structure is shown below. Group the tasks into suitable subsystems **[1]** and show their individual tasks at the next level **[1]**.

   ```text
   Library
   ├── Membership
   │   ├── Register member
   │   └── Update contact details
   └── Loans
       ├── Issue book
       └── Record return
   ```

   (b) Member ID, checking eligibility, issuing a confirmation and storing the loan record give one example each of input, process, output and storage **[4]**.

   (c) `Borrower[BookIndex] <- MemberID` **[1]**, then `OUTPUT "Loan recorded"` **[1]**.
3. (a) Display the six names in reverse input order **[1]**.
   - (b) The first loop stores the names in positions 1 to 6. As the second loop's index rises from 1 to 6, `7 - Index` reads positions 6 down to 1 **[1]**.
4. (a) Linear search **[1]**.
   - (b) Bubble sort **[1]**.
   - (c) For example, `Total <- Total + Value` **[1]** and `IF Value > 0 THEN Count <- Count + 1 ENDIF` **[1]**.
   - (d) Initialise the maximum and minimum correctly **[1]**, include each value exactly once in the total **[1]**, update both the maximum and minimum correctly **[1]** and calculate `Average <- Total / Count` **[1]**.

   ```text
   Maximum <- Values[1]
   Minimum <- Values[1]
   Total <- 0
   FOR Index <- 1 TO Count
       Total <- Total + Values[Index]
       IF Values[Index] > Maximum
       THEN
           Maximum <- Values[Index]
       ENDIF
       IF Values[Index] < Minimum
       THEN
           Minimum <- Values[Index]
       ENDIF
   NEXT Index
   Average <- Total / Count
   ```

   Starting all three variables at `Values[1]` and processing only the remaining values is equally valid. For a single value, the maximum, minimum and average must all equal that value.
5. Validation rejects input that breaks the stated rules before processing **[1]**. Give one mark for each correct check with its decision **[6]**. **[7]**
   - Range passes at the inclusive upper bound.
   - Length fails because the code has seven characters.
   - Type fails because 4.5 is not an integer.
   - Presence fails because nothing was entered.
   - Format passes with two letters and three digits.
   - Check digit passes because `4 + 7 + 3 = 14`, ending in 4.
6. Verification helps detect data copied inaccurately **[1]**. For the visual check, show the entry and repeat until the user confirms it matches the source **[1]**. For double entry, repeat until two independently entered values agree **[1]**.

   ```text
   REPEAT
       INPUT Code
       OUTPUT Code, " Matches source? Y/N"
       INPUT Reply
   UNTIL Reply = "Y"

   REPEAT
       INPUT FirstCode
       INPUT SecondCode
   UNTIL FirstCode = SecondCode
   ```

7. The main chart needs a subroutine symbol followed by output **[1]**. The separate chart inputs the mark **[1]**, tests both inclusive limits **[1]** and uses labelled branches to repeat on invalid input and return on valid input **[1]**. Reversing the test and both labels is equivalent.
8. Change the lower comparison to `>= 0` **[1]** and the upper to `<= 100` **[1]**. Show the expected and initial results **[1]** and the rerun after each change **[1]**. The corrected function can use `return 0 <= mark <= 100`. This checks only the range. The caller must reject a non-integer such as 4.5 before calling it.

   | Test run | −1 | 0 | 50 | 100 | 101 | Failing cases |
   |---|---|---|---|---|---|---|
   | Expected | False | True | True | True | False | — |
   | Original | False | False | True | False | False | 0, 100 |
   | Lower limit fixed | False | True | True | False | False | 100 |
   | Both fixed | False | True | True | True | False | None |

**Question 7 · Main flowchart**

```mermaid
flowchart LR
    A([Start]) --> B[[ReadMark]]
    B --> C[/OUTPUT Mark/]
    C --> D([Stop])
```

**Question 7 · ReadMark subroutine**

```mermaid
flowchart TD
    A([ReadMark]) --> B[/INPUT Mark/]
    B --> C{"Mark >= 0 AND Mark <= 100?"}
    C -->|No| B
    C -->|Yes| D([Return])
```

---

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- [ ] I do not confuse validation with verification.
- [ ] I distinguish extreme data from the wider set of boundary data.
- [ ] I initialise totals and counters before a loop.
- [ ] I initialise maximum and minimum from real data.
- [ ] I update the loop control variable when using a `WHILE` loop.
- [ ] I use a temporary variable when swapping.
- [ ] I check array bounds and use one indexing convention consistently.
- [ ] I label flowchart decision branches.
- [ ] I trace prompts and outputs as well as variables when required.
- [ ] I answer the actual scenario instead of reproducing a memorised algorithm.

---

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

1. Name the four stages of the program development life cycle. **[4]**
2. State one difference between decomposition and abstraction. **[2]**
3. State one difference between validation and verification. **[2]**
4. State the purpose of a linear search and the purpose of a bubble sort. **[2]**

**Total: 10 marks**

## Quick Check Answers

1. Analysis, design, coding and testing. Suggested allocation: one mark for each. **[4]**
2. Decomposition divides the problem into smaller subsystems **[1]**; abstraction removes irrelevant detail while keeping the features needed by the solution **[1]**. **[2]**
3. Validation checks that data is sensible or follows rules; verification checks that data was entered/copied accurately. **[2]**
4. Linear search finds a target by checking items in sequence; bubble sort repeatedly compares and swaps adjacent items to place data in order. **[2]**

---

## 20-Mark Exam Practice

A running club records eight lap times in whole seconds in the array `LapTime[1:8]`. The input device supplies integers only. The program must accept times from 30 to 180 inclusive and reject all other integers.

1. The club also uses a separate planning tool to predict the total race time for any number of laps at a constant pace. Identify one input, one process and one output for this prediction, then name one detail that can be removed by abstraction. **[4]**
2. Give one normal value, both extreme values and one abnormal value for testing a lap-time input. **[4]**
3. Explain why double entry is verification rather than validation. **[2]**
4. The following algorithm is intended to find the fastest time:

   ```text
   Fastest <- 0
   FOR Index <- 1 TO 8
       IF LapTime[Index] > Fastest
       THEN
           Fastest <- LapTime[Index]
       ENDIF
   NEXT Index
   ```

   Identify two logic errors and state a correction for each. **[4]**
5. Write pseudocode to:
   - input and validate eight lap times
   - calculate their total and average
   - count how many are below 60 seconds
   - output the average and count. **[6]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

1. For example, enter the planned number of laps **[1]**. Multiply this by the predicted time per lap **[1]** and display the predicted total race time **[1]**. Omit an irrelevant detail such as the colour of the running shoes **[1]**. Accept other consistent answers for the prediction. **[4]**
2. A normal value is an integer well inside the range, such as 75. The extremes are 30 and 180. An abnormal input is an integer outside the range, such as 181. **[4]**
3. Double entry compares two versions to check accurate entry **[1]**; it does not check whether the value satisfies a sensible rule **[1]**. **[2]**
4. Zero is below every valid time, so initialise `Fastest` to `LapTime[1]` **[2]**. The comparison currently finds a larger time. Use `<` to keep the smallest **[2]**. Accept an initial value of 180 or 181 when all eight times are checked, as every valid time is at most 180. **[4]**
5. Example solution:

   ```text
   Total <- 0
   Under60 <- 0

   FOR Index <- 1 TO 8
       REPEAT
           INPUT LapTime[Index]
       UNTIL LapTime[Index] >= 30 AND LapTime[Index] <= 180

       Total <- Total + LapTime[Index]
       IF LapTime[Index] < 60
       THEN
           Under60 <- Under60 + 1
       ENDIF
   NEXT Index

   Average <- Total / 8
   OUTPUT Average
   OUTPUT Under60
   ```

   Suggested allocation: initialising total and counter **[1]**; correct eight-item loop **[1]**; valid range loop and storing each input **[1]**; correct total **[1]**; correct conditional count **[1]**; correct average and both outputs **[1]**. **[6]**

---

## Final Revision Checklist

- [ ] I can move from requirements to input-process-output-storage.
- [ ] I can decompose a solution before coding.
- [ ] I can read and write structure diagrams, flowcharts and pseudocode.
- [ ] I can apply all seven standard algorithm methods.
- [ ] I can choose validation, verification and test data precisely.
- [ ] I can complete trace tables without skipping state changes.
- [ ] I can identify, explain and correct algorithm errors.
- [ ] I completed both practice sets without looking at the answers first.
