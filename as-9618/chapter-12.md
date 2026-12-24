# AS 9618 Chapter 12: Software Development

<div class="chapter-meta"><strong>AS 9618 · Paper 2</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: development life cycles; structure charts and state diagrams; testing, faults and maintenance.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

> **Paper 2 focus:** select a suitable development life cycle, document modular designs, plan effective testing, correct faults and classify maintenance.

---

## Syllabus Map

| Syllabus objective | Where it is covered |
|---|---|
| Explain the purpose of a program development life cycle | Purpose of a Development Life Cycle |
| Choose between waterfall, iterative and RAD | Development Life Cycles |
| Explain principles, benefits and drawbacks of each life cycle | Development Life Cycles and Worked Example 1 |
| Understand analysis, design, coding, testing and maintenance | Life-Cycle Stages |
| Explain the purpose of a structure chart | Structure Charts; Quick Check |
| Construct structure charts that decompose a problem and show parameters | Structure Charts and Worked Example 2 |
| Derive equivalent pseudocode from a structure chart | Structure Charts and Worked Example 2 |
| Explain and use state-transition diagrams | State-Transition Diagrams |
| Identify syntax, logic and run-time errors | Program Faults |
| Correct identified errors | Program Faults and Worked Example 3 |
| Select testing methods | Testing Methods |
| Explain test strategies and test plans | Test Strategy, Test Plan and Test Data |
| Choose normal, abnormal and extreme/boundary data | Test Strategy, Test Plan and Test Data |
| Distinguish corrective, adaptive and perfective maintenance | Maintenance |
| Amend an existing program to enhance functionality | Enhancing Existing Programs |

---

## Purpose of a Development Life Cycle

Sources: [9618/22 · May/June 2025 · Q1(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=6).

A **program development life cycle** provides an organised process for moving from a problem to a working, maintainable solution.

It helps a team:

- understand requirements before committing to code
- choose and document a design
- coordinate people and stages
- find faults systematically
- judge progress against planned outputs
- manage later changes

Different projects need different life cycles because requirements, risk, deadlines, user availability and the need for early prototypes vary.

---

## Development Life Cycles

Sources: [9618/22 · May/June 2025 · Q1(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=6); [9618/21 · May/June 2023 · Q5(a)(i), Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=6); [9618/23 · May/June 2022 · Q8(b), Q8(c)](https://bestexamhelp.com/exam/cambridge-international-a-level/computer-science-9618/2022/9618_s22_ms_23.pdf#page=9); [9618/22 · October/November 2021 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w21_ms_22.pdf#page=5).

### Waterfall

Stages are completed mainly in sequence, with one stage's results passed to the next. Earlier work may need revisiting if a later stage exposes a problem.

- Requirements are agreed early, allowing the planned stages to be followed.
- Working software appears relatively late.
- Changing requirements can require completed work to be revised, delaying delivery.

### Iterative

Development proceeds through repeated versions. Each version is reviewed and the feedback is used to improve the next.

- An early version helps users identify changes they need.
- Earlier stages can be revisited as requirements change.
- The plan must allow time and resources for further cycles.

### Rapid Application Development (RAD)

RAD emphasises producing a working prototype early, so the client can review it and clarify requirements before further development.

- The prototype gives users something concrete to evaluate.
- Feedback guides changes to later versions.
- Suitability depends on the time available and the client's involvement.

### Selection rule

Justify the choice using the scenario's requirements: early prototypes, changing requirements, client involvement, problem complexity, team skills and size, and available time, budget and resources.

---

## Life-Cycle Stages

Sources: [9618/22 · October/November 2024 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_22.pdf#page=10); [9618/21 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_21.pdf#page=9); [9618/22 · October/November 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=10); [9618/23 · October/November 2024 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_23.pdf#page=11).

| Stage | Main work | Typical output |
|---|---|---|
| Analysis | establish problem, requirements, constraints, inputs and outputs | requirements specification |
| Design | plan algorithms, modules, interfaces, data and tests | pseudocode, structure chart, test plan |
| Coding | translate design into source code | working modules/source |
| Testing | expose faults and compare results with requirements | test evidence and corrected code |
| Maintenance | correct, adapt or improve after release | revised program/version |

These are stages of work, not necessarily one-directional steps. Iterative and RAD approaches revisit them.

---

## Structure Charts

Sources: [9618/23 · May/June 2024 · Q7(a)(i), Q7(a)(ii), Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_23.pdf#page=11); [9618/23 · May/June 2025 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=11); [9618/22 · October/November 2023 · Q7(a), Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_22.pdf#page=10); [9618/21 · October/November 2024 · Q7(a), Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_21.pdf#page=11); [9618/22 · October/November 2025 · Q7(a), Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=12).

A structure chart shows:

- hierarchical decomposition into modules
- which module calls another
- parameters passed between modules
- selection or repetition annotations where relevant

It does not show the detailed instructions inside each module.

Example:

```text
ProcessOrder
├── GetOrder          ↑ OrderData
├── ValidateOrder     ↓ OrderData   ↑ IsValid
├── ◇ SaveOrder       ↓ OrderData
└── DisplayStatus     ↓ IsValid
```

Read calls from top to bottom. A down arrow passes data to a module and an up arrow returns a result. The diamond means that only valid orders are saved. The status is displayed for every order.

Possible equivalent pseudocode:

```text
OrderData <- GetOrder()
IsValid <- ValidateOrder(OrderData)

IF IsValid = TRUE THEN
    CALL SaveOrder(OrderData)
ENDIF
CALL DisplayStatus(IsValid)
```

### Constructing a structure chart

1. place the controlling module at the top
2. decompose it into direct sub-tasks
3. add lower-level modules only where needed
4. name modules with clear actions
5. label data passed down and results returned
6. check that every required task appears once

---

## State-Transition Diagrams

Sources: [9618/23 · October/November 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=14); [9618/22 · May/June 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=11); [9618/21 · October/November 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=15); [9618/21 · October/November 2023 · Q7](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_21.pdf#page=8); [9618/22 · May/June 2024 · Q7(b)(i), Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_22.pdf#page=10).

A state-transition diagram documents:

- possible states
- events or conditions that trigger a transition
- the next state

Example vending-machine model:

```mermaid
stateDiagram-v2
    [*] --> Waiting
    Waiting --> CreditEntered: money inserted
    CreditEntered --> Dispensing: valid selection
    CreditEntered --> Waiting: cancel / refund
    Dispensing --> Waiting: item delivered
```

This representation is suitable when behaviour depends strongly on the current state.

When constructing one:

- give every state a distinct name
- label transitions with the triggering event/condition
- include all valid exits from each state
- avoid transitions that the rules do not allow

---

## Program Faults

Sources: [9618/23 · May/June 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=10); [9618/22 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_22.pdf#page=8); [9618/21 · May/June 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=3); [9618/22 · May/June 2024 · Q5(a)(i), Q5(a)(ii), Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_22.pdf#page=8); [9618/22 · May/June 2025 · Q2(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=8).

| Error type | Meaning | Example |
|---|---|---|
| Syntax | breaks the language/pseudocode rules | missing `ENDIF` |
| Logic | executes but produces an incorrect result | uses `>` instead of `<` |
| Run-time | fails during execution | division by zero or invalid array index |

Exposing faults means making an existing defect observable. Useful methods include:

- compiling or interpreting to report syntax errors
- dry-running with normal and boundary data to expose wrong state changes
- walkthroughs that inspect each step and assumption
- white-box tests that execute branches and loop paths
- black-box tests that compare actual results with the specification

Correction process:

1. reproduce the fault with a small input
2. identify the first incorrect state or output
3. locate the instruction responsible
4. make the smallest correction
5. rerun the original test
6. run related normal and boundary tests

Avoiding faults:

- refine the algorithm before coding
- use meaningful identifiers and modules
- validate input
- use walkthroughs and dry runs
- test modules and interfaces early

---

## Testing Methods

Sources: [9618/23 · May/June 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_23.pdf#page=10); [9618/21 · May/June 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=7); [9618/21 · October/November 2025 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=6); [9618/23 · May/June 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=5); [9618/21 · May/June 2023 · Q8(c)(i), Q8(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_21.pdf#page=10).

| Method | What it does |
|---|---|
| Dry run | manually follows an algorithm using test data and a trace table |
| Walkthrough | one or more people inspect the design/code step by step |
| White-box testing | selects tests from internal paths, branches and loops |
| Black-box testing | checks inputs and outputs against requirements without using internal code structure |
| Integration testing | checks modules and their interfaces when combined |
| Alpha testing | controlled testing by/with the developer before wider release |
| Beta testing | selected external users test in realistic environments before final release |
| Acceptance testing | customer/user checks whether agreed requirements are satisfied |
| Stub | temporary module that returns a known value or displays a test message so calling code can be tested before the full module exists |

Selection examples:

- test every branch of a validation routine: white-box
- confirm the entire program meets the specification: acceptance
- test data passed from login module to account module: integration
- continue development while a payment service is unfinished: stub

---

## Test Strategy, Test Plan and Test Data

Sources: [9618/22 · October/November 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_22.pdf#page=7); [9618/21 · October/November 2023 · Q5(b)(i), Q5(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_21.pdf#page=7); [9618/22 · May/June 2025 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=8); [9618/21 · May/June 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=10); [9618/21 · October/November 2024 · Q5(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_21.pdf#page=9).

### Test strategy

A test strategy is the high-level approach:

- what levels and methods will be used
- responsibilities
- environments and tools
- entry/exit criteria
- how faults and retests will be recorded

It is needed so the team agrees the scope, responsibilities and completion criteria before isolated test cases are written.

### Test plan

A test plan contains specific cases.

It is needed so each input has a reproducible expected result and the actual result can be recorded consistently.

| Test ID | Purpose | Data | Type | Expected result | Actual result | Pass/fail |
|---|---|---|---|---|---|---|
| T01 | lower valid limit | 1 | extreme/boundary | accepted | | |
| T02 | below lower limit | 0 | abnormal/boundary | rejected | | |

### Test-data types

For valid range 1–100 inclusive:

| Type | Example | Meaning |
|---|---|---|
| normal | 47 | ordinary valid data |
| extreme | 1 or 100 | valid endpoint |
| boundary | 0, 1, 2 and 99, 100, 101 | values on and immediately around limits |
| abnormal | 0, 101 or wrong type | invalid data |

An expected result must be specific enough to decide pass/fail.

---

## Maintenance

Sources: [9618/22 · May/June 2025 · Q1(b)(i), Q1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_22.pdf#page=6); [9618/22 · October/November 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=10); [9618/23 · October/November 2023 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_23.pdf#page=4); [9618/21 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_21.pdf#page=9); [9618/22 · October/November 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_22.pdf#page=4).

A program that currently works still needs maintenance because faults may be discovered, user requirements may change, and hardware, operating systems or data formats may change.

| Type | Purpose | Example |
|---|---|---|
| Corrective | fix an identified fault | repair incorrect tax calculation |
| Adaptive | keep the program working in a changed environment | support a new operating system or file format |
| Perfective | improve functionality, usability or performance | add filtering or reduce response time |

One change may have several effects, but classify it by its primary reason.

Maintenance needs:

- controlled requirements
- regression testing
- updated documentation
- version tracking
- checks that unchanged functions still work

---

## Enhancing Existing Programs

Sources: [9618/23 · October/November 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_23.pdf#page=10); [9618/23 · October/November 2023 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_23.pdf#page=11); [9618/21 · October/November 2025 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=19); [9618/21 · May/June 2025 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_21.pdf#page=14); [9618/22 · October/November 2025 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_22.pdf#page=15); [9618/22 · October/November 2024 · Q8(c), Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_22.pdf#page=12).

When asked to amend a program:

1. state the current behaviour
2. identify the exact new requirement
3. find the smallest affected module/data structure
4. preserve existing correct behaviour
5. add or change logic
6. test the new path
7. rerun existing tests for regression

A library currently blocks a loan when a reader has an overdue item.

```text
Blocked <- OverdueCount > 0
```

A reserved item must now also be blocked if another reader reserved it. The item can be borrowed only if both checks pass.

```text
Blocked <- (OverdueCount > 0) OR ReservedForAnotherReader
```

Test the new path with no overdue items and a reservation for someone else. Then clear the reservation and rerun the original cases. Zero overdue items should allow the loan, and one should still block it.

---

## Worked Example 1 — Choose a Life Cycle

A museum is importing records from several archives. The first archive has missing dates. Each new batch reveals different ways of recording dates, and the curator reviews the rejected records after every import.

**Choose iterative development.** Start with a version that imports complete records and lists exceptions. Review the exceptions with the curator and refine the date rules in each new version. A single design fixed before the first import could miss formats that appear later.

Allow time to rerun earlier batches after each change. For example, accepting a year without a month or day must preserve the full dates that already worked.

---

## Worked Example 2 — Structure Chart to Pseudocode

The input routine returns between 1 and 100 scores. The structure is

```text
CreateReport
├── ReadScores -> Scores, Count
├── CalculateStatistics(Scores, Count) -> Average, Highest
└── DisplayReport(Average, Highest)
```

Equivalent control logic:

```text
CALL ReadScores(Scores, Count)
CALL CalculateStatistics(Scores, Count, Average, Highest)
CALL DisplayReport(Average, Highest)
```

Possible interfaces:

```text
PROCEDURE ReadScores(
    BYREF Scores : ARRAY[1:100] OF INTEGER,
    BYREF Count : INTEGER
)
PROCEDURE CalculateStatistics(
    BYVAL Scores : ARRAY[1:100] OF INTEGER,
    BYVAL Count : INTEGER,
    BYREF Average : REAL,
    BYREF Highest : INTEGER
)
PROCEDURE DisplayReport(BYVAL Average : REAL, BYVAL Highest : INTEGER)
```

The structure chart determines call relationships and data flow; internal algorithms are refined separately.

---

## Worked Example 3 — Expose and Correct a Fault

Faulty average algorithm:

```text
Total <- 0
FOR Index <- 1 TO 5
    Total <- Total + Score[Index]
NEXT Index
Average <- Total / 4
```

The loop totals five scores, but the divisor is four. For scores 10, 20, 30, 40 and 50, the faulty result is 37.5 instead of 30. Use the actual number of scores; do not depend on the final value of a loop-control variable.

Correction:

```text
Average <- Total / 5
```

Tests:

| Data | Purpose | Expected average |
|---|---|---:|
| 10, 20, 30, 40, 50 | normal | 30 |
| 0, 0, 0, 0, 0 | extreme valid values | 0 |
| 100, 100, 100, 100, 100 | extreme valid values | 100 |

A white-box review confirms the loop totals five elements. Black-box tests confirm the observable averages.

---

## Targeted Testing and Maintenance Drill

1. (a) Explain how one testing method exposes a program fault. (b) Explain how one development practice helps prevent a fault. **[2]**
2. For (a)–(i), select a testing method or aid for each task. Explain how to use it, giving one specific check or observation in each case. **[18]**
   - (a) Check that the booking and payment modules agree on the amount due.
   - (b) Let the customer decide whether to sign off the agreed refund requirements.
   - (c) Find the first incorrect running total by hand before coding.
   - (d) Test how the caller handles a declined payment while the payment module is unfinished.
   - (e) Review a refund algorithm with a colleague without running it.
   - (f) Try the near-final app with selected passengers on their own devices.
   - (g) Check a ticket price using only the published fares and the booking screen.
   - (h) Exercise a discount branch that earlier tests missed.
   - (i) Try a new booking screen under developer supervision before external trials.

   (j) Then, for `IF Age >= 18 THEN OUTPUT "Adult" ELSE OUTPUT "Minor"`, give two white-box test values that exercise different branches and state each expected output. **[2]**
3. (a) Two teams are preparing to test a booking app. Propose two decisions for their test strategy. Explain why each must be agreed before testing starts. **[4]**

   (b) A booking must be for 1 to 8 seats inclusive. A trial rejected 0 and 1 seats and accepted 8. Write a test plan with one row per input. Record a test ID, input, expected result, actual result and pass/fail decision for each. Explain how this record helps identify the fault. **[4]**
4. (a) Explain why a working program still needs continuing maintenance. (b) Distinguish corrective maintenance from perfective maintenance. **[2]**
5. (a) Read the code below. Explain its rule and give the discounts for totals of 99 and 100. (b) Amend it so members receive 5% for orders below 100. Preserve the other outcomes. **[2]**

   ```text
   Discount <- 0
   IF Total >= 100 THEN
       Discount <- Total * 0.10
   ENDIF
   ```

6. Explain the purpose of a development life cycle. For each of analysis, design, coding, testing and maintenance, give one activity and a matching output for a booking app. **[6]**
7. In three independent versions of a program, identify the type and cause of each fault. Give a correction and a check that shows it works. **[6]**
   - A. `IF Count > 0` starts a selection with a complete body and `ENDIF`. The translator rejects the first line.
   - B. `Mean <- Total / Count` runs even when a file has no records.
   - C. The program should accept scores of at least 50. It uses `Score > 50`.

**Total: 46 marks**

### Targeted Testing and Maintenance Drill Answers

1. (a) A dry run records each variable change, so comparing with expected values exposes the first wrong update **[1]**. (b) Defining parameter types and order before coding prevents mismatched arguments between modules **[1]**. Accept other methods with an explanation of how they work. **[2]**
2. For (a)–(i), count one mark for a suitable method or aid and one for explaining a specific check or observation. A name alone earns at most one mark per task. **[18]**
   - (a) **Integration testing.** Send a booking for two seats at $12 each and check that the payment module receives $24.
   - (b) **Acceptance testing.** The customer checks the refund for an eligible cancellation against the amount in the contract before signing off.
   - (c) **Dry run.** Trace additions of 3 and 5 from zero. Compare the running total at each step with 3 and then 8.
   - (d) **Stub.** Substitute a module that always returns a decline and check that the caller issues no ticket.
   - (e) **Walkthrough.** Explain each decision to a colleague who checks whether the refund rule covers the final eligible day.
   - (f) **Beta testing.** Passengers make trial bookings and report device-specific problems, such as a hidden confirmation button.
   - (g) **Black-box testing.** Enter a route and ticket type and compare the displayed price with the published fare for that journey.
   - (h) **White-box testing.** Inspect the branch condition, choose data that make it true and check that the discount statement runs.
   - (i) **Alpha testing.** The development team observes an internal trial booking and records any screen failures for correction before external trials.

   (j) For example, `18` → `"Adult"` **[1]** and `17` → `"Minor"` **[1]**. Both branches must be exercised for full marks. **[2]**
3. (a) Assign one team to test the booking-to-payment interface **[1]** so neither team assumes the other will cover it **[1]**. Agree that every failed payment test must pass on retest before release **[1]** so a known payment fault cannot be overlooked at sign-off **[1]**. Other justified strategy decisions are valid. **[4]**

   (b) Count one mark for each complete, correct row **[3]**. Comparing expected and actual outcomes isolates a failure at the valid lower limit, even though the invalid value below it is correctly rejected **[1]**. **[4]**

   | Test ID | Seats | Expected | Actual | Verdict |
   |---|---:|---|---|---|
   | T1 | 0 | Reject | Reject | Pass |
   | T2 | 1 | Accept | Reject | Fail |
   | T3 | 8 | Accept | Accept | Pass |

4. (a) A change in the operating environment can stop a working program from running, so it must be adapted **[1]**. (b) Corrective maintenance fixes a fault. Perfective maintenance improves functionality, usability or performance **[1]**. **[2]**
5. (a) Below 100 there is no discount, so 99 gives 0. At or above 100 the discount is 10%, so 100 gives 10 **[1]**. (b) Preserve that threshold and apply 5% only to members below it **[1]**. **[2]**

   ```text
   IF Total >= 100 THEN
       Discount <- Total * 0.10
   ELSE
       IF IsMember = TRUE THEN
           Discount <- Total * 0.05
       ELSE
           Discount <- 0
       ENDIF
   ENDIF
   ```

6. The life cycle organises the work from agreed needs to supported software so each stage can be checked against the requirements **[1]**. Give one mark for each activity linked to its output **[5]**. **[6]**

   | Stage | Activity and output |
   |---|---|
   | Analysis | Interview staff and record booking requirements |
   | Design | Plan the modules and draw a structure chart |
   | Coding | Implement availability checks in a working module |
   | Testing | Run boundary cases and record expected and actual results |
   | Maintenance | Correct a fault after release and issue a tested update |

7. Give one mark for each classification with its cause and one for each correction with a suitable check. **[6]**
   - A. Syntax error, missing `THEN`. Use `IF Count > 0 THEN` and confirm the selection translates.
   - B. Run-time error, division by zero. Divide only for a positive count. An empty file should give a no-data message without attempting division.
   - C. Logic error, excluding the threshold. Use `Score >= 50` and verify that 50 is accepted.

---

## Java Testing Workshop

Specify expected results before executing a program. This example implements an average for integer observations; negative observations are valid. An empty array has no average and must raise `IllegalArgumentException`. Widen to `double` before division to avoid truncating a fractional mean.

```java
class Ch12JavaTests {
    static double average(int[] observations) {
        if (observations.length == 0) throw new IllegalArgumentException("no observations");
        double total = 0;
        for (int observation : observations) total += observation;
        return total / observations.length;
    }

    public static void main(String[] args) {
        int[][] inputs = {{1, 2}, {-5, -3}, {0}, {100, 100, 100}};
        double[] expected = {1.5, -4.0, 0.0, 100.0};
        int failures = 0;
        for (int index = 0; index < inputs.length; index++) {
            double actual = average(inputs[index]);
            boolean passed = Math.abs(actual - expected[index]) < 0.000001;
            System.out.println(java.util.Arrays.toString(inputs[index]) + " | expected "
                    + expected[index] + " | actual " + actual + " | " + passed);
            if (!passed) failures++;
        }
        try {
            average(new int[0]);
            System.out.println("[] | expected rejection | actual acceptance | false");
            failures++;
        } catch (IllegalArgumentException expectedFailure) {
            System.out.println("[] | expected rejection | actual rejection | true");
        }
        if (failures > 0) throw new AssertionError("Failed tests: " + failures);
    }
}
```

| Fault to introduce during practice | Test that exposes it | Reason |
|---|---|---|
| use integer division for the result | `[1, 2]` → 1.5 | a fractional mean must be preserved |
| divide by one fewer than the count | `[-5, -3]` → −4 | a non-zero total reveals the wrong divisor |
| start the loop at index 1 | `[100, 100, 100]` → 100 | the first observation must be included |
| remove the empty-input check | `[]` → rejection | an undefined average must not appear as a result |

Introduce one fault at a time. The program records all five results before reporting the failure count, so check the indicated row even if an earlier test also fails. Diagnose the cause, restore the correction and rerun the complete set to check for regressions. Passing these cases only demonstrates the behaviours tested.

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- [ ] I link life-cycle choice to scenario evidence.
- [ ] I do not describe waterfall as automatically superior.
- [ ] I keep the official stages distinct.
- [ ] I label structure-chart parameter flow.
- [ ] I distinguish a structure chart from a flowchart.
- [ ] I label state transitions with events/conditions.
- [ ] I distinguish syntax, logic and run-time errors.
- [ ] I select a testing method for a stated reason.
- [ ] I distinguish a strategy from individual test cases.
- [ ] I give expected results in a test plan.
- [ ] I distinguish corrective, adaptive and perfective maintenance.
- [ ] I regression-test unchanged behaviour after an enhancement.

---

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

1. State one benefit and one drawback of waterfall. **[2]**
2. State one difference between iterative development and RAD. **[2]**
3. State the purpose of a structure chart and the purpose of a state-transition diagram. **[2]**
4. Distinguish white-box testing from black-box testing. **[2]**
5. Name the three maintenance types. **[2]**

**Total: 10 marks**

## Quick Check Answers

1. Any linked pair, such as clear staged control/documentation **[1]** but costly late changes or late working software **[1]**. **[2]**
2. Iterative is the general repeated improvement of versions; RAD specifically emphasises rapid/time-boxed prototyping, strong user involvement and reuse/tools. **[2]**
3. A structure chart documents modular hierarchy and parameter flow **[1]**; a state-transition diagram documents states and event-triggered changes **[1]**. **[2]**
4. White-box derives tests from internal paths/logic; black-box tests required input-output behaviour without relying on the internal implementation. **[2]**
5. Corrective, adaptive and perfective. Suggested allocation: one mark for any two correct and two marks for all three correct. **[2]**

---

## 20-Mark Exam Practice

A sports centre is developing an appointment app. Users are available weekly to review prototypes, the interface is modular and the first usable version is needed quickly.

1. Select a suitable development life cycle and justify it with three scenario details. **[4]**
2. The app reads a requested slot code and checks whether a place is available. If it is, the app reserves the slot. Otherwise it offers an alternative for that slot without making a reservation.
   - (a) Construct a structure chart with one controller and four submodules. Label each argument and result and show when each call is made. **[3]**
   - (b) Write the controller pseudocode for your chart, including both outcomes. **[1]**
3. Select a suitable testing method for each purpose:
   - exercise every branch of the validation module
   - test data passed between booking and payment modules
   - selected customers use the near-final app
   - centre management checks agreed requirements. **[4]**
4. A booking quantity must be from 1 to 6 inclusive. Give one normal value, both extreme values and one abnormal boundary value, with expected outcomes. **[4]**
5. For each change after release, identify the type of maintenance and justify it using the reason for the change. **[3]**
   - Members want a shortcut to repeat a previous booking. The existing process works as specified.
   - Cancelling once sometimes releases two places. The team changes the code to release exactly one.
   - A phone update removes the notification service the app used. The team switches services to keep reminders working.
6. The condition `IF Quantity > 1 AND Quantity < 6` is intended to accept the full valid range. State the corrected condition. **[1]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

1. RAD or iterative **[1]**; justification linked to any three of weekly users/feedback, modular interface, rapid prototype/short deadline **[3]**. RAD is the strongest answer when all details are used. **[4]**
2. (a) Show a controller and four calls **[1]**, the slot code and availability result flowing in the correct directions **[1]**, and two mutually exclusive outcomes with the correct conditions **[1]**. (b) The pseudocode must match the chart's calls, arguments and choice of outcome **[1]**.

   ```text
   ProcessRequest
   ├── ReadSlot            ↑ SlotCode
   ├── HasSpace            ↓ SlotCode   ↑ Available
   ├── ◇ Reserve           ↓ SlotCode   [Available]
   └── ◇ OfferAlternative  ↓ SlotCode   [NOT Available]
   ```

   Each diamond marks a conditional call. The condition in brackets selects exactly one of the last two calls.

   ```text
   DECLARE SlotCode : STRING
   DECLARE Available : BOOLEAN
   SlotCode <- ReadSlot()
   Available <- HasSpace(SlotCode)
   IF Available THEN
       CALL Reserve(SlotCode)
   ELSE
       CALL OfferAlternative(SlotCode)
   ENDIF
   ```

   **[4]**
3. White-box; integration; beta; acceptance. **[4]**
4. Normal such as 3, accepted **[1]**; lower extreme 1, accepted **[1]**; upper extreme 6, accepted **[1]**; abnormal boundary 0 or 7, rejected **[1]**. **[4]**
5. Give one mark for each type with its reason. **[3]**
   - Perfective improves convenience by adding a shortcut to a working process.
   - Corrective fixes a fault that released an extra place.
   - Adaptive preserves existing reminders after a change in the phone's software.
6. `IF Quantity >= 1 AND Quantity <= 6`. **[1]**

---

## Final Revision Checklist

- [ ] I can choose and evaluate waterfall, iterative and RAD.
- [ ] I can explain the five program-development stages.
- [ ] I can construct and interpret structure charts with parameters.
- [ ] I can construct and interpret state-transition diagrams.
- [ ] I can select every required testing method.
- [ ] I can produce a test strategy and specific test-plan rows.
- [ ] I can identify/correct errors and classify maintenance.
- [ ] I can enhance a program without breaking existing behaviour.
- [ ] I completed both practice sets before checking the answers.
