# AS 9618 Paper 1 Mixed Review — Set A

> **Original practice paper:** independently written for revision. It is not an official Cambridge paper and does not reproduce a past-paper question.

## Instructions

- Syllabus: **9618, examinations 2027–2029, Version 3**
- Recommended time: **1 hour 30 minutes**
- Total: **75 marks**
- Do not use a calculator.
- Answer all eight questions.
- Show all working and use precise technical language.
- Attempt the complete paper before opening the indicative marking points.

### Coverage and assessment objectives

These are planning weights for this practice paper. A question can assess several skills. The figures are not official allocations or measured difficulty.

| Question | Section | Marks | AO1 | AO2 |
|---:|---|---:|---:|---:|
| 1 | 1 Information representation | 10 | 6 | 4 |
| 2 | 2 Communication | 9 | 5 | 4 |
| 3 | 3 Hardware | 9 | 5 | 4 |
| 4 | 4 Processor fundamentals | 10 | 6 | 4 |
| 5 | 5 System software | 9 | 5 | 4 |
| 6 | 6 Security, privacy and data integrity | 9 | 6 | 3 |
| 7 | 7 Ethics and ownership | 9 | 6 | 3 |
| 8 | 8 Databases | 10 | 6 | 4 |
| **Total** | **Sections 1–8** | **75** | **45** | **30** |

## Question 1 — Information Representation [10]

A sound library digitises short recordings.

1. State how hexadecimal place values change from right to left. Use this rule to convert `7D3` to denary. **[2]**
2. Represent denary `-37` as an 8-bit two's complement value. **[2]**
3. Explain how sampling resolution and sampling rate affect sound quality and file size. **[4]**
4. State why run-length encoding is unlikely to compress a complex music recording effectively. **[2]**

## Question 2 — Communication [9]

A college connects two buildings using a network.

1. Distinguish between a LAN and a WAN. **[2]**
2. A building uses a star topology with a central switch. The switch has learned that the destination MAC address is on port 7. Describe the links in this topology and how the switch uses the frame's address to deliver this frame. **[3]**
3. Explain one difference between a public and a private IP address and one resulting security implication. **[2]**
4. Give one reason for using fibre-optic cable and one possible limitation. **[2]**

## Question 3 — Hardware [9]

A delivery company equips drivers with mobile terminals.

1. Explain the role of an input device, an output device and secondary storage in this system. Give one suitable example of each. **[3]**
2. Describe how a laser printer produces a page. **[3]**
3. The company chooses solid-state storage. Give two contextual advantages and one contextual disadvantage compared with magnetic storage. **[3]**

## Question 4 — Processor Fundamentals [10]

A processor executes an instruction to add a value from memory to the accumulator.

1. Describe the roles of the PC, MAR, MDR and CIR during the fetch stage. **[4]**
2. Explain the purpose of decoding an instruction. For this addition, explain what happens during execution if the accumulator holds 13 and the specified memory location holds 7. **[2]**
3. State two factors, other than clock speed, that can affect processor performance. **[2]**
4. Explain how an interrupt can be handled without losing the current program state. **[2]**

## Question 5 — System Software [9]

A programmer is building an image converter. The converter and a preview program both need to decode PNG files. A tested PNG decoder is available as a shared dynamic link library (DLL).

1. State three functions of an operating system. **[3]**
2. Distinguish between a compiler and an interpreter. **[2]**
3. Explain how using program libraries could save work when building the converter and when fixing a decoder fault that affects both programs. **[2]**
4. A converted image is missing its last row. The original has rows numbered 0 to 479. Describe two ways to use an integrated development environment (IDE) to investigate the missing row. **[2]**

## Question 6 — Security, Privacy and Data Integrity [9]

A medical appointment system stores personal data.

1. Distinguish between data security, data privacy and data integrity. **[3]**
2. Explain how encryption protects appointment data and why encryption alone cannot prevent every unauthorised change or deletion. **[3]**
3. Describe one access-control measure and one backup measure that reduce different risks to the data. **[2]**
4. State one limitation of using a checksum to protect data integrity. **[1]**

## Question 7 — Ethics and Ownership [9]

A navigation application collects journey data and recommends routes.

1. Identify two ethical concerns raised by collecting detailed journey data. **[2]**
2. Explain two measures the developer could use to address those concerns. **[4]**
3. Distinguish between copyright and a software licence. **[2]**
4. State one reason why acknowledging an open-source component may still be required. **[1]**

## Question 8 — Databases [10]

The ticket office stores these fields in one relation before splitting it into tables.

`BOOKING(BookingID, CustomerID, CustomerName, EventID, EventName, VenueID, VenueName, SeatNo)`

Each unique `BookingID` records one seat for one customer at one event. Assume there is no other candidate key. All fields are atomic and required. Each customer, event and venue ID determines its own name. Each event uses one venue. Seat numbers can recur at other events.

1. State the primary key used to identify a booking. **[1]**
2. State the conditions for First Normal Form (1NF) and Second Normal Form (2NF). Explain why this relation already satisfies both conditions. **[3]**
3. Split the relation into Third Normal Form (3NF). Show the primary and foreign keys and use one dependency to justify why a split is necessary. **[4]**
4. A proposed extra table is `EXTRA(BookingID, ServiceCode, CustomerID, Quantity)`. Its only candidate key is `(BookingID, ServiceCode)`. A booking can include several services. Identify a partial dependency and explain how to remove it using your tables from part 3. **[2]**

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [10]

1. The rightmost digit has weight 1 and each step left multiplies the weight by 16 **[1]**. `7 × 256 + 13 × 16 + 3 = 2003` **[1]**. **[2]**
2. Start with `37 = 00100101` and invert then add one, or compute `256 − 37` **[1]**. The 8-bit result is `11011011` **[1]**. **[2]**
3. Higher sampling rate records more measurements per second and can represent higher frequencies/more detail **[1]** but stores more samples and increases file size **[1]**. Greater resolution uses more bits per sample, representing amplitude more precisely/reducing quantisation error **[1]** but increases file size **[1]**. **[4]**
4. RLE is effective for long runs of identical values **[1]**; complex audio changes frequently, so runs are short and run metadata may increase size **[1]**. **[2]**

<span id="question-2-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [9]

1. LAN covers a limited geographic area and is normally owned/managed by one organisation **[1]**; WAN covers a large area and uses third-party telecommunications infrastructure / connects LANs **[1]**. **[2]**
2. Each device has a separate link to the central switch **[1]**. The switch looks up the frame's destination MAC address in its forwarding table **[1]**. For this address it forwards the frame only on port 7 **[1]**. **[3]**
3. A public address is globally routable whereas a private address is used on internal networks **[1]**. Private addressing limits direct exposure, but access still depends on routing and security controls **[1]**. **[2]**
4. Benefit: high bandwidth, low attenuation or immunity to electromagnetic interference **[1]**; limitation: higher installation/equipment cost or more difficult repair/termination **[1]**. **[2]**

<span id="question-3-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [9]

1. One mark for each correct role with a suitable contextual example: input captures data, such as GPS/touch screen; output communicates information, such as screen/speaker; secondary storage retains programs/data without power, such as flash storage. **[3]**
2. A laser forms an electrostatic image on the charged drum **[1]**. Toner adheres to the image and transfers to the paper **[1]**. Heated rollers fuse it to the paper **[1]**. **[3]**
3. Two contextual advantages, such as no moving heads to damage on a bumpy road and lower power use to extend battery life **[2]**. One contextual disadvantage, such as higher cost per GiB across the fleet **[1]**. **[3]**

<span id="question-4-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 4 Indicative Marking Points [10]

1. The PC holds the next instruction address **[1]**. It is copied to the MAR for a memory read **[1]**. The instruction returns through the MDR **[1]** and is copied to the CIR, with the PC incremented during the fetch **[1]**. Accept equivalent timing once the address has been copied. **[4]**
2. The control unit interprets the opcode and operand information to identify the operation and data needed **[1]**. The processor reads 7 from memory and the ALU adds it to 13, leaving 20 in the accumulator **[1]**. **[2]**
3. Any two: processor type, number of cores, bus width, cache size/level/speed. **[2]**
4. Processor completes the current instruction and saves register/program state **[1]**; runs the interrupt service routine, restores state and resumes the interrupted program **[1]**. **[2]**

<span id="question-5-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 5 Indicative Marking Points [9]

1. Any three: process scheduling, memory management, peripheral management, file management, security/user management, user interface, platform for applications. **[3]**
2. Compiler translates a complete program and produces object/executable code **[1]**; interpreter translates and executes one statement at a time without producing a standalone executable **[1]**. **[2]**
3. Calling the tested PNG routines saves writing a decoder for the converter **[1]**. Replacing the shared DLL with a compatible corrected version can fix both programs without editing each program's source **[1]**. Link each saving to its development or maintenance task. **[2]**
4. Set a breakpoint when the row index reaches 478 to pause just before the missing row **[1]**. Step through the increment and loop test to see whether the program exits before writing row 479 **[1]**. Other distinct actions linked to the missing row, such as watching the last row index written, are valid. Tool names alone earn no marks. **[2]**

### Question 6 Indicative Marking Points [9]

1. Security protects data from unauthorised access/damage **[1]**; privacy controls lawful/appropriate collection and use of personal data **[1]**; integrity means data remains accurate, complete and unaltered except by authorised action **[1]**. **[3]**
2. Encryption converts plaintext data into ciphertext using a key **[1]**; a person without the required key cannot read the stolen or intercepted data **[1]**; encryption alone does not stop an authorised account or attacker with valid access from changing/deleting data, so access controls and backups are still required **[1]**. **[3]**
3. Restrict reception staff to scheduling fields so they cannot edit clinical notes **[1]**. Keep offline versions so a deleted appointment list can be restored **[1]**. Accept other measures linked to the relevant risk. **[2]**
4. Different corruptions can produce the same checksum / a checksum does not stop deliberate alteration / it detects but does not correct an error. **[1]**

### Question 7 Indicative Marking Points [9]

1. Any two: continuous location surveillance, use beyond original purpose, sharing/sale, re-identification, unfair route decisions, data breach risk. **[2]**
2. Give one mark per measure and one for its effect on a stated concern. Collect only a coarse location **[1]** to make a home address harder to infer **[1]**. Require separate consent before sharing journeys with advertisers **[1]** so users can refuse secondary use while keeping navigation **[1]**. Accept equivalent linked pairs. **[4]**
3. Copyright gives the creator legal rights over copying/distribution/adaptation **[1]**; a licence states the permissions and conditions under which another person may use the software **[1]**. **[2]**
4. The component's licence may require attribution or preservation of notices. **[1]**

<span id="question-8-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 8 Indicative Marking Points [10]

1. `BookingID`. **[1]**
2. 1NF requires atomic values with no repeating groups **[1]**. 2NF requires 1NF and no partial dependency of a non-key attribute on a candidate key **[1]**. Here each field holds one value for a single seat booking and the sole key, `BookingID`, is one attribute, so no part of a composite key can determine a non-key field **[1]**. **[3]**
3. `CUSTOMER(CustomerID PK, CustomerName)` and `VENUE(VenueID PK, VenueName)` **[1]**. `EVENT(EventID PK, EventName, VenueID FK)` **[1]**. `BOOKING(BookingID PK, CustomerID FK, EventID FK, SeatNo)` **[1]**. For example, `BookingID → CustomerID → CustomerName` makes the name transitively dependent on the booking key, so storing it only with its customer removes that 3NF violation **[1]**. Accept another valid dependency and justified split. **[4]**
4. `BookingID` alone determines `CustomerID`, so this non-key field depends on only part of the composite key **[1]**. Remove `CustomerID` from `EXTRA` and use its `BookingID` foreign key to retrieve the customer ID from `BOOKING` **[1]**. **[2]**
