# IGCSE 0478 Paper 2 Mixed Review — Set B

> **Original practice paper:** an independent second set for timed retesting. It does not reproduce official questions or mark schemes.

## Instructions

- Syllabus: **0478, examinations 2026–2028, Version 6**
- Recommended time: **1 hour 45 minutes**
- Total: **75 marks**
- Do not use a calculator.
- Answer all seven questions.
- Reserve about **30 minutes** for Question 7.
- Use pseudocode for coding answers; Question 7 may instead be answered in Python, Visual Basic or Java. Use one language consistently.
- Complete this set without referring to Set A.

### Coverage Map

| Question | Main topic | Marks |
|---:|---|---:|
| 1 | Problem analysis, validation and testing | 8 |
| 2 | Trace tables and bubble sort | 10 |
| 3 | Two-dimensional arrays and functions | 12 |
| 4 | Database structure and SQL | 10 |
| 5 | Boolean logic | 10 |
| 6 | Strings, files and maintainability | 10 |
| 7 | Integrated programming scenario | 15 |
| **Total** | **Topics 7–10** | **75** |

---

## Question 1 — Design and Testing [8]

A bicycle-hire kiosk inputs a bicycle code, hire duration in whole hours from 1 to 8 inclusive and whether a helmet is required. It calculates a charge and displays a confirmation.

1. Define input and output. Give an input and its related output for this kiosk. **[3]**
2. What is a program module? Should a change to helmet charges require rewriting the duration check? Justify your answer. **[2]**
3. A tester uses only 4 hours and 8 hours and says that this proves the upper limit works. Classify each test and assess the claim with another test. **[3]**

---

## Question 2 — Bubble Sort Trace [10]

The array begins as:

```text
Scores = [41, 27, 35, 18, 40]
```

The following code performs an ascending bubble sort.

```text
Upper <- 5
Swapped <- TRUE

WHILE Upper > 1 AND Swapped = TRUE DO
    Swapped <- FALSE
    FOR Index <- 1 TO Upper - 1
        IF Scores[Index] > Scores[Index + 1]
        THEN
            Temp <- Scores[Index]
            Scores[Index] <- Scores[Index + 1]
            Scores[Index + 1] <- Temp
            Swapped <- TRUE
        ENDIF
    NEXT Index
    Upper <- Upper - 1
ENDWHILE
```

1. State the array after the first complete pass, including the result of the last comparison. **[4]**
2. State all five values after the second complete pass. **[3]**
3. Give the final sorted array. A student wants to stop after pass two because the last two items are correct. Use the data to judge this decision. **[2]**
4. Explain the purpose of `Swapped`. **[1]**

---

## Question 3 — Arrays and Functions [12]

`Seats[1:4, 1:6]` stores four rows of six seats: 0 means free and 1 means occupied. The array is already populated. Assume row-number inputs are integers.

1. Write `FindPair(RowNumber : INTEGER) RETURNS INTEGER`. Return the column number of the first pair of adjacent free seats in that row, or −1 if no pair exists. **[4]**
2. Write pseudocode that inputs and validates a row number, calls `FindPair`, reserves both seats if possible, and outputs their column numbers or `"No pair"`. **[6]**
3. A tester uses `[0, 0, 1, 1, 0, 0]` to check whether `FindPair` tests the final two seats. Explain why the test is inconclusive. Replace it with a decisive test and give the expected return value. **[2]**

---

## Question 4 — Database and SQL [10]

The table `Bookings` contains:

| BookingID | Customer | Activity | Participants | Paid | Cost |
|---|---|---|---:|---|---:|
| B201 | Ava | Climbing | 2 | TRUE | 38.00 |
| B202 | Noah | Kayaking | 4 | FALSE | 72.00 |
| B203 | Imani | Climbing | 1 | TRUE | 19.00 |
| B204 | Luis | Cycling | 3 | FALSE | 45.00 |
| B205 | Mina | Kayaking | 2 | TRUE | 36.00 |
| B206 | Alex | Cycling | 1 | FALSE | 39.00 |
| B207 | Mei | Sailing | 2 | TRUE | 40.00 |
| B208 | Jana | Sailing | 2 | FALSE | 40.00 |

1. A developer proposes `Activity` as the primary key. Use two records from the table to explain the problem and suggest a better field. **[2]**
2. Describe the kind of value held by each of the data types integer, Boolean and real. Match them to `Participants`, `Paid` and `Cost`. **[3]**
3. Write SQL to display `Customer`, `Activity` and `Cost` for unpaid bookings costing at least 40, ordered by cost ascending. **[3]**
4. Write SQL to output the total cost of all climbing bookings. **[2]**

---

## Question 5 — Boolean Logic [10]

A warning output is defined by:

```text
W = (A NAND B) AND (C OR NOT A)
```

1. When does a two-input NAND gate output 0? Compare its output with that of an AND gate for all the other input combinations. **[2]**
2. Calculate `W` for each input set. **[4]**

   | A | B | C | W |
   |---:|---:|---:|---:|
   | 0 | 1 | 1 | |
   | 1 | 1 | 1 | |
   | 1 | 0 | 0 | |
   | 1 | 0 | 1 | |

   **Extra check after the timed paper (unmarked).** Calculate `W` for `ABC = 000`. Compare this with using `C` alone as the second input to the final AND.

3. Draw the circuit for `W` using standard gate symbols. Show how the same input `A` feeds two gates. Keep the given expression without simplification. **[4]**

---

## Question 6 — Strings and Files [10]

The file `Codes.txt` contains one candidate code per line. A valid code has exactly eight characters and begins with `"X"`. Count a blank line as an invalid code. The first character is at position 1.

For this question, `EOF(FileName)` tests whether any lines remain unread without advancing the file. It returns TRUE immediately for an empty file or after reading the last line. A blank line still counts as an unread line until it is read.

1. Write pseudocode to open the file, read every line, count valid codes, close the file and output the count. **[6]**
2. State the two string operations needed to test length and first character. **[2]**
3. A maintainer wants to shorten all identifiers to one letter and remove all comments. Judge each change using a specific example from this program. **[2]**

---

## Question 7 — Integrated Programming Scenario [15]

Six competitors each make three long-jump attempts. Store non-empty names in `Names[1:6]` and real distances in `Attempts[1:6, 1:3]`. A distance from 0.0 to 10.0 inclusive is valid; −1 records a foul. Reject and re-input every other value. In pseudocode, assume distance inputs are numeric.

Write a complete solution that:

- inputs and validates all six names and eighteen distances
- finds each competitor's greatest valid distance
- outputs each name with that distance, or `"No valid attempt"` if all three attempts are fouls
- finds the overall winner, retaining the first competitor on a tie
- outputs the winner's name and distance, or `"No winner"` if all attempts are fouls
- calculates and outputs the mean of all valid attempts, excluding fouls and avoiding division by zero.

Use pseudocode, Python, Visual Basic or Java. Use clear identifiers and comments to explain important decisions. **[15]**

---

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-8" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [8]

1. Input is data supplied for processing **[1]**. Output is a result produced by processing **[1]**. For example, hire duration contributes to the displayed charge **[1]**. **[3]**
2. A module is a separately identifiable part of a program with a defined task **[1]**. No, a pricing change should affect the charge module alone because the valid hours have not changed **[1]**. **[2]**
3. 4 is normal **[1]** and 8 is the upper accepted extreme **[1]**. Reject the claim because both should pass. Testing 9, which must fail, reveals a check that also admits values just above the limit **[1]**. **[3]**

<span id="question-2-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [10]

1. `[27, 35, 18, 40, 41]`. One mark for each of the first three values in position and one for the final pair in order. **[4]**
2. `[27, 18, 35, 40, 41]`. First value 27 **[1]**, middle pair 18 then 35 **[1]**, final pair 40 then 41 **[1]**. **[3]**
3. `[18, 27, 35, 40, 41]` **[1]**. Reject early stopping because `27` and `18` are still out of order after pass two **[1]**. **[2]**
4. It records whether a swap occurred so the algorithm can stop early when a complete pass makes no swaps. **[1]**

<span id="question-3-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [12]

1. Correct function and row parameter **[1]**; checks columns 1–5 without exceeding bounds **[1]**; tests both seats and returns the first match **[1]**; returns −1 if none **[1]**. **[4]**

```text
FUNCTION FindPair(RowNumber : INTEGER) RETURNS INTEGER
    FOR Column <- 1 TO 5
        IF Seats[RowNumber, Column] = 0 AND Seats[RowNumber, Column + 1] = 0
        THEN
            RETURN Column
        ENDIF
    NEXT Column
    RETURN -1
ENDFUNCTION
```

2. Repeated input **[1]**; both row limits **[1]**; calls function with selected row **[1]**; outputs `"No pair"` for −1 without indexing it **[1]**; updates both seats **[1]**; correct seat output **[1]**. **[6]**

```text
REPEAT
    INPUT RowNumber
UNTIL RowNumber >= 1 AND RowNumber <= 4
Column <- FindPair(RowNumber)
IF Column = -1
THEN
    OUTPUT "No pair"
ELSE
    Seats[RowNumber, Column] <- 1
    Seats[RowNumber, Column + 1] <- 1
    OUTPUT Column, Column + 1
ENDIF
```

3. The first two seats already form a pair, so even a faulty search could stop at column 1 without examining the last pair **[1]**. For example use `[1, 0, 1, 1, 0, 0]` and expect 5 **[1]**. **[2]**

<span id="question-4-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 4 Indicative Marking Points [10]

1. B201 and B203 both have `Climbing`, so `Activity` cannot uniquely identify a booking **[1]**. Use `BookingID` **[1]**. B202 and B205 both having `Kayaking` is another valid example. **[2]**
2. Integer holds a whole number (`Participants`) **[1]**. Boolean holds a truth value (`Paid`) **[1]**. Real can include a fractional part (`Cost`) **[1]**. **[3]**
3.

```sql
SELECT Customer, Activity, Cost
FROM Bookings
WHERE Paid = FALSE AND Cost >= 40
ORDER BY Cost ASCENDING;
```

Fields and table **[1]**. Require both conditions together using `AND` or an equivalent expression, including an unpaid booking costing exactly 40 **[1]**. Sort in ascending order of cost **[1]**. **[3]**

4.

```sql
SELECT SUM(Cost)
FROM Bookings
WHERE Activity = 'Climbing';
```

`SELECT SUM(Cost) FROM Bookings` or equivalent **[1]** and the correct climbing condition **[1]**. **[2]**

### Question 5 Indicative Marking Points [10]

1. NAND outputs 0 only when both inputs are 1 **[1]**. For each of the other three combinations, NAND outputs 1 and AND outputs 0 **[1]**. Accept a correct truth table. **[2]**
2.

   | A | B | C | W |
   |---:|---:|---:|---:|
   | 0 | 1 | 1 | 1 |
   | 1 | 1 | 1 | 0 |
   | 1 | 0 | 0 | 0 |
   | 1 | 0 | 1 | 1 |

   One mark per row. **[4]** For 011, NAND gives 1 and both inputs to OR are 1, so the final AND gives 1.

   **Extra check (unmarked).** `ABC = 000` gives `W = 1`. NAND and NOT both output 1, so OR also outputs 1. Using `C` alone gives 0 and misses the contribution from `NOT A`.

3. Use the standard symbols. Connect `A` and `B` to NAND **[1]**, branch `A` to NOT **[1]**, feed `C` and the inverted `A` to OR **[1]**, then connect NAND and OR to the final AND producing `W` **[1]**. **[4]**

   ![B and A enter NAND. A also enters NOT. The inverted A and C enter OR. NAND and OR feed AND to give W.](../assets/ig-warning-circuit.svg)

### Question 6 Indicative Marking Points [10]

1.

```text
DECLARE Code : STRING
DECLARE ValidCount : INTEGER

ValidCount <- 0
OPENFILE "Codes.txt" FOR READ
WHILE NOT EOF("Codes.txt") DO
    READFILE "Codes.txt", Code
    // Check length first so a blank line is never indexed.
    IF LENGTH(Code) = 8
    THEN
        IF SUBSTRING(Code, 1, 1) = "X"
        THEN
            ValidCount <- ValidCount + 1
        ENDIF
    ENDIF
ENDWHILE
CLOSEFILE "Codes.txt"
OUTPUT ValidCount
```

Initialise the count and open for reading **[1]**. Read each line once with a safe end-of-file test **[1]**. Test for length eight **[1]**. Check the first character safely, including on blank input **[1]**. Count only matching codes **[1]**, then close and output the count, including zero for an empty file **[1]**. **[6]**
2. `LENGTH` **[1]** and `SUBSTRING` **[1]**. **[2]**
3. Reject shortening `ValidCount` to `V` because it would obscure which lines are counted **[1]**. Keep a comment explaining why length must be checked first, since reversing the tests could make blank lines unsafe **[1]**. Accept alternatives that justify each decision against the actual code. **[2]**

<span id="question-7-mark-scheme-15" class="legacy-anchor" aria-hidden="true"></span>

### Question 7 Indicative Marking Points [15]

Apply the [IGCSE scenario levels](../exam-technique.md#igcse-15-mark-scenario-assessment) for AO2 /9 and AO3 /6. Check that the arrays store all three attempts for each of the six competitors. Any traversal that preserves those positions is valid. Look for non-empty names, permitted distances, exclusion of fouls, each competitor's maximum or no-valid-attempt message, first winner on a tie, all-foul handling and a guarded mean using all valid attempts. Judge the whole response within each area.

For example, a clear, well-commented solution that meets all requirements except keeping the first winner on a tie might reach AO2 8/9 for the methods and data structures and AO3 4/6 for accuracy and clarity. A later tied competitor winning is a logical error with a visible effect on the result.

```text
DECLARE Names : ARRAY[1:6] OF STRING
DECLARE Attempts : ARRAY[1:6, 1:3] OF REAL
DECLARE Competitor : INTEGER
DECLARE Attempt : INTEGER
DECLARE Winner : INTEGER
DECLARE ValidCount : INTEGER
DECLARE Best : REAL
DECLARE WinningDistance : REAL
DECLARE Total : REAL

Winner <- 0
WinningDistance <- -1
Total <- 0
ValidCount <- 0
FOR Competitor <- 1 TO 6
    // Store each competitor's attempts in a separate row.
    REPEAT
        INPUT Names[Competitor]
    UNTIL LENGTH(Names[Competitor]) > 0
    Best <- -1
    FOR Attempt <- 1 TO 3
        REPEAT
            INPUT Attempts[Competitor, Attempt]
        UNTIL Attempts[Competitor, Attempt] = -1 OR
              (Attempts[Competitor, Attempt] >= 0 AND Attempts[Competitor, Attempt] <= 10)
        IF Attempts[Competitor, Attempt] <> -1
        THEN
            // Exclude fouls from both the mean and the competitor's best result.
            Total <- Total + Attempts[Competitor, Attempt]
            ValidCount <- ValidCount + 1
        ENDIF
        // A foul (-1) can never exceed Best, which starts at -1.
        IF Attempts[Competitor, Attempt] > Best
        THEN
            Best <- Attempts[Competitor, Attempt]
        ENDIF
    NEXT Attempt
    IF Best = -1
    THEN
        OUTPUT Names[Competitor], "No valid attempt"
    ELSE
        OUTPUT Names[Competitor], Best
        IF Best > WinningDistance
        THEN
            // A strict comparison retains the first competitor on a tie.
            Winner <- Competitor
            WinningDistance <- Best
        ENDIF
    ENDIF
NEXT Competitor
IF Winner = 0
THEN
    // No name is indexed when every attempt was a foul.
    OUTPUT "No winner"
ELSE
    OUTPUT Names[Winner], WinningDistance
ENDIF
IF ValidCount > 0
THEN
    OUTPUT Total / ValidCount
ELSE
    OUTPUT "No valid attempts for a mean"
ENDIF
```

Python reference program (six competitors by default). The optional smaller size makes boundary cases concise to test; it does not change the algorithm.

```python
def run_competition(read=input, write=print, competitors=6):
    names = [""] * competitors
    attempts = [[0.0] * 3 for index in range(competitors)]
    winner = -1
    winning_distance = -1.0
    total = 0.0
    valid_count = 0
    for competitor in range(competitors):
        # Each row stores the three attempts belonging to this name.
        names[competitor] = read("Name: ")
        while len(names[competitor]) == 0:
            names[competitor] = read("Name: ")
        best = -1.0
        for attempt in range(3):
            while True:
                try:
                    distance = float(read("Distance or -1: "))
                    if distance == -1 or 0 <= distance <= 10:
                        break
                except ValueError:
                    pass
                write("Invalid distance")
            attempts[competitor][attempt] = distance
            if distance != -1:
                # Fouls must not contribute to the mean or the maximum.
                total += distance
                valid_count += 1
                if distance > best:
                    best = distance
        write((names[competitor], best if best != -1 else "No valid attempt"))
        # Strictly greater retains the first competitor on equal distances.
        if best > winning_distance:
            winner = competitor
            winning_distance = best
    write((names[winner], winning_distance) if winner != -1 else "No winner")
    # An all-foul competition has neither a winner nor a defined mean.
    mean = total / valid_count if valid_count > 0 else None
    write(mean if mean is not None else "No valid attempts for a mean")
    return winner, winning_distance, mean, names, attempts


if __name__ == "__main__":
    from sys import argv
    if "--interactive" in argv:
        run_competition()
    else:
        entries = iter(["", "A", "bad", "-2", "11", "0", "10", "-1",
                        "B", "10", "-1", "-1"])
        output = []
        result = run_competition(lambda prompt: next(entries), output.append, 2)
        assert result[:3] == (0, 10.0, 20.0 / 3)
        assert result[3:] == (["A", "B"], [[0.0, 10.0, -1.0], [10.0, -1.0, -1.0]])
        assert output[:3] == ["Invalid distance"] * 3
        assert output[-2] == ("A", 10.0)
        entries = iter(["C", "-1", "-1", "-1"])
        output = []
        assert run_competition(lambda prompt: next(entries), output.append, 1)[:3] == (-1, -1.0, None)
        assert output == [("C", "No valid attempt"), "No winner", "No valid attempts for a mean"]
        entries = iter(sum(([str(index), "0", "0", "0"] for index in range(6)), []))
        assert run_competition(lambda prompt: next(entries), lambda value: None)[:3] == (0, 0.0, 0.0)
        entries = iter("A 9 1 -1 B 10 5 -1 C -1 -1 -1 D -1 -1 -1 E -1 -1 -1 F -1 -1 -1".split())
        output = []
        result = run_competition(lambda prompt: next(entries), output.append)
        assert result[:3] == (1, 10.0, 6.25)
        assert output[:2] == [("A", 9.0), ("B", 10.0)]
        assert output[2:6] == [(name, "No valid attempt") for name in "CDEF"]
        assert output[6:] == [("B", 10.0), 6.25]
        print("Competition tests passed")
```

**Total: 75 marks**
