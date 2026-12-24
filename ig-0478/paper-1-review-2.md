# IGCSE 0478 Paper 1 Mixed Review — Set B

> **Original practice paper:** an independent second set. Its scenarios, values and questions are newly written.

## Instructions

- Syllabus: **0478, examinations 2026–2028, Version 6**
- Recommended time: **1 hour 45 minutes**
- Total: **75 marks**
- Do not use a calculator.
- Answer all six questions.
- Show working for every calculation and apply each answer to the stated context.

### Coverage and assessment objectives

The AO columns show the intended balance of this practice set. They are estimates. For a judgement mark, link your decision to a constraint or consequence in the question.

| Question | Topic | Marks | AO1 | AO2 | AO3 |
|---:|---|---:|---:|---:|---:|
| 1 | Data representation | 12 | 4 | 6 | 2 |
| 2 | Data transmission | 12 | 8 | 2 | 2 |
| 3 | Hardware | 14 | 10 | 1 | 3 |
| 4 | Software | 11 | 7 | 2 | 2 |
| 5 | The internet and its uses | 14 | 10 | 2 | 2 |
| 6 | Automated and emerging technologies | 12 | 6 | 2 | 4 |
| **Total** | **Topics 1–6** | **75** | **45** | **15** | **15** |

## Question 1 — Data Representation [12]

A sports club stores member numbers, badge images and short voice notes.

1. Show how the binary place values are used to convert the unsigned 8-bit number `10011101` to denary. **[2]**
2. Explain the division method and use it to convert denary `107` to hexadecimal. **[2]**
3. Perform the unsigned 8-bit addition `11001010 + 01011101` and explain how you recognise overflow. **[3]**
4. A colour badge is `320 × 200` pixels with a colour depth of 16 bits. State the formula for the uncompressed size in bits and calculate the size in KiB using `1 KiB = 1024 bytes`. **[3]**
5. Two storage options are offered for membership records. One keeps every character, the smaller one drops leading zeros from identifiers. Choose a compression type and justify your choice using IDs `0071` and `71`. **[2]**

## Question 2 — Data Transmission [12]

A theatre transmits ticket data between a front desk and a portable scanner.

1. Distinguish between simplex and full-duplex transmission. **[2]**
2. Explain why packet switching can use network links efficiently when many scanners are active. **[3]**
3. A byte is sent with odd parity. The received bits, including the parity bit, contain six `1` bits. State what the receiver concludes and give one limitation of parity. **[2]**
4. Describe how echo checking can detect an incorrectly transmitted ticket code. **[2]**
5. The scanner receives ticket 83 correctly. Its acknowledgement is lost and ticket 83 arrives again after a delay. Explain the repeat and assess two proposals: disable the timeout, or keep it and recognise duplicate tickets. Which should the theatre adopt? **[3]**

## Question 3 — Hardware [14]

A design studio uses workstations, a 3D printer and online storage.

1. State what the MAR and MDR store during a memory read. **[2]**
2. Describe the fetch stage from the PC to the CIR. **[4]**
3. Explain how a 3D printer produces a physical model from a digital design. **[3]**
4. Give two reasons why a capacitive touchscreen is suitable for a multi-touch design interface. **[2]**
5. Evaluate keeping the studio's only copy of its project files in the cloud compared with keeping it on one local workstation. Give one comparative benefit, one comparative risk and one justified action. **[3]**

## Question 4 — Software [11]

A charity commissions a volunteer-management program.

1. The charity installs a label printer driver and a program for organising volunteer shifts. Classify each as system or application software. Justify each classification by describing the job it does for the charity. **[4]**
2. Explain how an interrupt allows a printer to request processor attention. **[2]**
3. State two differences between high-level and low-level languages. **[2]**
4. State what a compiler reports if translation fails. The charity distributes monthly updates to volunteers whose computers have no interpreter. Recommend a distribution method and weigh one practical drawback against the benefit. **[3]**

## Question 5 — The Internet and Its Uses [14]

A food bank publishes collection times on a website and accepts online donations.

1. State the purpose of a URL and the purpose of a web server. **[2]**
2. A browser requests `https://food.example/times` and then `https://food.example/donate`. Both use the same server. The first visit needs DNS and the result is still cached for the second. Identify what DNS returns and explain what can be reused and what must change. **[3]**
3. Explain how secure transmission and two-factor authentication protect different parts of a donation transaction. **[3]**
4. A caller persuades a volunteer to reveal an account reset code. Name this attack. Judge whether a stronger account password alone would prevent it and recommend a more effective response. **[3]**
5. Explain how a blockchain can provide a shared, difficult-to-alter transaction record. Include how the time of a block is recorded. **[3]**

## Question 6 — Automated and Emerging Technologies [12]

A recycling centre uses a conveyor, cameras and robotic arms to separate materials.

1. Describe how the monitoring and control loop moves an identified item into the correct container. **[4]**
2. State two characteristics of the robotic arm. **[2]**
3. Explain how a system learns from labelled camera images. It frequently misclassifies dirty plastic. Decide whether to add only more clean samples or to include labelled dirty samples, and justify your choice. **[3]**
4. Evaluate replacing all manual checking with the trained system. Give one benefit, one limitation and a justified conclusion. **[3]**

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [12]

1. Use the place values `128 + 16 + 8 + 4 + 1` **[1]** to obtain `157` **[1]**. **[2]**
2. Divide by 16, recording remainders from right to left. `107 ÷ 16` gives 6 remainder 11 (`B`), then `6 ÷ 16` gives 0 remainder 6 **[1]**. The result is `6B` **[1]**. **[2]**
3. Lower eight bits `00100111` **[1]** and carry out `1` **[1]**. An unsigned carry beyond the eighth bit means the result exceeds the available range **[1]**. **[3]**
4. Width × height × colour depth in bits **[1]**. `320 × 200 × 16 = 1 024 000` bits or `128 000` bytes **[1]**. `125 KiB` **[1]**. **[3]**
5. Choose lossless compression because the identifiers must remain distinct **[1]**. Reject the smaller option because both IDs would become `71`, so the original owner cannot reliably be identified **[1]**. **[2]**

<span id="question-2-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [12]

1. Simplex sends in one direction only **[1]**; full duplex permits simultaneous transmission in both directions **[1]**. **[2]**
2. Messages are divided into packets that share links with other traffic **[1]**; links are not reserved while a scanner is idle **[1]**; packets may take available routes and be reassembled at the destination **[1]**. **[3]**
3. Odd parity requires an odd total, so six `1` bits indicate an error **[1]**; an even number of changed bits may remain undetected **[1]**. **[2]**
4. Receiver sends the received code back **[1]**; sender compares it with the original and detects a mismatch **[1]**. **[2]**
5. The missing acknowledgement causes timeout and retransmission even though the ticket arrived **[1]**. Reject disabling the timeout because a genuinely lost ticket could then leave the sender waiting indefinitely **[1]**. Keep the timer and recognise the repeat so it can be acknowledged again without admitting a second person **[1]**. **[3]**

<span id="question-3-mark-scheme-14" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [14]

1. MAR stores the address being accessed **[1]**; MDR stores the data/instruction transferred to or from memory **[1]**. **[2]**
2. PC address copies to MAR **[1]**; address is sent and memory read is signalled **[1]**; instruction returns to MDR on the data bus **[1]**; it copies to CIR and PC is incremented **[1]**. **[4]**
3. Software slices the model into layers **[1]**; the printer deposits, cures or fuses material for each layer **[1]**; successive layers bond to form the object **[1]**. **[3]**
4. It detects changes in capacitance rather than requiring pressure **[1]** and can detect more than one touch position for gestures **[1]**. **[2]**
5. Staff can access the shared files away from the workstation **[1]**. An internet outage can prevent access to cloud-only files while local files remain available on the workstation **[1]**. Keep a tested independent backup so that a lost or inaccessible copy can be recovered **[1]**. Accept other valid comparisons and justified actions. **[3]**

### Question 4 Indicative Marking Points [11]

1. The printer driver is system software **[1]**. It lets the operating system control the label printer, for example by translating print requests into device commands **[1]**. The shift program is application software **[1]**. It performs a task for the coordinator, such as assigning volunteers to shifts **[1]**. **[4]**
2. Printer raises a request/flag **[1]**; processor saves state, runs the relevant ISR and resumes the interrupted process **[1]**. **[2]**
3. Any two paired differences: abstraction/readability, portability, hardware control, translation or typical instruction complexity. **[2]**
4. The compiler reports source errors it detects, e.g. syntax errors **[1]**. Recommend a compiled executable for the target platform so volunteers can run it without an interpreter **[1]**. Weigh a drawback, e.g. preparing a new build for each platform each month is justified if it avoids installations on many volunteer machines **[1]**. Accept another justified solution meeting the constraint. **[3]**

<span id="question-5-mark-scheme-14" class="legacy-anchor" aria-hidden="true"></span>

### Question 5 Indicative Marking Points [14]

1. URL identifies the protocol/domain/resource location **[1]**; web server stores/delivers requested web resources **[1]**. **[2]**
2. DNS returns an IP address for a hostname **[1]**. The valid cached address for `food.example` can be reused without another lookup **[1]**. The next request specifies `/donate` instead of `/times` **[1]**. **[3]**
3. Encryption in a secure connection makes intercepted transaction data unreadable without the key **[1]**; authentication/certificate helps verify the server **[1]**; 2FA means a stolen password alone is insufficient to enter the account **[1]**. **[3]**
4. Social engineering **[1]**. A stronger password alone is inadequate because the caller is exploiting the reset route **[1]**. Recommend refusing to share the code and independently verifying the caller through an established contact channel to avoid relying on the caller’s claims **[1]**. **[3]**
5. Participants share copies of linked blocks that include a timestamp for each block **[1]**. Changing a recorded block changes its hash, so the following block’s stored reference no longer matches **[1]**. Participants check the proposed history against the network rules, making unnoticed unilateral alteration difficult **[1]**. **[3]**

### Question 6 Indicative Marking Points [12]

1. Camera/sensor captures the item **[1]**; processor compares/classifies the input using stored rules/model **[1]**; control signal operates the appropriate arm/actuator **[1]**; repeated sensing confirms the result and supplies feedback **[1]**. **[4]**
2. Any two: programmable, senses its environment, moves/manipulates objects, performs more than one task, can act automatically. **[2]**
3. Labels give the expected material category **[1]**. Training identifies patterns in image features associated with categories **[1]**. Prefer including dirty examples because they represent the appearance responsible for the errors, which clean examples alone miss **[1]**. **[3]**
4. One contextual benefit such as faster continuous sorting **[1]**; one limitation such as unusual/dirty items being misclassified **[1]**; conclusion linked to the evidence, such as retain sampled human checks until accuracy is demonstrated **[1]**. **[3]**
