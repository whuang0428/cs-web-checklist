# IGCSE 0478 Chapter 10: Boolean Logic

<div class="chapter-meta"><strong>IGCSE 0478 · Paper 2</strong><span>0478 · 2026–2028 · Version 6</span></div>

## Official Syllabus Checklist

Revise: logic gates; Boolean expressions; truth tables; circuits and problem statements.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

> **Paper 2 focus:** move accurately between a problem statement, logic-gate circuit, Boolean expression and truth table.

---

## Syllabus Map

| Objective | Where it is covered |
|---|---|
| Recognise standard symbols for NOT, AND, OR, NAND, NOR and XOR/EOR | Standard Logic Gates |
| State the function of each gate | Standard Logic Gates; Gate Functions and Truth Tables |
| Create a circuit from a problem, expression or truth table | Moving Between Representations; Worked Example 1 — Expression to Truth Table |
| Complete a truth table from a problem, expression or circuit | Building Truth Tables; Moving Between Representations; Worked Example 1 — Expression to Truth Table |
| Write an expression from a problem, circuit or truth table | Moving Between Representations; Worked Example 1 — Expression to Truth Table |
| Work with up to three inputs and one output | Worked Examples and practice sections |

---

## Standard Logic Gates

Sources: [0478/22 · May/June 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=11); [0478/23 · May/June 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=15); [0478/21 · October/November 2025 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=10); [0478/23 · May/June 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=4); [0478/23 · October/November 2024 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_23.pdf#page=4).


![Standard symbols for NOT, AND, OR, NAND, NOR and XOR gates](../assets/logic-gates.svg)

Important symbol details:

- `NOT` is a triangle with a small inversion circle at the output.
- `NAND` is an `AND` gate with an inversion circle.
- `NOR` is an `OR` gate with an inversion circle.
- `XOR` or `EOR` looks like `OR` with one extra curved line at the input side.
- `NOT` has one input; each other required gate has two inputs.

In an exam, draw the standard shape rather than a rectangle containing the gate name.

---

## Gate Functions and Truth Tables

Sources: [0478/23 · October/November 2023 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=7); [0478/23 · October/November 2023 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=8); [0478/22 · May/June 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=11); [0478/23 · May/June 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=15); [0478/21 · October/November 2025 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=10).


### NOT

`NOT` reverses its input.

| A | NOT A |
|---:|---:|
| 0 | 1 |
| 1 | 0 |

### Two-input gates

| A | B | AND | OR | NAND | NOR | XOR/EOR |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

Meanings:

- `AND`: 1 only when both inputs are 1
- `OR`: 1 when at least one input is 1
- `NAND`: the inverse of `AND`
- `NOR`: the inverse of `OR`
- `XOR/EOR`: 1 when the two inputs are different

`OR` includes the case where both inputs are 1. `XOR` does not.

---

## Building Truth Tables

Sources: [0478/22 · February/March 2025 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=16); [0478/21 · May/June 2023 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_21.pdf#page=12); [0478/23 · May/June 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_23.pdf#page=11); [0478/21 · May/June 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=13); [0478/23 · May/June 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_23.pdf#page=5).


For `n` inputs, a complete truth table contains `2^n` input combinations.

| Inputs | Rows |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |

For three inputs, use a systematic order:

| A | B | C |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |
| 1 | 1 | 1 |

Use intermediate columns for gates or sub-expressions to check your working. Complete every requested final output: the cited mark schemes award truth-table marks according to correct outputs, so extra working does not guarantee marks.

---

## Moving Between Representations

### Expression to circuit

Sources: [0478/22 · February/March 2025 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_22.pdf#page=15); [0478/22 · October/November 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_22.pdf#page=14); [0478/21 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=12); [0478/21 · May/June 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_21.pdf#page=11); [0478/22 · October/November 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_22.pdf#page=8).


For:

```text
Q = (A AND B) OR (NOT C)
```

build it in the written order:

1. connect `A` and `B` to an `AND` gate
2. connect `C` to a `NOT` gate
3. connect both intermediate outputs to an `OR` gate
4. label the final output `Q`

```mermaid
flowchart LR
    A[A] --> G1[AND]
    B[B] --> G1
    C[C] --> G2[NOT]
    G1 --> G3[OR]
    G2 --> G3
    G3 --> Q[Q]
```

The Mermaid diagram shows connectivity. In an exam response, replace the labelled boxes with the standard gate symbols introduced under Standard Logic Gates.

### Circuit to expression

Sources: [0478/21 · October/November 2024 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_21.pdf#page=6); [0478/21 · October/November 2023 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_21.pdf#page=6).


Label intermediate outputs:

```text
X = A NAND B
Y = NOT C
Q = X OR Y
```

Then substitute only if needed:

```text
Q = (A NAND B) OR (NOT C)
```

### Problem statement to expression

Sources: [0478/23 · May/June 2025 · Q7(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_23.pdf#page=16); [0478/22 · May/June 2025 · Q8(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_22.pdf#page=11); [0478/22 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_22.pdf#page=8); [0478/21 · October/November 2025 · Q4(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_21.pdf#page=9); [0478/23 · October/November 2025 · Q4(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_23.pdf#page=8).


Translate one condition at a time.

> A warning sounds when the door is open or the window is open, and the system is not in maintenance mode.

Let:

- `D = 1` when the door is open
- `W = 1` when the window is open
- `M = 1` when maintenance mode is active

Then:

```text
Q = (D OR W) AND (NOT M)
```

Brackets preserve the grouping in the problem.

### Truth table to circuit

Sources: [0478/23 · October/November 2023 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=7); [0478/23 · October/November 2023 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_23.pdf#page=8); [0478/21 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=12); [0478/21 · May/June 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_21.pdf#page=13).

**Syllabus-based method:** constructing a circuit from a truth table is required, but the steps below are a revision method rather than a quoted marking sequence. The related 2023 question identifies gates and completes their truth tables from descriptions; the 2024 question builds a circuit and truth table from an expression. Neither asks for a complete circuit from a supplied truth table.


First identify a familiar pattern:

- output 1 only for `11` suggests `AND`
- output 1 for every row except `00` suggests `OR`
- output 1 when inputs differ suggests `XOR`
- the inverse patterns suggest `NAND` or `NOR`

For a multi-gate table, use intermediate conditions rather than guessing from the final column.

---

## Worked Example 1 — Expression to Truth Table

Complete the truth table for:

```text
Q = (A AND (NOT B)) OR C
```

Create columns in gate order:

| A | B | C | NOT B | A AND (NOT B) | Q |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 1 |

Check:

- whenever `C = 1`, the final `OR` makes `Q = 1`
- when `C = 0`, `Q` is 1 only for `A = 1` and `B = 0`

---

## Worked Example 2 — Scenario to Circuit

A greenhouse fan runs when:

- temperature is high, `T = 1`
- and either humidity is high, `H = 1`, or manual override is active, `M = 1`

Expression:

```text
Fan = T AND (H OR M)
```

Circuit construction:

1. connect `H` and `M` to an `OR` gate
2. connect that result and `T` to an `AND` gate
3. label the output `Fan`

```mermaid
flowchart LR
    H[H] --> G1[OR]
    M[M] --> G1
    G1 --> G2[AND]
    T[T] --> G2
    G2 --> F[Fan]
```

Truth table:

| T | H | M | H OR M | Fan |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

The output cannot be 1 when `T = 0`, regardless of the other inputs.

---

## Worked Example 3 — Circuit to a Complete Truth Table

Read this gate diagram from left to right. The input `B` branches to both of the first two gates.

```mermaid
flowchart LR
    A[A] --> N[NAND]
    B[B] --> N
    B --> R[NOR]
    C[C] --> R
    N -->|X| F[AND]
    R -->|Y| F
    F --> Q[Q]
```

Write the output of each gate before filling in the table.

```text
X = A NAND B
Y = B NOR C
Q = X AND Y
```

For `A = 1`, `B = 0`, `C = 0`:

1. `A AND B = 0`, so `X = 1`
2. `B OR C = 0`, so `Y = 1`
3. `X AND Y = 1`, so `Q = 1`

Complete every input combination rather than testing only convenient cases:

| A | B | C | X = A NAND B | Y = B NOR C | Q |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 |

Do not replace the given network with a simplified alternative when the task asks you to reproduce the stated circuit. Follow each gate exactly.

---

## Worked Example 4 — Truth Table to Expression and Circuit

The output is 1 for exactly two input combinations:

| A | B | C | Q |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 0 |

Write one condition for each row where `Q = 1`, then join the conditions with `OR`:

```text
Q = ((NOT A) AND B AND C) OR (A AND (NOT B) AND C)
```

To keep every required gate to two inputs, build each three-part condition in stages:

```text
X = (NOT A) AND B
P = X AND C
Y = A AND (NOT B)
R = Y AND C
Q = P OR R
```

The circuit therefore uses two `NOT` gates, four two-input `AND` gates and one two-input `OR` gate. This direct construction preserves the given truth table; do not simplify it unless the question asks you to.

---

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- [ ] I can identify the gates with an inverted output from their symbols.
- [ ] I can distinguish the `OR` and `XOR/EOR` symbols.
- [ ] I can name the input pair for which `OR` and `XOR` give different outputs.
- [ ] I include all 4 or 8 input combinations.
- [ ] I use intermediate columns in gate order.
- [ ] I label every input, intermediate output and final output.
- [ ] I use brackets to show grouping in expressions.
- [ ] I draw standard symbols rather than labelled rectangles in exam answers.
- [ ] I use no more than the stated inputs and one final output.
- [ ] I do not simplify a circuit when the task says not to.

---

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

1. Give the two outputs of `NOT` for inputs 1 then 0. For each of `AND`, `NAND` and `NOR`, give the four outputs in input order `10, 00, 11, 01`. **[4]**
2. Using the same four input pairs in that order, give the outputs of `OR` and of `XOR`. **[2]**
3. Name the gates P, Q and R in the top row and S, T and U in the bottom row. **[2]**

   ![P has a curved input edge, pointed output and output circle. Q is D-shaped. R is a triangle with an output circle. S has an extra input curve and a pointed output. T is D-shaped with an output circle. U has a single curved input edge and a pointed output.](../assets/ig-gate-identification.svg)

4. Write an expression for: “The lamp is on when switch A is on and switch B is not on.” **[2]**

**Total: 10 marks**

## Quick Check Answers

1. `NOT: 01`, `AND: 0010`, `NAND: 1101`, `NOR: 0100`. One mark per complete sequence in the given order. **[4]**
2. `OR: 1011` **[1]** and `XOR: 1001` **[1]**. Only the pair `11` gives different outputs. **[2]**
3. P = `NOR`, Q = `AND`, R = `NOT` **[1]**. S = `XOR` (EOR), T = `NAND`, U = `OR` **[1]**. Give one mark per correct row. Compare P with U and T with Q to spot the inversion circles. S has an extra input curve compared with U. **[2]**
4. `Lamp = A AND (NOT B)`. **[2]**

---

## 20-Mark Exam Practice

1. The expression is `Q = (A OR B) AND (NOT C)`.
   - draw the circuit using standard gate symbols **[2]**
   - complete the final output column for all eight input combinations **[2]**

2. Use this circuit:

   ![Inputs A and B enter a NAND gate; its output X and input C enter an OR gate to produce Q](../assets/logic-circuit-nand-or.svg)

   - write the Boolean expression for `Q` **[1]**
   - complete the truth table, including the intermediate column `X` **[3]**

3. An alarm sounds when both the door is open (`D = 1`) and the system is armed (`A = 1`). A manual test (`T = 1`) must also sound the alarm even when the door is closed or the system is disarmed.
   - write the Boolean expression **[1]**
   - draw the circuit using standard gate symbols **[2]**
   - complete the final output column for all eight input combinations in `DAT` order **[2]**
   - a faulty circuit requires the door to be open even for a manual test. In which two input rows does this change the output? **[1]**

4. Use the following truth table:

   | A | B | C | Q |
   |---:|---:|---:|---:|
   | 0 | 0 | 0 | 0 |
   | 0 | 0 | 1 | 1 |
   | 0 | 1 | 0 | 0 |
   | 0 | 1 | 1 | 0 |
   | 1 | 0 | 0 | 0 |
   | 1 | 0 | 1 | 0 |
   | 1 | 1 | 0 | 1 |
   | 1 | 1 | 1 | 0 |

   - write a Boolean expression that reproduces the table without simplification **[3]**
   - draw the corresponding circuit using only one-input `NOT` gates and two-input gates **[3]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

1. Connect `A` and `B` to an `OR` gate; connect `C` to a `NOT` gate; connect both results to an `AND` gate **[2]**. In row order `000` to `111`, the output column is `0, 0, 1, 0, 1, 0, 1, 0`; suggested allocation: one mark for each correct half-column **[2]**. **[4]**

2. `Q = (A NAND B) OR C` **[1]**.

   | A | B | C | X = A NAND B | Q = X OR C |
   |---:|---:|---:|---:|---:|
   | 0 | 0 | 0 | 1 | 1 |
   | 0 | 0 | 1 | 1 | 1 |
   | 0 | 1 | 0 | 1 | 1 |
   | 0 | 1 | 1 | 1 | 1 |
   | 1 | 0 | 0 | 1 | 1 |
   | 1 | 0 | 1 | 1 | 1 |
   | 1 | 1 | 0 | 0 | 0 |
   | 1 | 1 | 1 | 0 | 1 |

   Correct `X` column **[1]**; correct first and second halves of `Q` **[2]**. **[4]**

3. `Alarm = (D AND A) OR T` **[1]**. Connect `D` and `A` to an AND gate **[1]** and its output and `T` to an OR gate **[1]**. In `DAT` order from 000 to 111 the two halves are `0, 1, 0, 1` **[1]** and `0, 1, 1, 1` **[1]**. The faulty output falls from 1 to 0 in rows `001` and `011` because the test is active with the door closed **[1]**. **[6]**

4. The two rows giving 1 are `001` and `110`. The expression is `Q = ((NOT A) AND (NOT B) AND C) OR (A AND B AND (NOT C))`. Each correct row condition earns one mark **[2]** and combining them with OR earns one **[1]**. For the circuit, generate the inverses of A, B and C **[1]**. Build each condition with two successive two-input AND gates **[1]**. Join their outputs using OR **[1]**. **[6]**

---

## Final Revision Checklist

- [ ] I can draw and identify all six standard gate symbols.
- [ ] I can state every gate's output condition.
- [ ] I can build complete two-input and three-input truth tables.
- [ ] I can work from gate to gate using intermediate columns.
- [ ] I can translate a scenario into an expression and circuit.
- [ ] I can translate a circuit into an expression and truth table.
- [ ] I completed both practice sets without looking at the answers first.
