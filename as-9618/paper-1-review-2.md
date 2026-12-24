# AS 9618 Paper 1 Mixed Review — Set B

> **Original practice paper:** an independent second set with new scenarios, data and question combinations.

## Instructions

- Syllabus: **9618, examinations 2027–2029, Version 3**
- Recommended time: **1 hour 30 minutes**
- Total: **75 marks**
- Do not use a calculator.
- Answer all eight questions.
- Show working and develop explanations in the context given.

### Coverage and assessment objectives

These are planning weights for this practice paper. A question can assess several skills. The figures are not official allocations or measured difficulty.

| Question | Section | Marks | AO1 | AO2 |
|---:|---|---:|---:|---:|
| 1 | 1 Information representation | 9 | 6 | 3 |
| 2 | 2 Communication | 9 | 5 | 4 |
| 3 | 3 Hardware | 10 | 6 | 4 |
| 4 | 4 Processor fundamentals | 9 | 5 | 4 |
| 5 | 5 System software | 9 | 5 | 4 |
| 6 | 6 Security, privacy and data integrity | 9 | 6 | 3 |
| 7 | 7 Ethics and ownership | 10 | 6 | 4 |
| 8 | 8 Databases | 10 | 6 | 4 |
| **Total** | **Sections 1–8** | **75** | **45** | **30** |

## Question 1 — Information Representation [9]

1. State a general rule for forming the two’s complement of a positive binary value. Use it to represent denary `-52` in eight bits. **[2]**
2. Explain what borrowing one unit from the next higher binary column adds to the current column. Subtract unsigned `00101111` from unsigned `10100010`, giving an 8-bit result. **[2]**
3. State what colour depth means. Calculate the uncompressed size in MiB of an `800 × 600` bitmap with 24-bit colour. An exact fraction is acceptable. **[3]**
4. Describe how vector graphics represent a shape. Explain why lossy compression is unsuitable for source program text. **[2]**

## Question 2 — Communication [9]

A research station sends data to a city laboratory.

1. Explain why client-server networking is appropriate for centrally managed user accounts. **[2]**
2. Describe the link arrangement in a mesh. The station has routes to the laboratory via relay X and via relay Y. Explain how a packet reaches the laboratory if the link to X fails. **[3]**
3. Describe how a router uses an IP address and a routing table to forward a packet. **[2]**
4. Explain why a geostationary satellite can serve a wide area and why this type of link has appreciable delay. **[2]**

## Question 3 — Hardware [10]

1. Describe how a microphone converts speech into data that can be stored by a computer. **[3]**
2. Describe how a solid-state drive stores and retrieves a bit using a floating-gate transistor. **[3]**
3. A simulator uses a VR headset. Explain how stereoscopic displays and motion tracking create an updated view. **[3]**
4. State the purpose of a buffer when data is sent to an output device. **[1]**

## Question 4 — Processor Fundamentals [9]

1. Explain the role of the status register after a comparison instruction. **[2]**
2. Write one instruction to load immediate value `18` and one to store the accumulator at address `42`. **[2]**
3. The processor runs `CMP #18`, `JPE 60`, `JPN 80` in sequence. Which address does it jump to for each starting accumulator value, `18` and `17`? Explain both choices. **[2]**
4. State the types of signal carried by HDMI and by VGA. Use this information to choose a single cable for digital video and sound on a monitor with both ports. **[3]**

## Question 5 — System Software [9]

1. Explain how defragmentation improves read performance on a magnetic disk. A laboratory also lost an experiment file yesterday. Identify a suitable utility for that problem and explain what it would need to recover the file. **[3]**
2. Explain what dynamic linking means. Two analysis programs use a shared DLL. After an update, only the older program reports that a library routine is missing. Suggest a cause and a remedy that keeps both programs working. **[3]**
3. Explain how Java source code is compiled and how the virtual machine executes the result. Why can the same compiled program run on different platforms? **[3]**

## Question 6 — Security, Privacy and Data Integrity [9]

An examination centre transfers candidate records between two authorised offices.

1. State two differences between validation and verification. **[2]**
2. Explain how a check digit can detect an incorrectly entered candidate number. **[2]**
3. A valid clerk account overwrote several marks. Transfer checks passed and the file was encrypted. Explain why these safeguards did not prevent the error, then give a way to recover the marks and a way to prevent a repeat. **[3]**
4. State the rule for even parity. Only row 3 and column 5 fail in a parity block. Assuming a single bit changed, identify the bit and explain how to check the correction. **[2]**

## Question 7 — Ethics and Ownership [10]

A recruitment system ranks applicants using a machine-learning model.

1. Explain how a model learns from examples. Describe two different sources of bias in training data and show how one could unfairly affect a recruitment ranking. **[4]**
2. Explain two controls that would make use of the ranking more accountable. **[4]**
3. Distinguish an FSF-style free-software licence from a commercial proprietary licence in terms of user rights. **[2]**

## Question 8 — Databases [10]

The database contains `MEMBER(MemberID, Name, Region)` and `LOAN(LoanID, MemberID, ItemID, LoanDate, Returned)`. Every loan has a unique ID and a member. `Returned` is a required Boolean field. `FALSE` means the item is still on loan.

1. Distinguish the roles of a primary key and a foreign key. Identify both in `LOAN` for the relationship with `MEMBER`. **[2]**
2. Describe how a database index speeds up searches and explain why it adds work when an indexed field changes. **[2]**
3. Write SQL to display `LoanID` and `LoanDate` for unreturned loans by member `M104`, newest date first. **[4]**
4. Explain how referential integrity applies when a `LOAN` row is inserted. **[2]**

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [9]

1. Invert all bits at the chosen width and add one **[1]**. For 52, `00110100` becomes `11001011` then `11001100` **[1]**. Accept an equivalent rule and result. **[2]**
2. The borrowed unit has twice the current column’s place value, so it adds binary `10` to that column **[1]**. `10100010 − 00101111 = 01110011` **[1]**. **[2]**
3. Colour depth is the number of bits representing the colour of one pixel **[1]**. `800 × 600 × 24 ÷ 8 = 1 440 000` bytes **[1]**, giving `1 440 000 / 1 048 576` MiB or approximately `1.37` MiB **[1]**. **[3]**
4. A vector file describes a shape using geometric properties such as coordinates and radius **[1]**. Losing even one character could alter a program’s meaning or make it fail to compile **[1]**. **[2]**

<span id="question-2-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [9]

1. Server centrally stores/authenticates account data **[1]**, so policies, permissions and backups can be applied consistently to clients **[1]**. **[2]**
2. Mesh nodes have multiple interconnections, which can provide alternative paths **[1]**. The station uses Y because the link to X failed **[1]**. Y forwards the packet towards the laboratory using its destination address **[1]**. **[3]**
3. Router reads destination IP **[1]** and uses the routing table/next-hop entry to select an outgoing interface **[1]**. **[2]**
4. A satellite at high altitude has line of sight to a large area of Earth **[1]**. The long journey up to the satellite and back down increases propagation delay **[1]**. **[2]**

<span id="question-3-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [10]

1. Sound vibrates a diaphragm **[1]**; transducer converts movement into a varying analogue electrical signal **[1]**; ADC samples/quantises it into digital data **[1]**. **[3]**
2. Charge is trapped or removed from a floating gate **[1]**; stored charge changes transistor threshold/conductivity to represent a bit state **[1]**; controller senses that state when reading **[1]**. **[3]**
3. Slightly different images are shown to each eye to produce depth **[1]**; sensors track head position/orientation **[1]**; processor renders a new viewpoint with low delay **[1]**. **[3]**
4. Temporarily holds data to compensate for different producer/device transfer rates. **[1]**

<span id="question-4-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 4 Indicative Marking Points [9]

1. It stores condition flags as bits **[1]**; flags record the comparison result for a later conditional jump **[1]**. **[2]**
2. `LDM #18` **[1]**; `STO 42` **[1]**. **[2]**
3. For `18` the comparison is equal, so `JPE` jumps to `60` **[1]**. For `17` it is unequal, so `JPE` falls through and `JPN` jumps to `80` **[1]**. **[2]**
4. HDMI carries digital audio and video **[1]**. VGA carries analogue video only **[1]**. Select HDMI because it carries both required signals on one cable **[1]**. **[3]**

<span id="question-5-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 5 Indicative Marking Points [9]

1. Defragmentation moves scattered fragments of a file into contiguous disk blocks **[1]**, reducing the head movement needed to read it **[1]**. A backup utility can recover the deleted file if a copy made before the loss is available **[1]**. **[3]**
2. Dynamic linking connects the program to external library routines at load time or during execution **[1]**. The update may have removed or renamed a routine the older program expects **[1]**. Install a compatible version alongside the new one or update the older program to use the new interface **[1]**. **[3]**
3. Java source is compiled to platform-independent bytecode **[1]**. The JVM interprets the bytecode or uses just-in-time compilation to produce native code **[1]**. A platform can run the same bytecode if it has a compatible JVM **[1]**. **[3]**

### Question 6 Indicative Marking Points [9]

1. Validation checks acceptability/rules while verification checks accurate transfer/entry **[1]**; validation can reject an invalid format/range but cannot prove a plausible value is correct, whereas verification compares with the source/second entry **[1]**. **[2]**
2. A calculation is applied to number digits and a check digit is stored **[1]**; entry is recalculated and mismatch indicates an error **[1]**. **[2]**
3. The checks detected no transfer error and encryption protects confidentiality. Neither determines whether an authorised edit is correct **[1]**. Restore the affected marks from a verified version saved before the edit **[1]**. Restrict the clerk’s write permission or require approval for mark changes **[1]**. **[3]**
4. Each checked group including its parity bit must have an even number of ones **[1]**. Invert the bit at row 3, column 5 and confirm both checks now pass **[1]**. **[2]**

<span id="question-7-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 7 Indicative Marking Points [10]

1. A model adjusts its parameters to learn patterns from training examples **[1]**. A group may be under-represented **[1]** or the labels may reflect biased past decisions **[1]**. For example, learning from past biased rejections can lower the ranking of equally qualified applicants from that group **[1]**. Accept other distinct sources and a linked consequence. **[4]**
2. Audit error rates by applicant group **[1]** so reviewers can identify and investigate unequal outcomes **[1]**. Provide a human appeal process **[1]** so a reviewer can correct a rejection based on inaccurate data **[1]**. Accept other controls with their effects. **[4]**
3. A free-software licence protects the freedom to run, study, modify and redistribute software **[1]**. A proprietary licence may restrict changes or redistribution **[1]**. Charging for software alone does not determine those rights. **[2]**

<span id="question-8-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 8 Indicative Marking Points [10]

1. A primary key uniquely identifies a row and a foreign key references a key in a related table **[1]**. In `LOAN` the primary key is `LoanID` and the foreign key to `MEMBER` is `MemberID` **[1]**. **[2]**
2. An index maps search values to row locations so a full scan can often be avoided **[1]**. A change to an indexed value requires updating its index entry as well as the row **[1]**. **[2]**
3.

   ```sql
   SELECT LoanID, LoanDate
   FROM LOAN
   WHERE MemberID = 'M104' AND Returned = FALSE
   ORDER BY LoanDate DESC;
   ```

   Correct fields/table **[1]**; member condition **[1]**; returned condition joined by `AND` **[1]**; descending date order **[1]**. **[4]**
4. The inserted `MemberID` must match an existing primary-key value in `MEMBER` **[1]**; otherwise the DBMS rejects the row/prevents an orphan record **[1]**. **[2]**
