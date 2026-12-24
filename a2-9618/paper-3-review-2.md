# A2 9618 Paper 3 Advanced Theory Review — Set B

> **Original practice paper:** an independent second set for Sections 13–20. It uses new contexts and does not reproduce official questions, mark schemes or Set A scenarios.

## Instructions

- Syllabus: **9618, examinations 2027–2029, Version 3**
- Recommended time: **1 hour 30 minutes**
- Total: **75 marks**
- Do not use a calculator.
- Answer all eight questions.
- Show every Boolean and floating-point step that is required.
- Attempt the complete paper before opening the indicative marking points.

### Coverage and assessment objectives

These are planning weights for this practice paper. A question can assess several skills. The figures are not official allocations or measured difficulty.

| Question | Section | Marks | AO1 | AO2 |
|---:|---|---:|---:|---:|
| 1 | 13 Data representation | 9 | 4 | 5 |
| 2 | 14 Communication and internet technologies | 10 | 8 | 2 |
| 3 | 15 Hardware and virtual machines | 9 | 3 | 6 |
| 4 | 16 System software | 10 | 8 | 2 |
| 5 | 17 Security | 9 | 7 | 2 |
| 6 | 18 Artificial intelligence | 10 | 8 | 2 |
| 7 | 19 Computational thinking and problem-solving | 9 | 0 | 9 |
| 8 | 20 Further programming | 9 | 7 | 2 |
| **Total** | **Sections 13–20** | **75** | **45** | **30** |

## Question 1 — Scientific Data [9]

A satellite uses an 8-bit two's-complement mantissa (binary point after the sign bit) and a 5-bit two's-complement exponent. A stored value has mantissa `11101000` and exponent `00101`.

1. State how to obtain a floating-point value from its mantissa and exponent. Calculate the denary value stored here. Explain the rule for adjusting an exponent when normalising by left shifts and give the normalised bit patterns. **[4]**
2. For a fixed word length, explain how the numbers of mantissa and exponent bits affect precision and range respectively. **[2]**
3. Compare random and sequential file organisation for retrieving one named satellite record and processing every record in key order. **[3]**

## Question 2 — Resilient Communication [10]

A live translation service streams audio between users in different countries.

1. Explain two distinct responsibilities of TCP and one of IP. **[3]**
2. Describe how a router uses a routing table when forwarding a packet. **[2]**
3. Compare POP3 and IMAP for a user who reads the same mailbox on several devices. **[3]**
4. Describe how packet switching allows users to share a link. Explain one effect of congestion on the translation service. **[2]**

## Question 3 — Parallel Rendering [9]

A studio uses virtual machines on a multicore server to render animation frames.

1. Describe parallel processing and give one general reason why doubling the number of cores may fail to halve the execution time. Explain why the studio could assign different frames to different cores. **[3]**
2. State the rules for the shape and size of a Karnaugh map group and explain why opposite edges can be adjacent. For this four-input control circuit, identify the groups and the variables removed. Derive a minimal sum-of-products expression. **[6]**

   | AB \ CD | 00 | 01 | 11 | 10 |
   |---|---:|---:|---:|---:|
   | 00 | 1 | 0 | 0 | 1 |
   | 01 | 0 | 0 | 0 | 0 |
   | 11 | 0 | 1 | 1 | 0 |
   | 10 | 1 | 0 | 0 | 1 |

## Question 4 — Memory and Scheduling [10]

One processor has three ready tasks in queue order at time 0. Report R needs 6 time units, request A needs 1 and request B needs 2. None blocks. Ignore switching time for part 1.

1. State what round robin does with an unfinished ready task when its time slice expires. Show the timeline for a time slice of 2. When does B finish under round robin and under first-come-first-served? **[3]**
2. Explain the effect of choosing a time slice that is extremely short. **[2]**
3. Describe how a page table supports virtual memory address translation. **[3]**
4. Distinguish a page fault from disk thrashing. **[2]**

## Question 5 — Trusted Update [9]

An Atlas device requires an Atlas signature on every update. A separate company, Birch, distributes the files.

1. Explain how the device can check a downloaded file against a trusted reference digest. **[2]**
2. Atlas signs only a release note containing the version number. The signature verifies using Atlas's authenticated public key. Explain what this establishes, why it leaves the update file unverified and how Atlas could change what it signs to cover the file. **[3]**
3. Apart from checking the signer's identity, explain two checks the device should perform on a signing certificate. **[2]**
4. A different update has a valid signature over the file itself. Its trusted certificate binds the signing key to Birch. Decide whether the device should install this update and explain your decision using the identity that the Certificate Authority certified. **[2]**

## Question 6 — Intelligent Crop System [10]

A system classifies leaf images and recommends treatment.

1. Explain how reinforcement learning uses rewards and penalties, and state what a regression method predicts. **[3]**
2. Explain the roles of weights, an activation function and backpropagation in an artificial neural network. **[3]**
3. Compare supervised and unsupervised learning for the crop data. **[2]**
4. Explain why deep learning is suitable for identifying complex features in leaf images. **[2]**

## Question 7 — Choosing Algorithms [9]

A warehouse retires batches of product codes. The codes are unique integers in an unsorted, array-based linked list. Global arrays `Data[0:5]` and `Link[0:5]` hold values and next indexes. Global integers `Head` and `Free` identify the first active and first free nodes. Either list ends at −1. Together they contain every array position exactly once.

1. Write complete pseudocode for `RetireBelow(BYVAL Limit : INTEGER, BYREF Count : INTEGER)`. In one pass, remove **every** active code strictly below `Limit`. Push each removed node onto the front of the free list as you encounter it. Keep the other nodes in their original order and return the number removed in `Count`. Handle empty lists and adjacent removals. **[7]**
2. Initially `Head=2`, `Free=0`, `Data=[0, 50, 20, 15, 35, 42]` and `Link=[-1, 3, 4, 5, 1, -1]`. Trace calls with limits 35 and then 51, using the first result as the second input. Give the active and free chains by index and `Count` after each call. **[2]**

## Question 8 — Program Design [9]

A parcel depot imports packing orders from files. Its `Label` class has a `copies()` method that returns 1 and a `paperLength()` method that returns `8 * copies()` in centimetres. The subclass `ExportLabel` overrides only `copies()`, returning 3.

1. A variable of type `Label` refers to an `ExportLabel` object. State the result of calling `paperLength()` through this variable and explain which implementation of each method runs. **[3]**
2. Distinguish composition (a form of containment) from inheritance. Each packing order owns its label objects, which exist only for that order. Which relationship models the order and its labels, and why? **[2]**
3. Using `LDM`, `STO` and `JPE`, explain how immediate loading differs from storing a value, including the meaning of each operand. Then write the instruction to jump to `MATCH` if the preceding comparison was true. **[3]**
4. State why file resources should be closed even when an exception occurs. **[1]**

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [9]

1. Multiply the signed fractional mantissa by two raised to the signed exponent **[1]**. Here (−24/128) × 2⁵ = −6 **[1]**. Decrease the exponent by one per left shift because each shift doubles the mantissa **[1]**. After two shifts the normalised mantissa is `10100000` and the exponent is `00011` **[1]**. Accept a correct worked calculation as evidence of the multiplication rule. **[4]**
2. More mantissa bits provide finer steps between values at the same exponent, improving precision **[1]**. More exponent bits represent a wider interval of powers of two, increasing the range of magnitudes **[1]**. Accept the reverse effects for fewer bits. **[2]**
3. Random organisation calculates a location from the key, supporting direct retrieval **[1]**; sequential organisation stores records in key order for ordered batch processing **[1]**; a sequential search may read preceding records before finding one target **[1]**. **[3]**

<span id="question-2-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [10]

1. TCP restores byte order using sequence numbers **[1]** and recovers missing data by retransmission **[1]**. Other distinct functions include flow control and connection management. IP forwards datagrams across networks using destination addresses **[1]**. **[3]**
2. Router reads destination IP address and matches it to the most specific route **[1]**; forwards packet through the indicated next hop/interface, or uses a default route **[1]**. **[2]**
3. POP3 downloads messages to a client and may remove the server copy **[1]**; IMAP keeps messages and folders on the server and synchronises their state **[1]**; IMAP is therefore more suitable when read/unread state and folders must remain consistent across devices **[1]**. **[3]**
4. Packets from different sources take turns on the same link without reserving a circuit for each user **[1]**. Queuing can delay some packets beyond their playback time, causing gaps in the translated audio **[1]**. Accept another explained effect on the live service. **[2]**

<span id="question-3-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [9]

1. Multiple processing units execute parts of a workload simultaneously **[1]**. Serial sections still run on one core, limiting the speed-up **[1]**. Accept another explained limit, such as synchronisation overhead. A frame that does not depend on the preceding frame's result can start before that frame finishes **[1]**. **[3]**
2. Group adjacent 1s in rectangles containing a power of two cells **[1]**. Gray-code ordering means the first and last labels on each axis differ by one bit, so the edges meet **[1]**. Group the four corners **[1]** and pair row `AB=11`, columns `01` and `11` **[1]**. The corners eliminate A and C, and the pair eliminates C **[1]**. The result is `(NOT B AND NOT D) OR (A AND B AND D)` **[1]**. **[6]**

<span id="question-4-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 4 Indicative Marking Points [10]

1. The scheduler pre-empts the task and returns it to the rear of the ready queue **[1]**. Round robin runs R 0–2, A 2–3, B 3–5, R 5–7 and R 7–9 **[1]**. B finishes at 5 under round robin and 9 under FCFS **[1]**. **[3]**
2. More frequent context switches consume processor time saving/restoring state **[1]**, reducing useful throughput **[1]**. **[2]**
3. Virtual address is split into page number and offset **[1]**; page number indexes the page table to find a frame or not-present flag **[1]**; frame address plus offset gives the physical address **[1]**. **[3]**
4. Page fault occurs when one referenced page is not in RAM and must be loaded **[1]**; thrashing is sustained excessive page swapping, leaving little time for useful execution **[1]**. **[2]**

<span id="question-5-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 5 Indicative Marking Points [9]

1. Hash the downloaded file using the same algorithm as the reference **[1]**. Compare the two digests and reject a mismatch because the file differs from the original **[1]**. **[2]**
2. Verification supports Atlas as the source of the unchanged release note **[1]**. A different file could accompany that same version number because the note does not bind the file contents **[1]**. Atlas could include the file digest in the note before signing it, or digitally sign the file itself **[1]**. **[3]**
3. Verify the chain to a trusted authority to establish that the key binding is authentic **[1]**. Check the validity dates to reject an expired certificate or one not yet valid **[1]**. Accept equivalent checks with distinct purposes, such as revocation or permitted signing use. **[2]**
4. Reject the update **[1]**. The authority certified Birch's key, so this signature authenticates the distributor and gives no evidence of a signature by Atlas, the required publisher **[1]**. **[2]**

<span id="question-6-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 6 Indicative Marking Points [10]

1. An agent receives a reward for a desirable action **[1]** and a penalty / lower reward for an undesirable action, then adjusts its policy to maximise future reward **[1]**; regression predicts a continuous numerical value from input variables **[1]**. **[3]**
2. Weights scale connections/signals **[1]**; activation function transforms a neuron's combined input/output and can add non-linearity **[1]**; backpropagation propagates error gradients backwards to update weights/biases **[1]**. **[3]**
3. Supervised training uses leaf photographs labelled with known diseases to predict a diagnosis **[1]**. Unsupervised learning can group unlabelled leaves by similar patterns of damage **[1]**. **[2]**
4. Multiple hidden layers can learn successive/hierarchical features **[1]**, allowing complex image patterns to be represented and classified **[1]**. **[2]**

<span id="question-7-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 7 Indicative Marking Points [9]

1. Initialise traversal from `Head` with a null predecessor and a zero count **[1]**. Visit the whole active chain once without indexing −1 or following a recycled link **[1]**. Apply the strict comparison and keep the last retained predecessor across consecutive removals **[1]**. Update the head correctly, including repeated head removals **[1]**. Bypass other removed nodes without reordering the survivors **[1]**. Push every removed index onto the current free chain in encounter order **[1]**. Return the correct total for zero, one or several removals **[1]**. Accept equivalent one-pass solutions. **[7]**

```text
PROCEDURE RetireBelow(BYVAL Limit : INTEGER, BYREF Count : INTEGER)
    DECLARE Current, Previous, Following : INTEGER
    Current <- Head
    Previous <- -1
    Count <- 0
    WHILE Current <> -1
        Following <- Link[Current]
        IF Data[Current] < Limit THEN
            IF Previous = -1 THEN
                Head <- Following
            ELSE
                Link[Previous] <- Following
            ENDIF
            Link[Current] <- Free
            Free <- Current
            Count <- Count + 1
        ELSE
            Previous <- Current
        ENDIF
        Current <- Following
    ENDWHILE
ENDPROCEDURE
```

2. After 35, the code 35 stays. Active `4→1→5→−1`, free `3→2→0→−1`, `Count=2` **[1]**. After 51, active `−1`, free `5→1→4→3→2→0→−1`, `Count=3` **[1]**. **[2]**

<span id="question-8-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 8 Indicative Marking Points [9]

1. The result is `8 × 3 = 24` cm **[1]**. The object inherits `paperLength()` from `Label` **[1]**. Its call to `copies()` selects the override in `ExportLabel` because that is the object's runtime class **[1]**. **[3]**
2. Composition represents a whole owning its parts, whereas inheritance represents a specialised type of a superclass **[1]**. Use composition because a packing order owns labels whose lifetime ends with that order **[1]**. **[2]**
3. `LDM #n` copies the literal operand into ACC **[1]**. `STO address` writes ACC to the memory location specified by the operand **[1]**. Use `JPE MATCH` **[1]**. **[3]**
4. Closing releases the file handle and lets a writer flush buffered data. Java try-with-resources also closes the file on an exception. **[1]**
