# AS 9618 Paper 2 Mixed Review — Set B

> **Original practice paper:** an independent second set for timed retesting. It does not reproduce official questions or mark schemes.

## Instructions

- Syllabus: **9618, examinations 2027–2029, Version 3**
- Recommended time: **2 hours**
- Total: **75 marks**
- Do not use a calculator.
- Answer all seven questions in pseudocode where programming is required.
- Show all trace states and attempt the paper before reading the indicative marking points.

### Practice insert — Set B

Use this original reference throughout. String positions start at 1. Only request characters or substrings inside the string.

| Notation | Meaning |
|---|---|
| `<-`, `=`, `<>` | Assign, test equal, test unequal |
| `<`, `>`, `<=`, `>=` | Compare numbers or characters. Digits 0–9 and uppercase letters A–Z each form a consecutive range. |
| `AND`, `OR`, `NOT` | Both, at least one, opposite truth value |
| `+`, `-`, `*`, `/`, `&` | Add, subtract, multiply, real division, join strings |
| `LENGTH(S)` | Integer number of characters in string `S` |
| `MID(S, Start, Count)` | String of `Count` characters beginning at `Start` |
| `EOF(F)` | True when no line remains to read in open text file `F`, including an empty file |

The following extra routines are supplied for this practice paper.

| Call | Result |
|---|---|
| `CHAR_AT(S, Position)` | Single `CHAR` at `Position` |
| `TO_UPPER(S)` | Uppercase `STRING`, leaving non-letters unchanged |
| `STRING_TO_INTEGER(S)` | Integer value of a non-empty decimal digit string, including leading zeroes |
| `INTEGER_TO_STRING(N)`, `REAL_TO_STRING(X)` | Decimal text for an integer or a real number respectively |

`READFILE F, S` reads one line as a string without its line ending. A blank line gives `""`. `WRITEFILE F, S` writes one line. Opening for `WRITE` creates or replaces the output file.

### Coverage Map

| Question | Main content | Marks |
|---:|---|---:|
| 1 | Abstraction and translating a structure chart | 8 |
| 2 | Algorithm representation and refinement | 10 |
| 3 | Arrays, searching and sorting | 12 |
| 4 | ADT operations and array representation | 10 |
| 5 | Structured programming and parameters | 12 |
| 6 | Development, testing and maintenance | 8 |
| 7 | Integrated pseudocode scenario | 15 |
| **Total** | **Sections 9–12** | **75** |

---

## Question 1 — Computational Thinking [8]

A campsite charges per night, with an optional electricity supplement per night. The rate is the same for every pitch. A booking also records the pitch code, the guest’s name and a vehicle registration.

The structure chart shows calls from left to right. Arguments `A` and `B` are the two missing booking inputs. `Calculate` returns a real charge. `Display` is a procedure. Both run only for a positive number of nights.

```text
                ProcessBooking
                 /          \
     ◇ Calculate            ◇ Display
       ↓ A                    ↓ Charge
       ↓ B
       ↑ Charge
```

A diamond marks a conditional call. Down arrows show arguments passed in and the up arrow shows the result returned.

1. Infer the two missing inputs `A` and `B`. Give each a meaningful identifier and a suitable data type, explain its effect on the charge, and justify omitting one other field from the calculation. **[5]**
2. Use your identifiers and the chart to write the calling pseudocode for `ProcessBooking`. Assume the input values are available. Do not write the two subroutines. **[3]**

---

## Question 2 — Refinement and Representation [10]

A program reads temperatures until `999` is entered. Only temperatures from `-30.0` to `50.0` inclusive are valid. First output the number of valid temperatures, even if it is zero. Then output their average if any are valid, or a no-data message otherwise.

1. A faulty refinement accepts only temperatures strictly between the limits. For inputs `-30, 51, 50, 999`, give its final total, count and output. Explain the fault. Refine the validation step to fix it and give the corrected output. **[5]**
2. Write structured English for the complete algorithm, including the empty-data case. **[5]**

---

## Question 3 — Search and Sort [12]

Two parallel arrays, `ProductCode[1:8]` of unique strings and `Stock[1:8]` of integers, hold matching product codes and stock levels. Start each part with codes `X, Y, Z, H, K, R, S, T` and stock levels `8, 2, 5, 9, 6, 3, 4, 7` in that order.

1. Write pseudocode for a linear search function that scans from index 1. Return the index immediately on a match, or `-1` if the code is absent. Trace the codes checked and the result for `Z`. Give the number of code comparisons and result for `W`. **[5]**
2. Write pseudocode for one complete left-to-right pass of an ascending bubble sort on stock level, keeping each code with its stock. Show the first three (code, stock) pairs after comparison 2 and the pair at index 8 after the pass. **[5]**
3. The first two records are `(X, 8)` and `(Y, 2)`. Explain the error after the first comparison if only stock levels are swapped. **[2]**

---

## Question 4 — Abstract Data Types [10]

An array-based circular queue uses indexes `0:5`. `Front` points to the next item to remove and `Rear` to the last item added. The initial state is

```text
Queue = ["", "", "B", "C", "D", "E"]
Front = 2
Rear = 5
Count = 4
```

1. Trace these operations in order: `Dequeue`, `Enqueue("F")`, `Enqueue("G")`, `Dequeue`. After each operation, record any returned value and the values of `Front`, `Rear` and `Count`. **[6]**
2. Explain how the circular implementation reuses released array positions and how `Count` distinguishes a full queue from an empty queue. **[4]**

---

## Question 5 — Structured Programming [12]

Use the string functions in the practice insert. `ValidCode` receives the original string unless its caller first converts it.

1. Write `ValidCode(Code : STRING) RETURNS BOOLEAN`. A code has exactly six characters: the first two must be uppercase letters A–Z and the remaining four must be digits 0–9. Reject every other character. **[5]**
2. Write `NormaliseCode(BYREF Code : STRING, BYREF Valid : BOOLEAN)`. Convert the whole string to uppercase, then call `ValidCode` and store its Boolean result in `Valid`. **[3]**
3. Trace the call with `Code="ab0123"` and `Valid=FALSE`. State the two final caller values, explain why they change, and give one test that violates only the digit rule. **[4]**

---

## Question 6 — Software Development [8]

A hospital requires a stock-monitoring system with stable, formally approved requirements. Auditors must be able to trace each requirement to a test result.

1. The audit log shows `R2 → T7 (pass)`, `R3 → T9 (no result)` and `R4 → no test`. Explain how the gaps in evidence for R3 and R4 differ. Recommend a development life cycle and justify it for the hospital. **[3]**
2. The system must flag stock of 10 units or fewer. A test log shows that it flags 9, misses 10 and leaves 11 unflagged. A developer used `Stock < 10`. Identify the fault, correct the condition and specify a retest that distinguishes the original code from the correction. **[3]**
3. After the system meets the specification, staff request an optional chart of weekly stock levels to speed up planning. Classify this maintenance and explain your choice. **[2]**

---

## Question 7 — Integrated Pseudocode Scenario [15]

A sensor log `Events.txt` contains one line per reading. Each valid line has exactly eight characters: a two-digit sensor ID, a colon, a three-digit non-negative reading, a colon and status `V` or `E`. For example `03:127:V`. Sensor IDs must be 01–12. Other lines are malformed. Status `E` records are well-formed but must not contribute to averages.

Use the practice insert. Check characters before numeric conversion. The input file exists and may be empty. Replace any previous contents of `Summary.txt`.

Write a complete program that:

- reads to end of file, including an empty file
- validates each line's length, separators, status and digit positions before conversion
- rejects IDs outside 01–12 and counts malformed lines
- accumulates a total and count for each sensor's valid `V` readings
- counts well-formed `E` records separately
- writes exactly twelve lines to `Summary.txt` in sensor-ID order, each containing the ID, a comma and either the mean or `No valid readings`. IDs 1–9 may be written with or without a leading zero
- closes both files and outputs malformed-line count and `E`-record count. **[15]**

---

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-8" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [8]

1. `Nights` as INTEGER **[1]** determines how many daily charges apply **[1]**. `Electricity` as BOOLEAN **[1]** determines whether to add the supplement for every night **[1]**. Accept either argument order if used consistently. The pitch code can be omitted because every pitch has the same rate, or omit another field with a valid reason **[1]**. **[5]**
2. Guard both calls with the positive-night condition **[1]**. Assign the function result using both arguments **[1]**. Pass that result to the display procedure afterwards **[1]**. **[3]**

```text
IF Nights > 0 THEN
    Charge <- Calculate(Nights, Electricity)
    CALL Display(Charge)
ENDIF
```

<span id="question-2-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [10]

1. The faulty version accepts none of the three readings, leaving total and count both zero **[1]**. Output the count `0` followed by a no-data message **[1]**. The strict comparisons exclude both valid endpoints **[1]**. Accept a non-sentinel reading when `temperature >= -30 AND temperature <= 50` **[1]**. The corrected output is `2` then `10`, from `(-30 + 50) / 2` **[1]**. **[5]**
2. Set both accumulators to zero **[1]**. Read each input once and stop at `999` without processing it **[1]**. Add the temperature and increment the count only when both inclusive bounds are met **[1]**. Output the count in both cases **[1]**. Output total divided by count when count is positive and a no-data message when it is zero, with no division by zero **[1]**. **[5]**

Equivalent loop structures are valid. The count can be output once before the final decision or separately at the start of each branch.

Indicative structured English:

```text
SET total and count to zero
INPUT a temperature
WHILE the temperature is not 999
    IF it is from -30.0 to 50.0 inclusive
        ADD it to total
        INCREASE count
    ENDIF
    INPUT the next temperature
ENDWHILE
OUTPUT count
IF count is greater than zero
    OUTPUT total divided by count
ELSE
    OUTPUT "No valid data"
ENDIF
```

<span id="question-3-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [12]

1.

```text
FUNCTION FindProduct(Target : STRING) RETURNS INTEGER
    DECLARE Index : INTEGER
    FOR Index <- 1 TO 8
        IF ProductCode[Index] = Target THEN
            RETURN Index
        ENDIF
    NEXT Index
    RETURN -1
ENDFUNCTION
```

A function scanning from index 1 within bounds **[1]**. Compare codes and return the matching index immediately **[1]**. Return `-1` only after an unsuccessful scan **[1]**. For `Z`, check `X, Y, Z` and return `3` **[1]**. For `W`, make eight comparisons and return `-1` **[1]**. **[5]**

2.

```text
DECLARE Index, TempStock : INTEGER
DECLARE TempCode : STRING
FOR Index <- 1 TO 7
    IF Stock[Index] > Stock[Index + 1] THEN
        TempStock <- Stock[Index]
        Stock[Index] <- Stock[Index + 1]
        Stock[Index + 1] <- TempStock

        TempCode <- ProductCode[Index]
        ProductCode[Index] <- ProductCode[Index + 1]
        ProductCode[Index + 1] <- TempCode
    ENDIF
NEXT Index
```

Correct bounds and adjacent comparison **[1]**. Swap stock levels **[1]** and the corresponding codes **[1]**. After comparison 2 the first three pairs are `(Y, 2), (Z, 5), (X, 8)` **[1]**. The pair `(H, 9)` ends at index 8 **[1]**. **[5]**
3. The first two records become `(X, 2)` and `(Y, 8)` **[1]**. A lookup of X would report 2 units although X still has 8, so the code and quantity must move together **[1]**. **[2]**

<span id="question-4-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 4 Indicative Marking Points [10]

1.

| Operation | Returned value | Front | Rear | Count |
| --- | --- | ---:| ---:| ---:|
| `Dequeue` | `"B"` | 3 | 5 | 3 |
| `Enqueue("F")` | — | 3 | 0 | 4 |
| `Enqueue("G")` | — | 3 | 1 | 5 |
| `Dequeue` | `"C"` | 4 | 1 | 4 |

First dequeue value and state **[2]**; state after enqueueing `F` **[1]**; state after enqueueing `G` **[1]**; final dequeue value and state **[2]**. **[6]**

2. Advancing `Rear` beyond index `5` wraps it to index `0`, so released positions at the start of the array can be reused **[1]**; `Front` wraps in the same way when it passes the upper bound **[1]**; `Count = 0` means empty **[1]**; `Count = 6` means full **[1]**. **[4]**

<span id="question-5-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 5 Indicative Marking Points [12]

1. Typed header and Boolean result **[1]**; exact length check before indexing **[1]**; checks both letter positions **[1]**; checks all four digit positions **[1]**; rejects invalid characters and accepts only a complete match **[1]**. **[5]**

```text
FUNCTION ValidCode(Code : STRING) RETURNS BOOLEAN
    DECLARE Position : INTEGER
    DECLARE Symbol : CHAR
    IF LENGTH(Code) <> 6 THEN
        RETURN FALSE
    ENDIF
    FOR Position <- 1 TO 2
        Symbol <- CHAR_AT(Code, Position)
        IF Symbol < 'A' OR Symbol > 'Z' THEN
            RETURN FALSE
        ENDIF
    NEXT Position
    FOR Position <- 3 TO 6
        Symbol <- CHAR_AT(Code, Position)
        IF Symbol < '0' OR Symbol > '9' THEN
            RETURN FALSE
        ENDIF
    NEXT Position
    RETURN TRUE
ENDFUNCTION
```

2. Correct reference modes/types **[1]**; conversion of the string **[1]**; calls the function and assigns its result **[1]**. **[3]**

```text
PROCEDURE NormaliseCode(BYREF Code : STRING, BYREF Valid : BOOLEAN)
    Code <- TO_UPPER(Code)
    Valid <- ValidCode(Code)
ENDPROCEDURE
```

3. `Code="AB0123"` **[1]**, `Valid=TRUE` **[1]**. Both parameters refer to caller variables, so the procedure's assignments update them **[1]**. For example `"AB01X3"` has the correct length and uppercase prefix, but a non-digit in the suffix, so it is rejected **[1]**. **[4]**

<span id="question-6-mark-scheme-8" class="legacy-anchor" aria-hidden="true"></span>

### Question 6 Indicative Marking Points [8]

1. R3 has a linked test but no recorded outcome for T9 **[1]**. R4 has no linked test, so coverage of the requirement cannot be confirmed **[1]**. Waterfall suits the stable requirements because the hospital can approve each documented stage before proceeding **[1]**. Accept another model justified for this scenario. **[3]**
2. The strict comparison incorrectly excludes the boundary value 10 **[1]**. Use `Stock <= 10` or its equivalent for integer stock **[1]**. Retest with 10 and expect the flag to change from off to on **[1]**. **[3]**
3. Perfective maintenance **[1]** adds a useful planning feature to a system that already meets its requirements **[1]**. **[2]**

<span id="question-7-mark-scheme-15" class="legacy-anchor" aria-hidden="true"></span>

### Question 7 Indicative Marking Points [15]

- Initialises all twelve pairs of totals and counts **[1]** and both diagnostic counters **[1]**.
- Opens the input and reads one line per iteration **[1]**, using EOF safely and closing the file **[1]**.
- Checks length before indexing **[1]** and checks both separators and the status **[1]**.
- Checks all digit positions before conversion **[1]** and validates the ID range **[1]**.
- Counts malformed lines once **[1]** and well-formed E records separately **[1]**.
- Adds only valid V readings to the matching total **[1]** and updates the matching count **[1]**.
- Leaves `Summary.txt` with exactly twelve lines in sensor-ID order, even if it already contained data. Each line must contain the correct ID, exactly one comma and a non-empty result field **[1]**. Accept IDs 1–9 with or without a leading zero. The result must be the sensor's mean for a positive count or `No valid readings` otherwise **[1]**.
- Closes output and outputs both diagnostic counts **[1]**.

```text
DECLARE Totals : ARRAY[1:12] OF INTEGER
DECLARE Counts : ARRAY[1:12] OF INTEGER
DECLARE Sensor, Reading, Position, Malformed, ErrorRecords : INTEGER
DECLARE Line, Result : STRING
DECLARE Valid : BOOLEAN

FOR Sensor <- 1 TO 12
    Totals[Sensor] <- 0
    Counts[Sensor] <- 0
NEXT Sensor
Malformed <- 0
ErrorRecords <- 0
OPENFILE "Events.txt" FOR READ
WHILE NOT EOF("Events.txt")
    READFILE "Events.txt", Line
    Valid <- FALSE
    IF LENGTH(Line) = 8 THEN
        Valid <- CHAR_AT(Line, 3) = ':' AND CHAR_AT(Line, 7) = ':'
                 AND (CHAR_AT(Line, 8) = 'V' OR CHAR_AT(Line, 8) = 'E')
        FOR Position <- 1 TO 6
            IF Position <> 3 THEN
                IF CHAR_AT(Line, Position) < '0' OR CHAR_AT(Line, Position) > '9' THEN
                    Valid <- FALSE
                ENDIF
            ENDIF
        NEXT Position
        IF Valid = TRUE THEN
            Sensor <- STRING_TO_INTEGER(MID(Line, 1, 2))
            IF Sensor < 1 OR Sensor > 12 THEN
                Valid <- FALSE
            ENDIF
        ENDIF
    ENDIF
    IF Valid = FALSE THEN
        Malformed <- Malformed + 1
    ELSE
        IF CHAR_AT(Line, 8) = 'E' THEN
            ErrorRecords <- ErrorRecords + 1
        ELSE
            Reading <- STRING_TO_INTEGER(MID(Line, 4, 3))
            Totals[Sensor] <- Totals[Sensor] + Reading
            Counts[Sensor] <- Counts[Sensor] + 1
        ENDIF
    ENDIF
ENDWHILE
CLOSEFILE "Events.txt"

OPENFILE "Summary.txt" FOR WRITE
FOR Sensor <- 1 TO 12
    IF Counts[Sensor] = 0 THEN
        Result <- "No valid readings"
    ELSE
        Result <- REAL_TO_STRING(Totals[Sensor] / Counts[Sensor])
    ENDIF
    WRITEFILE "Summary.txt", INTEGER_TO_STRING(Sensor) & "," & Result
NEXT Sensor
CLOSEFILE "Summary.txt"
OUTPUT Malformed, ErrorRecords
```

Check `03:127:V`, `03:129:V`, `03:999:E`, `13:100:V` and an empty line: sensor 3 mean = 128, malformed = 2, E records = 1; the other eleven sensors have no valid readings. For an empty input, both diagnostic counts are zero and all twelve summaries say `No valid readings`.

**Total: 75 marks**
