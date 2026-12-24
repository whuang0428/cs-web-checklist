# AS 9618 Paper 2 Mixed Review — Set A

> **Original practice paper:** independently written for revision. It is not an official Cambridge paper and does not reproduce past-paper questions or mark schemes.

---

## Instructions

- Syllabus: **9618, examinations 2027–2029, Version 3**
- Recommended time: **2 hours**
- Total: **75 marks**
- Do not use a calculator.
- Answer all seven questions.
- Write programming answers in **pseudocode**.
- Show intermediate states for traces.
- Attempt the complete paper before opening the indicative marking points.

### Practice insert — Set A

Use this original reference throughout the paper. Text input files exist and contain one string per line.

| Notation | Meaning |
|---|---|
| `<-`, `=`, `<>` | Assign a value, test equality, test inequality |
| `<`, `<=`, `>`, `>=` | Compare values. The forms with `=` include the boundary. |
| `AND`, `OR`, `NOT` | Both conditions, at least one condition, or the opposite truth value |
| `+`, `-`, `*`, `/` | Add, subtract, multiply, divide. Division gives a real result. |
| `LENGTH(S)` | Integer length of string `S`, counting spaces |
| `EOF(F)` | Boolean. True when file `F` has no unread line, including immediately after opening an empty file. |

`READFILE F, S` consumes one line without its line ending. A blank line gives `""`. `WRITEFILE F, S` writes one line. Opening for `WRITE` creates an empty output file or replaces its previous contents.

### Coverage Map

| Question | Main syllabus content | Marks |
|---:|---|---:|
| 1 | Abstraction, decomposition and identifiers | 8 |
| 2 | Algorithm representation and refinement | 10 |
| 3 | Records, arrays and files | 12 |
| 4 | Stacks, queues and linked lists | 10 |
| 5 | Constructs and structured programming | 12 |
| 6 | Development, testing and maintenance | 8 |
| 7 | Integrated pseudocode scenario | 15 |
| **Total** | **Sections 9–12** | **75** |

---

## Question 1 — Computational Thinking [8]

A community tool-hire system records a member code, tool code, number of hire days and whether insurance is selected. The scenario also states the member's favourite colour and how they travelled to the centre.

1. Identify two essential details and two irrelevant details for calculating and recording a hire. **[4]**
2. Give two suitable program modules and state the purpose of each. **[2]**
3. Give an identifier, data type and purpose for:
   - number of hire days
   - insurance selected. **[2]**

---

## Question 2 — Algorithm Design [10]

A program reads an integer percentage mark. If the first value is outside 0–100 inclusive, allow one more attempt. If both values are invalid, output `"Check entry"`. For a valid mark on either attempt, output `"Pass"` for 40 or more and `"Fail"` otherwise. Output exactly one message.

1. A designer has written only `ProcessMark`. Explain what stepwise refinement would do to this instruction and how it would help with testing. **[2]**
2. Refine the high-level instruction `ProcessMark` into four ordered sub-tasks. **[4]**
3. Write pseudocode for the input, validation and output behaviour. **[4]**

---

## Question 3 — Records, Arrays and Files [12]

A weather station stores a code, location, active flag and latest real temperature for each station.

1. State suitable data types for the four fields. **[3]**
2. Define a record type and declare an array `Station[1:5]` of these records. **[4]**
3. The text file `Readings.txt` contains one observation string per line and may be empty. Ignore zero-length lines. From the remaining lines, copy only the first of each run of identical strings to `ValidReadings.txt`, in order. An empty line does not break a run. A different non-empty line starts a new run, even if its text appeared earlier. Compare strings exactly, including case and spaces. A line of spaces counts as data. Write pseudocode to do this, close both files and output the number of lines written. **[5]**

---

## Question 4 — Abstract Data Types [10]

1. A stack contains `[A, B]` from bottom to top. Trace:
   - `PUSH C`
   - `PUSH D`
   - `POP`
   - edit the current top item from `C` to `E`
   State the final stack and the value returned by `POP`. **[4]**
2. A queue of capacity three contains `[J1, J2, J3]` from front to rear. An enqueue on a full queue is rejected and leaves it unchanged. Trace `ENQUEUE J4`, `DEQUEUE`, `ENQUEUE J5` and `DEQUEUE` in order. Show the outcome of the first request, the queue immediately after adding `J5`, both returned values and the final queue. **[3]**
3. A linked list is `Start -> K -> M -> P -> NULL`. Insert `L` between `K` and `M`, edit the data in `P` to `Q`, then delete `M`. Show both links needed for insertion, the link changed by deletion and the final list. **[3]**

---

## Question 5 — Structured Programming [12]

1. State why a `REPEAT ... UNTIL` loop is suitable for input that must occur at least once and continue until valid. **[2]**
2. A contest records scores from 0 to 100 inclusive. The system reserves 99 as a status code for a pending result. Write a function `IsValidScore` that receives an integer and returns `TRUE` only for a score within the range that is not the reserved code. **[3]**
3. Write a procedure `AddScore` that receives an integer score by value and updates an integer total and count passed by reference. Use `IsValidScore`. Add the score and increment the count only for a valid score while fewer than three scores have been accepted. Finally reset the local score to zero on every call. **[4]**
4. Starting with `Score = 12`, `Total = 30` and `Count = 2`, execute `CALL AddScore(Score, Total, Count)` twice without resetting any caller variables. Give the caller values after each call. Explain the effects of the local reset and the three-score limit. **[3]**

---

## Question 6 — Software Development [8]

A parcel depot is piloting a dispatch app. Workers scan a parcel and its loading bay. To correct just the bay, they currently have to scan both codes again.

1. Plan the next iteration. Suggest one change to the interaction and justify it. Explain how to use a further trial at the depot to decide whether to keep the change. **[3]**
2. The label printer module is unfinished. A temporary replacement logs the bay code it receives and always returns `TRUE`. For a parcel assigned to bay B4, the log shows B4 and the app reports success. Identify the test aid. Explain what the log confirms and why the success message cannot prove a label was printed. **[3]**
3. After release, the app sometimes prints the previous parcel's bay, contrary to the agreed specification. A colleague calls the fix a perfective change. Classify the maintenance and explain your decision. **[2]**

---

## Question 7 — Integrated Pseudocode Scenario [15]

A training centre stores 10 workshops in `Workshop[1:10]`. Each record has:

- `Code : STRING`
- `PlacesLeft : INTEGER`
- `Fee : REAL`

Workshop codes are unique and never equal `"END"`. Places and fees are non-negative. The array is already populated.

Write one complete pseudocode solution that:

- repeatedly inputs a requested workshop code
- stops when `"END"` is entered or five bookings have been recorded
- uses a linear search to find the workshop
- displays `"Code not found"` when absent
- displays `"Full"` when found with no places left
- for a successful booking:
  - decreases `PlacesLeft` by 1
  - increases the booking count by 1
  - adds the workshop fee to total income
  - displays `"Booked"`
- finally outputs the booking count and total income
- outputs an average fee only when at least one booking was recorded. **[15]**

---

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-8" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [8]

1. Essential: any two of member code, tool code, hire days, insurance choice **[2]**. Irrelevant: favourite colour and travel method **[2]**. **[4]**
2. Any two distinct modules with linked purposes, for example `GetHireDetails` inputs the required values; `CalculateCharge` calculates the cost; `SaveHire` stores the record; `DisplayConfirmation` outputs the result. **[2]**
3. Example:

   | Identifier | Data type | Purpose |
   |---|---|---|
   | `HireDays` | INTEGER | stores number of days |
   | `HasInsurance` | BOOLEAN | stores whether insurance is selected |

   One mark for each complete suitable row. **[2]**

---

<span id="question-2-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [10]

1. Break `ProcessMark` into progressively smaller steps until each is precise enough to implement **[1]**. For example, a separate validation step can be tested with invalid input independently of the pass decision **[1]**. **[2]**
2. Read the first mark **[1]**. Check both limits and retry once only on failure **[1]**. Choose a message using the final validity and pass threshold **[1]**. Output the chosen message once **[1]**. **[4]**
3.

   ```text
   INPUT Mark
   IF Mark < 0 OR Mark > 100 THEN
       INPUT Mark
   ENDIF

   IF Mark < 0 OR Mark > 100 THEN
       OUTPUT "Check entry"
   ELSE
       IF Mark >= 40 THEN
           OUTPUT "Pass"
       ELSE
           OUTPUT "Fail"
       ENDIF
   ENDIF
   ```

   Read the first mark and retry only if it is outside either boundary **[1]**. Stop after a second invalid input with `"Check entry"` **[1]**. Use the final valid mark and inclusive pass threshold **[1]**. Output exactly one appropriate pass or fail message on valid paths **[1]**. Accept an equivalent bounded loop. **[4]**

---

<span id="question-3-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [12]

1. Code: STRING; location: STRING; active flag: BOOLEAN; temperature: REAL. Suggested allocation: all four correct for three marks, three correct for two, two correct for one. **[3]**
2.

   ```text
   TYPE StationRecord
       DECLARE Code : STRING
       DECLARE Location : STRING
       DECLARE Active : BOOLEAN
       DECLARE LatestTemperature : REAL
   ENDTYPE

   DECLARE Station : ARRAY[1:5] OF StationRecord
   ```

   Record structure **[1]**; correct fields **[2]**; correct array declaration **[1]**. **[4]**
3.

   ```text
   DECLARE DataLine : STRING
   DECLARE Previous : STRING
   DECLARE Count : INTEGER

   Count <- 0
   Previous <- ""
   OPENFILE "Readings.txt" FOR READ
   OPENFILE "ValidReadings.txt" FOR WRITE

   WHILE NOT EOF("Readings.txt")
       READFILE "Readings.txt", DataLine
       IF DataLine <> "" AND DataLine <> Previous THEN
           WRITEFILE "ValidReadings.txt", DataLine
           Previous <- DataLine
           Count <- Count + 1
       ENDIF
   ENDWHILE

   CLOSEFILE "Readings.txt"
   CLOSEFILE "ValidReadings.txt"
   OUTPUT Count
   ```

   Open both files in the correct modes and read to EOF safely, including an empty input **[1]**. Skip only zero-length lines when filtering empty input, preserving spaces and case **[1]**. Initialise and retain the previous non-empty string across empty lines **[1]**. Write and count exactly one line per run, including the first run and any later return to an earlier value, starting the count at zero **[1]**. Close both files and output the count, including zero **[1]**. Equivalent ways of tracking runs are valid. **[5]**

   Check: input lines `"A", "", "A", " ", " ", "A"` give `"A", " ", "A"` and count `3`.

---

<span id="question-4-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 4 Indicative Marking Points [10]

1. The first two states are `[A, B, C]` and `[A, B, C, D]` **[1]**. `POP` returns `D` **[1]**, leaving `[A, B, C]` with `C` on top **[1]**. After editing, the stack is `[A, B, E]` **[1]**. **[4]**
2. Reject `J4` because the queue is full, leaving `[J1, J2, J3]` **[1]**. Return `J1`, then accept `J5` to give `[J2, J3, J5]` **[1]**. Return `J2`, leaving `[J3, J5]` **[1]**. **[3]**
3. Set `L.Next` to the node containing `M` and `K.Next` to the new `L` node for insertion **[1]**; change `P`'s data to `Q`, then set `L.Next` to the node after `M` / the node now containing `Q` for deletion **[1]**; result `Start -> K -> L -> Q -> NULL` **[1]**. **[3]**

---

<span id="question-5-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 5 Indicative Marking Points [12]

1. The body executes before the condition is tested **[1]**, so input occurs at least once and stops when the valid condition becomes true **[1]**. **[2]**
2.

   ```text
   FUNCTION IsValidScore(Score : INTEGER) RETURNS BOOLEAN
       RETURN Score >= 0 AND Score <= 100 AND Score <> 99
   ENDFUNCTION
   ```

   Correct function header and types **[1]**. Check both inclusive bounds **[1]**. Return a Boolean on every path that also excludes the reserved code **[1]**. Accept equivalent logic such as `NOT (Score < 0 OR Score > 100 OR Score = 99)`. Check that 98 and 100 pass while 99 fails. **[3]**
3.

   ```text
   PROCEDURE AddScore(
       BYVAL Score : INTEGER,
       BYREF Total : INTEGER,
       BYREF Count : INTEGER
   )
       IF IsValidScore(Score) AND Count < 3 THEN
           Total <- Total + Score
           Count <- Count + 1
       ENDIF
       Score <- 0
   ENDPROCEDURE
   ```

   Procedure with three integer parameters and correct passing modes **[1]**. Call the validation function and require spare capacity **[1]**. Update both reference parameters only on acceptance **[1]**. Reset the local score after the decision on every path **[1]**. **[4]**
4. `Score = 12` after both calls because only its local copy is reset **[1]**. The first call changes `Total` to 42 and `Count` to 3 through the references **[1]**. The second leaves them at 42 and 3 because the limit has been reached **[1]**. **[3]**

---

<span id="question-6-mark-scheme-8" class="legacy-anchor" aria-hidden="true"></span>

### Question 6 Indicative Marking Points [8]

1. Add an “Edit bay” option that retains the scanned parcel code **[1]**. This saves a second parcel scan for each bay correction **[1]**. Have workers correct the same sample assignments on both versions and keep the change if they finish faster without extra misroutes **[1]**. Accept other justified changes with a clear trial decision. **[3]**
2. The replacement is a stub **[1]**. The log confirms that the app passed the intended bay code for this parcel **[1]**. The stub returns `TRUE` regardless of physical output, so success gives no evidence that a label was printed **[1]**. **[3]**
3. Corrective **[1]**. Restoring the specified link between each parcel and its own bay fixes a fault in existing behaviour **[1]**. **[2]**

---

<span id="question-7-mark-scheme-15" class="legacy-anchor" aria-hidden="true"></span>

### Question 7 Indicative Marking Points [15]

Example:

```text
DECLARE BookingCount : INTEGER
DECLARE TotalIncome : REAL
DECLARE RequestedCode : STRING
DECLARE Found : BOOLEAN
DECLARE Index : INTEGER

BookingCount <- 0
TotalIncome <- 0

REPEAT
    INPUT RequestedCode

    IF RequestedCode <> "END" THEN
        Found <- FALSE
        Index <- 1

        WHILE Index <= 10 AND Found = FALSE
            IF Workshop[Index].Code = RequestedCode THEN
                Found <- TRUE
            ELSE
                Index <- Index + 1
            ENDIF
        ENDWHILE

        IF Found = FALSE THEN
            OUTPUT "Code not found"
        ELSE
            IF Workshop[Index].PlacesLeft = 0 THEN
                OUTPUT "Full"
            ELSE
                Workshop[Index].PlacesLeft <-
                    Workshop[Index].PlacesLeft - 1
                BookingCount <- BookingCount + 1
                TotalIncome <- TotalIncome + Workshop[Index].Fee
                OUTPUT "Booked"
            ENDIF
        ENDIF
    ENDIF
UNTIL RequestedCode = "END" OR BookingCount = 5

OUTPUT BookingCount
OUTPUT TotalIncome

IF BookingCount > 0 THEN
    OUTPUT TotalIncome / BookingCount
ENDIF
```

| Requirement | Marks |
|---|---:|
| initialise count and income | 1 |
| repeat requests and stop at `"END"` before processing it | 1 |
| stop after the fifth success without asking again | 1 |
| reset search state for each request | 1 |
| keep all array access within 1–10 | 1 |
| compare the current code to the request | 1 |
| advance on mismatch and retain the matching index | 1 |
| display `"Code not found"` for an absent code | 1 |
| display `"Full"` for a matching workshop with no places left | 1 |
| decrease the matched workshop's places by exactly 1 for each success only | 1 |
| increase the booking count by exactly 1 for each success only | 1 |
| add the matched workshop's fee once for each success only | 1 |
| display correct success message | 1 |
| output the final count and total income, including zero totals | 1 |
| calculate and output the mean only for a positive count | 1 |
| **Total** | **15** |

Equivalent correct pseudocode is also valid. The search must not access `Workshop[11]`.

---

## Result Review

| Score | Interpretation | Next action |
|---:|---|---|
| 60–75 | Check for any part left blank | solve any missed task in full before retesting |
| 45–59 | Core skills work but are inconsistent | revisit the two weakest chapters |
| 30–44 | Several design/programming gaps remain | redo worked examples before retesting |
| 0–29 | Foundations are not yet secure | study Chapters 9–12 in sequence |

Use each question score to guide revision. For example, 60 marks could still mean no credit for Question 7. Practise that whole task if you missed the stopping condition or zero-booking case. These bands do not predict grades.

**Total: 75 marks**
