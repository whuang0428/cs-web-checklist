# A2 9618 Paper 3 Advanced Theory Review — Set A

> **Original practice paper:** an independent cross-chapter review for Sections 13–20. It does not reproduce official questions or mark schemes.

## Instructions

- Syllabus: **9618, examinations 2027–2029, Version 3**
- Recommended time: **1 hour 30 minutes**
- Total: **75 marks**
- Do not use a calculator.
- Answer all eight questions.
- Use precise technical language and link every explanation to the stated context.
- Attempt the complete paper before reading the indicative marking points.

### Coverage Map

These are planning weights for this practice paper. A question can assess several skills. The figures are not official allocations or measured difficulty.

| Question | Section | Marks | AO1 | AO2 |
|---:|---|---:|---:|---:|
| 1 | 13 Data Representation | 10 | 4 | 6 |
| 2 | 14 Communication and Internet Technologies | 9 | 7 | 2 |
| 3 | 15 Hardware and Virtual Machines | 10 | 4 | 6 |
| 4 | 16 System Software | 9 | 7 | 2 |
| 5 | 17 Security | 9 | 6 | 3 |
| 6 | 18 Artificial Intelligence | 9 | 7 | 2 |
| 7 | 19 Computational Thinking and Problem-Solving | 10 | 3 | 7 |
| 8 | 20 Further Programming | 9 | 7 | 2 |
| **Total** | **Sections 13–20** | **75** | **45** | **30** |

---

## Question 1 — Data Representation [10]

A format stores an 8-bit two's-complement mantissa with the binary point immediately after its sign bit, and a 5-bit two's-complement exponent. Value = mantissa × 2^exponent.

1. Represent +6.75 and −6.75 in normalised form. Show the mantissa and exponent for each. **[4]**
2. Explain how to recognise a normalised non-zero mantissa and why normalisation improves the precision available. **[2]**
3. Explain approximation when storing 0.1, overflow, underflow and how repeated arithmetic can accumulate rounding error. Give a distinct explanation for each. **[4]**

---

## Question 2 — Communication [9]

1. State the purpose of the application, transport, internet and link layers in the TCP/IP model. **[4]**
2. Give three differences between circuit switching and packet switching. **[3]**
3. Explain how BitTorrent distributes a file between peers and state one implication of this model. **[2]**

---

## Question 3 — Hardware and Virtual Machines [10]

1. A simulation divides work among several processors. Explain one benefit and one limitation of parallel processing, then give two reasons to run its operating system in a virtual machine. **[4]**
2. A three-input circuit outputs 1 for input values `ABC = 001, 011, 100, 101` and 0 otherwise. Copy and complete this Karnaugh map. **[2]**

   | A \ BC | 00 | 01 | 11 | 10 |
   |---|---:|---:|---:|---:|
   | 0 | | | | |
   | 1 | | | | |

3. Mark the largest valid groups covering all the 1s. Identify the constant variables in each group, derive the product terms and write the complete minimal sum-of-products expression. **[4]**

---

## Question 4 — System Software [9]

1. Compare first-come-first-served and round-robin process scheduling. **[3]**
2. A six-page program has two frames in RAM, holding page 1 (loaded first) and page 4. It reads page 1, then page 2. Under first-in, first-out page replacement, identify which read causes a page fault and which page is replaced. Explain how the program can run with just these two frames. **[3]**
3. Describe the purpose of lexical analysis, syntax analysis and code generation during compilation. **[3]**

---

## Question 5 — Security [9]

1. Explain how asymmetric cryptography can provide confidentiality and authenticate the sender of a message. **[4]**
2. Explain the role of a digital certificate when establishing a TLS connection. **[3]**
3. Give one benefit and one limitation of quantum cryptography. **[2]**

---

## Question 6 — Artificial Intelligence [9]

1. Assume a finite weighted graph. A* reopens a node if a cheaper route is found and stops when the goal is selected. Compare how Dijkstra's algorithm and A* choose the next node. State the edge-weight and heuristic conditions for a shortest-path guarantee and explain how the heuristic can help. **[4]**
2. Explain how backpropagation changes an artificial neural network during training. **[3]**
3. Distinguish supervised and unsupervised learning. **[2]**

---

## Question 7 — Algorithms and Recursion [10]

A binary search tree stores unique integer keys in the global array `Nodes[0:19]`. Each record has integer fields `Key`, `Left` and `Right`; −1 means no child. `Root = -1` and `NextFree = 0` initially. Nodes are allocated consecutively; this task does not delete nodes.

1. Write the complete procedure `InsertKey(BYVAL NewKey : INTEGER, BYREF Inserted : BOOLEAN)`. Reject insertion if the array is full. Otherwise allocate a node, link it into the correct position (including an empty tree), update `NextFree`, and set `Inserted`. Do not call an unspecified insertion helper. Assume the new key is not already present. **[7]**
2. Write recursive `InOrder(Position : INTEGER)` to output the keys in ascending order. Include the empty-subtree case. **[3]**

---

## Question 8 — Further Programming [9]

For part 1, `ACC` is the accumulator, `M[n]` is the value at address `n` and `#n` denotes the literal decimal number `n`. Choose from these instructions.

| Instruction | Effect |
|---|---|
| `ADD n` | `ACC ← ACC + M[n]` |
| `SUB #n` | `ACC ← ACC − n` |
| `LDD n` | `ACC ← M[n]` |
| `LDM #n` | `ACC ← n` |
| `STO n` | `M[n] ← ACC` |

For part 2, two instructions are tested separately with the same memory contents and index register `IX = 4`. Only the locations shown contain the values below.

| Address | 30 | 34 | 48 |
|---|---:|---:|---:|
| Value | 48 | 17 | 62 |

After `LDI 30`, `ACC = 62`. After `LDX 30`, `ACC = 17`.

1. Address `25` holds a stock count of at least 6. Six items are issued. Write three low-level instructions to store the remaining count at address `40` without changing the original count. **[3]**
2. Identify the addressing modes used by `LDI 30` and `LDX 30`. For each, explain how the processor obtains the effective address from the operand. **[2]**
3. Parcel `P17` travels on route `N` and is cleared for `N`. Parcel `P18` travels on `S` but is cleared only for `N`. A third parcel, `P19`, is cleared for `S` but has no assigned route. A parcel has priority if it is cleared for the route it travels on. Use only these facts, with `route(parcel,routeCode)` and `cleared(parcel,routeCode)`.
   - Write the five `FACT` statements. **[1]**
   - Write one general `RULE priority(P) IF ...`. **[1]**
   - Write a `GOAL` for `P17` and another for `P18`. **[1]**
   - Give both results and justify the unsuccessful one. **[1]**

---

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [10]

1. `6.75 = 110.11₂ = 0.11011₂ × 2³`. Positive mantissa `01101100` **[1]**, exponent `00011` **[1]**. Negate the mantissa using two's complement: `10010100` **[1]**, with the same exponent `00011` **[1]**. The negative mantissa has value −108/128, giving −6.75 after scaling. **[4]**
2. The first two bits differ: `01` for positive and `10` for negative **[1]**; redundant leading sign bits are removed so available positions carry as many significant bits as possible **[1]**. **[2]**
3. 0.1 has a recurring binary expansion and a finite mantissa must approximate it **[1]**; overflow occurs when the result exceeds the representable magnitude/range **[1]**; underflow occurs when a non-zero magnitude is too small for the format's exponent range **[1]**; rounding at successive operations can compound rather than reproduce exact arithmetic **[1]**. **[4]**

<span id="question-2-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [9]

1. Application: services/protocols used by applications **[1]**; transport: end-to-end communication using ports, with ordering and retransmission when using TCP **[1]**; internet: logical addressing and routing packets **[1]**; link: local-network framing/media access and physical transfer **[1]**. **[4]**
2. Circuit establishes a dedicated route while packets may take different routes **[1]**; circuit reserves bandwidth while packet switching shares links **[1]**; circuit has predictable order/delay after setup while packets may be delayed, lost or reordered **[1]**. **[3]**
3. Peers download file pieces from other peers and can upload pieces they already hold **[1]**; distribution does not depend on one central file server, although availability depends on peers continuing to share **[1]**. **[2]**

<span id="question-3-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [10]

1. Independent work can execute simultaneously, reducing elapsed time/increasing throughput **[1]**; serial sections, synchronisation or communication overhead limit the improvement **[1]**. Any two distinct VM uses: isolate the simulation, run a different/legacy OS, restore a test snapshot, or share physical hardware between separate environments **[2]**. **[4]**
2. One mark for each complete row. **[2]**

   | A \ BC | 00 | 01 | 11 | 10 |
   |---|---:|---:|---:|---:|
   | 0 | 0 | 1 | 1 | 0 |
   | 1 | 1 | 1 | 0 | 0 |

3. Group row `A=0`, columns `01` and `11` **[1]**. Group row `A=1`, columns `00` and `01` **[1]**. No valid group of four exists. In the first group B varies, leaving `NOT A AND C`. In the second C varies, leaving `A AND NOT B` (both terms required) **[1]**. Write the complete expression `(NOT A AND C) OR (A AND NOT B)` **[1]**. Accept equivalent notation and either order. Two separate labels without a correct final OR earn at most 3 marks. **[4]**

<span id="question-4-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 4 Indicative Marking Points [9]

1. FCFS runs processes in arrival order and may make short jobs wait behind a long job **[1]**; round robin gives each ready process a time slice **[1]**; round robin improves responsiveness/fairness but causes context-switch overhead **[1]**. **[3]**
2. Only the read of page 2 faults because page 1 is resident **[1]**. FIFO replaces page 1, the first loaded, even though it was just read **[1]**. Each fixed-size page fits one frame. The system brings required pages into RAM from secondary storage on demand, so all six need not be resident together **[1]**. **[3]**
3. Lexical analysis groups source characters into tokens **[1]**; syntax analysis checks the token sequence against the language grammar **[1]**; code generation produces target/object code from the analysed program **[1]**. **[3]**

<span id="question-5-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 5 Indicative Marking Points [9]

1. Encrypt message with recipient's public key so only the recipient's private key decrypts it **[2]**; sign a digest with sender's private key and verify using the sender's authenticated public key **[2]**. **[4]**
2. Certificate binds an identity/domain to a public key **[1]**; it is signed by a trusted certificate authority **[1]**; the client checks the trust chain, validity and expected hostname before relying on the key **[1]**. **[3]**
3. Benefit: eavesdropping can be detected because measurement disturbs the quantum state **[1]**; limitation: specialised equipment, distance/rate constraints or high cost **[1]**. **[2]**

### Question 6 Indicative Marking Points [9]

1. Use non-negative edge weights for both algorithms **[1]**. Dijkstra selects the smallest known cost `g` from the start **[1]**. A* selects the smallest `g + h`, where `h` estimates the remaining cost **[1]**. A useful admissible estimate can reduce the number of nodes explored while preserving optimality under the stated assumptions. It never exceeds the true remaining cost and is zero at the goal **[1]**. **[4]**
2. Output is compared with the target to calculate error **[1]**; error contribution is propagated backwards through layers **[1]**; weights/biases are adjusted to reduce future error, usually using a learning rate/gradient **[1]**. **[3]**
3. Supervised learning trains on labelled input-output examples **[1]**; unsupervised learning finds patterns/clusters in unlabelled data **[1]**. **[2]**

<span id="question-7-mark-scheme-10" class="legacy-anchor" aria-hidden="true"></span>

### Question 7 Indicative Marking Points [10]

1. Full check with false result **[1]**; initialises new key and both child links **[1]**; handles empty root **[1]**; traverses from root and selects left/right by comparison **[2]**; attaches to the correct parent link **[1]**; updates allocation index and success result **[1]**. Equivalent complete algorithms are also valid. **[7]**

```text
PROCEDURE InsertKey(BYVAL NewKey : INTEGER, BYREF Inserted : BOOLEAN)
    DECLARE Current, Parent : INTEGER
    Inserted <- FALSE
    IF NextFree < 20 THEN
        Nodes[NextFree].Key <- NewKey
        Nodes[NextFree].Left <- -1
        Nodes[NextFree].Right <- -1
        IF Root = -1 THEN
            Root <- NextFree
        ELSE
            Current <- Root
            Parent <- -1
            WHILE Current <> -1
                Parent <- Current
                IF NewKey < Nodes[Current].Key THEN
                    Current <- Nodes[Current].Left
                ELSE
                    Current <- Nodes[Current].Right
                ENDIF
            ENDWHILE
            IF NewKey < Nodes[Parent].Key THEN
                Nodes[Parent].Left <- NextFree
            ELSE
                Nodes[Parent].Right <- NextFree
            ENDIF
        ENDIF
        NextFree <- NextFree + 1
        Inserted <- TRUE
    ENDIF
ENDPROCEDURE
```

2. Guards the null index **[1]**; recursive visit of left child before output **[1]**; output followed by recursive visit of right child **[1]**. **[3]**

```text
PROCEDURE InOrder(Position : INTEGER)
    IF Position <> -1 THEN
        CALL InOrder(Nodes[Position].Left)
        OUTPUT Nodes[Position].Key
        CALL InOrder(Nodes[Position].Right)
    ENDIF
ENDPROCEDURE
```

For keys `42, 18, 60, 27`, the traversal is `18, 27, 42, 60`. A call with −1 outputs nothing. A full tree must leave all stored nodes, `Root` and `NextFree` unchanged.

<span id="question-8-mark-scheme-9" class="legacy-anchor" aria-hidden="true"></span>

### Question 8 Indicative Marking Points [9]

1. `LDD 25` **[1]**, `SUB #6` **[1]**, `STO 40` **[1]**. Deduct the literal six from the stored count. **[3]**
2. `LDI 30` uses indirect addressing. The contents of location `30` give the effective address, `M[30] = 48` **[1]**. `LDX 30` uses indexed addressing. Adding the index register to the operand gives the effective address, `30 + IX = 34` **[1]**. Each mark requires the mode and its address calculation. **[2]**
3. `FACT route("P17","N")`, `FACT cleared("P17","N")`, `FACT route("P18","S")`, `FACT cleared("P18","N")` and `FACT cleared("P19","S")` **[1]**. `RULE priority(P) IF route(P,R) AND cleared(P,R)` must use the same parcel and route in both conditions **[1]**. `GOAL priority("P17")` and `GOAL priority("P18")` **[1]**. The first succeeds with `R = "N"`. The second fails because `P18` needs clearance for `S` but has clearance only for `N`. The clearance for `S` belongs to `P19` **[1]**. **[4]**

**Total: 75 marks**
