# IGCSE 0478 Paper 2 Mixed Review — Set A

> **Original practice paper:** this is an independently written revision resource, not an official Cambridge paper and not copied from a past paper.

---

## Instructions

- Syllabus: **0478, examinations 2026–2028, Version 6**
- Recommended time: **1 hour 45 minutes**
- Total: **75 marks**
- Do not use a calculator.
- Answer all seven questions.
- Spend about **30 minutes** on Question 7.
- Use clear pseudocode unless a question asks for another representation.
- For Question 7, use pseudocode, Python, Visual Basic or Java. Use one language consistently.
- Attempt the complete paper before opening the indicative marking points.

### Coverage Map

| Question | Main topic | Marks |
|---:|---|---:|
| 1 | Algorithm design, validation and testing | 10 |
| 2 | Trace tables and standard methods | 10 |
| 3 | Programming and two-dimensional arrays | 12 |
| 4 | Databases and SQL | 10 |
| 5 | Boolean logic | 10 |
| 6 | File handling and averages | 8 |
| 7 | Integrated programming scenario | 15 |
| **Total** | **Topics 7–10** | **75** |

---

## Question 1 — Problem Analysis and Testing [10]

A parcel locker accepts parcels with a mass from 0.10 kg to 20.00 kg inclusive. The user enters a locker code and a mass in steps of 0.01 kg. The system calculates a charge and displays a collection receipt.

1. Distinguish an input from an output. Give one example of each for this locker. **[2]**
2. Define decomposition. A designer wants to put the charge calculation inside the receipt printer routine. Judge this choice if the tariff changes often. **[2]**
3. Describe how a range check differs from a length check. Illustrate each with the mass or the six-character locker code. **[2]**
4. Choose test data for the mass check. Give a normal value, an abnormal value well outside the range and both boundary pairs. For each pair, label the accepted extreme and the nearest rejected value. **[4]**

---

## Question 2 — Trace Table [10]

The user enters the six non-negative integers `4, 7, 2, 9, 6, 3` in that order. The array `Values[1:6]` is initially empty. The numbers on the left are line references.

```text
01  Total <- 0
02  Count <- 0
03  Maximum <- -1
04  FOR Index <- 1 TO 6
05      OUTPUT "Value ", Index, ":"
06      INPUT Values[Index]
07      IF MOD(Values[Index], 2) = 0
08      THEN
09          Total <- Total + Values[Index]
10          Count <- Count + 1
11      ENDIF
12      IF Values[Index] > Maximum
13      THEN
14          Maximum <- Values[Index]
15      ENDIF
16  NEXT Index
17  OUTPUT Total
18  OUTPUT Count
19  OUTPUT Maximum
```

1. Record the prompt and input from lines 05–06, then the state of all three variables each time line 16 is reached. Fill every cell, even if a value is unchanged. **[6]**

   | Index | Prompt | Values[Index] | Total | Count | Maximum |
   |---:|---|---:|---:|---:|---:|
   | 1 | | | | | |
   | 2 | | | | | |
   | 3 | | | | | |
   | 4 | | | | | |
   | 5 | | | | | |
   | 6 | | | | | |

2. State the three values output by lines 17–19, in order. **[3]**
3. A tester says `Count` can be replaced by the number of inputs. Judge this claim using the trace. **[1]**

---

## Question 3 — Programming with Arrays [12]

A museum records attendance at three exhibitions over five days. The global array `Visitors[1:3, 1:5]` uses rows for exhibitions and columns for days. Each input is an integer.

1. Write pseudocode to enter the 15 counts **one day at a time**. Reject and re-enter counts outside 0 to 200 inclusive. **[4]**
2. Write a function `DayTotal` that takes a day number and returns the total across all three exhibitions on that day. **[4]**
3. Use the function to find the highest daily total. Output **every day number** that reaches this total, once each in ascending order. **[4]**

---

## Question 4 — Database and SQL [10]

The table `Visits` stores:

| VisitID | VisitorName | Age | Member | Cost | VisitDate |
|---|---|---:|---|---:|---|
| V101 | Lin | 17 | TRUE | 4.50 | 03/06/2026 |
| V102 | Omar | 20 | FALSE | 8.00 | 04/06/2026 |
| V103 | Theo | 19 | FALSE | 4.00 | 04/06/2026 |
| V104 | Sara | 31 | TRUE | 5.50 | 05/06/2026 |
| V105 | Mei | 16 | FALSE | 6.00 | 05/06/2026 |

1. State the two requirements for a field to be a primary key. **[2]**
2. Distinguish an integer from a Boolean. Name the field that uses each type. **[2]**
3. Write a query to display `VisitorName` and `Cost` for non-members younger than 20, ordered from highest to lowest cost. **[4]**
4. A report must count visits by members. Judge the proposal `SELECT COUNT(Member) FROM Visits;` without a filter. Give the corrected query. **[2]**

---

## Question 5 — Boolean Logic [10]

The output is:

```text
Q = (A XOR B) AND (NOT C)
```

1. For each of the three gates in this expression, state the input condition that gives a 1 output. **[3]**
2. Complete both intermediate columns and the final output column for all eight rows. **[4]**

   | A | B | C | A XOR B | NOT C | Q |
   |---:|---:|---:|---:|---:|---:|
   | 0 | 0 | 0 | | | |
   | 0 | 0 | 1 | | | |
   | 0 | 1 | 0 | | | |
   | 0 | 1 | 1 | | | |
   | 1 | 0 | 0 | | | |
   | 1 | 0 | 1 | | | |
   | 1 | 1 | 0 | | | |
   | 1 | 1 | 1 | | | |

3. A selector must activate only when exactly one button is pressed and the safety switch is off. Two changes are proposed separately: replace XOR with OR, or remove the safety test. Judge each change with a counterexample and recommend a design. **[3]**

---

## Question 6 — File Handling [8]

The file `readings.txt` contains one valid real temperature on each line. The number of lines is not known. The file may be empty.

For this question, `EOF(FileName)` returns TRUE when the open file has no unread lines. It is TRUE immediately for an empty file and becomes TRUE just after the last line is read. Testing it does not consume a line.

1. State why a file is needed rather than storing the readings only in variables while the program is running. **[1]**
2. Write pseudocode to:
   - open the file
   - read every temperature
   - calculate the total and count
   - close the file
   - if at least one value was read, write the average to `summary.txt` and close that file. **[6]**
3. Would it be safe to move the only end-of-file test after the first read? Justify your decision. **[1]**

---

## Question 7 — Integrated Programming Scenario [15]

A small library stores 20 unique book codes in `BookCode[1:20]`; none is `"END"`. The matching Boolean value in `Available[1:20]` is `TRUE` when that book can be borrowed.

Write one complete solution that:

- inputs a member code and rejects an empty value
- repeatedly inputs a requested book code
- stops when `"END"` is entered or three books have been borrowed
- uses a linear search to find each requested code
- if the code is found and the book is available:
  - changes its availability to `FALSE`
  - increases the number borrowed
  - displays `"Loan recorded"`
- displays `"Not available"` when the code exists but is already unavailable
- displays `"Code not found"` when the code is absent
- outputs the final number of books borrowed

Use pseudocode, Python, Visual Basic or Java. Use clear identifiers and comments to explain important decisions. **[15]**

---

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [10]

1. Input supplies data to a system and output reports a result **[1]**. An example pair is mass entered and charge displayed **[1]**. **[2]**
2. Decomposition divides a problem into smaller, manageable parts **[1]**. Keep pricing separate so a tariff change can be tested without changing receipt printing, or justify an equivalent decision **[1]**. **[2]**
3. A range check compares a value with permitted limits, e.g. 0.10 to 20.00 inclusive **[1]**. A length check counts characters, e.g. exactly six in the code **[1]**. **[2]**
4. Normal, e.g. `5.00` kg **[1]**. Abnormal, e.g. `25.00` kg **[1]**. Lower pair, `0.10` accepted and `0.09` rejected **[1]**. Upper pair, `20.00` accepted and `20.01` rejected **[1]**. Each pair needs both outcomes. **[4]**

---

<span id="question-2-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [10]

1.

   | Index | Prompt | Values[Index] | Total | Count | Maximum |
   |---:|---|---:|---:|---:|---:|
   | 1 | `Value 1:` | 4 | 4 | 1 | 4 |
   | 2 | `Value 2:` | 7 | 4 | 1 | 7 |
   | 3 | `Value 3:` | 2 | 6 | 2 | 7 |
   | 4 | `Value 4:` | 9 | 6 | 2 | 9 |
   | 5 | `Value 5:` | 6 | 12 | 3 | 9 |
   | 6 | `Value 6:` | 3 | 12 | 3 | 9 |

   Correct prompts throughout **[1]**, correct inputs in order **[1]**, totals **[1]**, counts **[1]**, maximum for rows 1–3 **[1]**, maximum for rows 4–6 **[1]**. **[6]**
2. `12`, `3`, `9`, one mark for each correct position. **[3]**
3. Reject the claim. Only three of the six inputs pass the even-number test on line 07, so line 10 runs three times **[1]**. **[1]**

---

<span id="question-3-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [12]

1. Example:

   ```text
   FOR Day <- 1 TO 5
       FOR Exhibition <- 1 TO 3
           REPEAT
               INPUT Visitors[Exhibition, Day]
           UNTIL Visitors[Exhibition, Day] >= 0
                 AND Visitors[Exhibition, Day] <= 200
       NEXT Exhibition
   NEXT Day
   ```

   Complete one day at a time for all five days **[1]**. Read all three exhibitions into the correct column for each day **[1]**. Test both inclusive bounds **[1]** and repeat the same entry until valid **[1]**. **[4]** A single loop over `I` from 0 to 14 also works with `Day <- DIV(I, 3) + 1` and `Exhibition <- MOD(I, 3) + 1`.

2. Define the function before the main program.

   ```text
   FUNCTION DayTotal(DayNumber : INTEGER) RETURNS INTEGER
       DECLARE Exhibition : INTEGER
       DECLARE Total : INTEGER
       Total <- 0
       FOR Exhibition <- 1 TO 3
           Total <- Total + Visitors[Exhibition, DayNumber]
       NEXT Exhibition
       RETURN Total
   ENDFUNCTION
   ```

   Correct function header **[1]**, fresh total **[1]**, sum all three rows of the chosen column **[1]**, return the total **[1]**. **[4]**

3. Example:

   ```text
   DECLARE Totals : ARRAY[1:5] OF INTEGER
   Highest <- -1
   FOR Day <- 1 TO 5
       Totals[Day] <- DayTotal(Day)
       IF Totals[Day] > Highest
       THEN
           Highest <- Totals[Day]
       ENDIF
   NEXT Day

   FOR Day <- 1 TO 5
       IF Totals[Day] = Highest
       THEN
           OUTPUT Day
       ENDIF
   NEXT Day
   ```

   Use `DayTotal` for all days **[1]**. Find the maximum even if all totals are zero **[1]**. Select exactly the days tied at the final maximum **[1]** and output all of their day numbers once in ascending order **[1]**. Recalculating the totals on a second pass also works. **[4]**

   For daily totals of `120, 450, 60, 450, 450` the output is `2, 4, 5`. If all totals are zero, all five days qualify.

---

<span id="question-4-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 4 Indicative Marking Points [10]

1. The field must uniquely identify a record **[1]** and must never be null **[1]**. For example, use a required, unique `VisitID`. **[2]**
2. An integer stores a whole number, e.g. `Age` **[1]**. A Boolean stores TRUE or FALSE, e.g. `Member` **[1]**. **[2]**
3.

   ```sql
   SELECT VisitorName, Cost
   FROM Visits
   WHERE Member = FALSE AND Age < 20
   ORDER BY Cost DESCENDING;
   ```

   Correct selected fields **[1]**, table **[1]**, both conditions joined by `AND` **[1]**, descending cost order **[1]**. **[4]**

   The result is Mei at 6.00 followed by Theo at 4.00. Omar is exactly 20 and must be excluded. Only the ordering clause guarantees the requested order.

4. Reject it because FALSE is a non-null value, so all five visits would be counted **[1]**. Use `SELECT COUNT(VisitID) FROM Visits WHERE Member = TRUE;` to count only the two member visits **[1]**. **[2]**

---

### Question 5 Indicative Marking Points [10]

1. XOR requires exactly one input set to 1 **[1]**. NOT requires a 0 input **[1]**. AND requires both inputs set to 1 **[1]**. **[3]**
2.

   | A | B | C | A XOR B | NOT C | Q |
   |---:|---:|---:|---:|---:|---:|
   | 0 | 0 | 0 | 0 | 1 | 0 |
   | 0 | 0 | 1 | 0 | 0 | 0 |
   | 0 | 1 | 0 | 1 | 1 | 1 |
   | 0 | 1 | 1 | 1 | 0 | 0 |
   | 1 | 0 | 0 | 1 | 1 | 1 |
   | 1 | 0 | 1 | 1 | 0 | 0 |
   | 1 | 1 | 0 | 0 | 1 | 0 |
   | 1 | 1 | 1 | 0 | 0 | 0 |

   Correct `A XOR B` column **[1]** and correct `NOT C` column **[1]**. For `Q`, award one mark for all four correct outputs when `A = 0` **[1]** and one for all four when `A = 1` **[1]**. Mark each column or group independently. **[4]**
3. Reject OR because `110` would activate with both buttons pressed **[1]**. Reject removing the safety test because `101` would activate with the switch on **[1]**. Keep the original because it enforces both conditions, activating only for `010` and `100` **[1]**. Accept equivalent reasoning. **[3]**

---

<span id="question-6-mark-scheme-8" class="legacy-anchor" aria-hidden="true"></span>

### Question 6 Indicative Marking Points [8]

1. A file stores the readings persistently, so they remain available after the program ends / can be processed in a later run. **[1]**

2. Example:

   ```text
   Total <- 0
   Count <- 0

   OPENFILE "readings.txt" FOR READ

   WHILE NOT EOF("readings.txt") DO
       READFILE "readings.txt", Temperature
       Total <- Total + Temperature
       Count <- Count + 1
   ENDWHILE

   CLOSEFILE "readings.txt"

   IF Count > 0
   THEN
       Average <- Total / Count
       OPENFILE "summary.txt" FOR WRITE
       WRITEFILE "summary.txt", Average
       CLOSEFILE "summary.txt"
   ENDIF
   ```

   Initialise total/count and open the input file for reading **[1]**; loop while another line is available, including an equivalent end-of-file test **[1]**; read each value **[1]**; total and count correctly **[1]**; close the input file and guard against division by zero **[1]**; open `summary.txt` for writing, write the average and close it **[1]**. **[6]**
3. No. An empty file would be read before the program could detect that no line is available. **[1]**

---

<span id="question-7-mark-scheme-15" class="legacy-anchor" aria-hidden="true"></span>

### Question 7 Indicative Marking Points [15]

Example pseudocode:

```text
CONSTANT MaxLoans <- 3

FUNCTION FindBook(Code : STRING) RETURNS INTEGER
    DECLARE Position : INTEGER
    FOR Position <- 1 TO 20
        IF BookCode[Position] = Code
        THEN
            RETURN Position
        ENDIF
    NEXT Position
    RETURN 0
ENDFUNCTION

Borrowed <- 0
REPEAT
    INPUT MemberCode
UNTIL LENGTH(MemberCode) > 0

INPUT RequestedCode
WHILE RequestedCode <> "END" AND Borrowed < MaxLoans DO
    Index <- FindBook(RequestedCode)
    // Check for a missing book before indexing Available.
    IF Index = 0
    THEN
        OUTPUT "Code not found"
    ELSE
        IF Available[Index] = TRUE
        THEN
            Available[Index] <- FALSE
            Borrowed <- Borrowed + 1
            OUTPUT "Loan recorded"
        ELSE
            OUTPUT "Not available"
        ENDIF
    ENDIF
    // No further input is needed once the borrowing limit is reached.
    IF Borrowed < MaxLoans
    THEN
        INPUT RequestedCode
    ENDIF
ENDWHILE

OUTPUT Borrowed
```

Assess this response using the [IGCSE scenario levels](../exam-technique.md#igcse-15-mark-scenario-assessment): AO2 /9 and AO3 /6.

Look for evidence of: non-empty member input; both stopping conditions; a bounded search; matched book/availability arrays; separate absent/unavailable outcomes; updates only after a successful loan; final count. Use these requirements to judge completeness, not as an additive point scheme.

For example, a solution with a working search, state update and count but no member check or three-loan limit might reach AO2 6/9 for its methods and AO3 4/6 if the working parts are clearly named and partly commented. The missing checks leave two required behaviours incomplete. Judge each area independently.

The following Python version uses the same data and decisions. Arrays must already contain twenty corresponding entries. Save the block as a file and run it to check invalid member input, absent and unavailable codes, the three-loan limit and immediate termination.

```python
def borrow_books(book_codes, available, read=input, write=print):
    if len(book_codes) != 20 or len(available) != 20:
        raise ValueError("twenty matching entries required")
    # Validate the member before accepting any borrowing requests.
    member_code = read("Member code: ")
    while len(member_code) == 0:
        member_code = read("Member code: ")
    borrowed = 0
    while borrowed < 3:
        requested = read("Book code or END: ")
        if requested == "END":
            break
        # Keep the matched index to access the corresponding availability.
        found_index = -1
        for index in range(20):
            if book_codes[index] == requested:
                found_index = index
                break
        if found_index == -1:
            write("Code not found")
        elif not available[found_index]:
            write("Not available")
        else:
            # Only successful loans change the arrays and the limit counter.
            available[found_index] = False
            borrowed += 1
            write("Loan recorded")
    write(borrowed)
    return borrowed


if __name__ == "__main__":
    codes = ["B" + str(index) for index in range(20)]
    available = [True] * 20
    entries = iter(["", "M1", "missing", "B0", "B0", "B1", "B2"])
    output = []
    assert borrow_books(codes, available, lambda prompt: next(entries), output.append) == 3
    assert output == ["Code not found", "Loan recorded", "Not available",
                      "Loan recorded", "Loan recorded", 3]
    assert available == [False, False, False] + [True] * 17
    entries = iter(["M2", "END"])
    output = []
    assert borrow_books(codes, available, lambda prompt: next(entries), output.append) == 0
    assert output == [0]
    available = [True] * 20
    entries = iter(["M", "B19", "END"])
    output = []
    assert borrow_books(codes, available, lambda prompt: next(entries), output.append) == 1
    assert output == ["Loan recorded", 1]
    assert available == [True] * 19 + [False]
    print("Borrowing tests passed")
```

Call `borrow_books(book_codes, available)` with your preloaded arrays to use interactive input. Equivalent correct solutions in an allowed language are also valid; assess the logic, completeness and clarity of the whole response.

---

## Result Review

| Score | Interpretation | Next action |
|---:|---|---|
| 60–75 | Secure across most Paper 2 objectives | redo only lost-mark sections under time |
| 45–59 | Functional but inconsistent | revisit the two weakest chapters, then retry |
| 30–44 | Important gaps remain | redo worked examples before another full paper |
| 0–29 | Foundations are not yet secure | study Chapters 7–10 in order before retesting |

Do not treat the band as a predicted examination grade. Use it only to choose the next revision action.

**Total: 75 marks**
