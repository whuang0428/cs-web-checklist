# IGCSE 0478 Paper 1 Mixed Review — Set A

> **Original practice paper:** independently written for revision. It is not an official Cambridge paper and does not reproduce a past-paper question.

## Instructions

- Syllabus: **0478, examinations 2026–2028, Version 6**
- Recommended time: **1 hour 45 minutes**
- Total: **75 marks**
- Do not use a calculator.
- Answer all six questions.
- Show working for every calculation.
- Attempt the complete paper before opening the indicative marking points.

### Coverage and assessment objectives

The AO columns show the intended balance of this practice set. They are estimates. For a judgement mark, link your decision to a constraint or consequence in the question.

| Question | Topic | Marks | AO1 | AO2 | AO3 |
|---:|---|---:|---:|---:|---:|
| 1 | Data representation | 12 | 4 | 6 | 2 |
| 2 | Data transmission | 12 | 8 | 2 | 2 |
| 3 | Hardware | 13 | 9 | 2 | 2 |
| 4 | Software | 11 | 7 | 2 | 2 |
| 5 | The internet and its uses | 15 | 11 | 1 | 3 |
| 6 | Automated and emerging technologies | 12 | 6 | 2 | 4 |
| **Total** | **Topics 1–6** | **75** | **45** | **15** | **15** |

## Question 1 — Data Representation [12]

A wildlife centre stores identification numbers, photographs and audio recordings.

1. Show how to select place values and convert denary `173` to 8-bit binary. **[2]**
2. Explain the place value of the left digit in a two-digit hexadecimal number and convert `D9` to denary. **[2]**
3. Add the two unsigned 8-bit values `01101101` and `00110111`. State whether overflow occurs and explain the rule you used. **[3]**
4. A 1-bit image is 640 pixels wide and 400 pixels high. Give the formula for the uncompressed image data size in bits and calculate the size in KiB. Use 1 KiB = 1024 bytes. **[3]**
5. Storage is limited. Decide whether the centre should keep only a lossy copy of a research photograph used to identify tiny markings. Justify your decision against the storage saving. **[2]**

## Question 2 — Data Transmission [12]

A remote weather station sends readings to a control centre.

1. Distinguish between serial and parallel transmission. **[2]**
2. The long cable has room for few wires. A supplier proposes parallel transmission for its speed. Recommend a method and justify it against both the wiring limit and the risk of timing skew. **[2]**
3. The station sends the seven data bits `1011010` using even parity. State the parity bit and explain your answer. **[2]**
4. Describe how a checksum can be used to detect an error in a transmitted block. **[3]**
5. Explain why automatic repeat request needs both an acknowledgement and a timeout. **[3]**

## Question 3 — Hardware [13]

A museum installs interactive display terminals.

1. State the purpose of the control unit and the arithmetic logic unit. **[2]**
2. Name two registers used in the fetch–decode–execute cycle and state what each holds. **[4]**
3. Explain how increasing cache size can improve processor performance. **[2]**
4. The terminal uses a touch screen instead of a keyboard and mouse. Give two benefits in this context. **[2]**
5. The exhibits travel between schools. State one disadvantage of solid-state storage compared with a magnetic hard disk. Decide which to use, weighing this disadvantage against a risk during transport. **[3]**

## Question 4 — Software [11]

A community theatre uses an application to manage seat bookings.

1. State two functions of an operating system. **[2]**
2. State what an interrupt does and describe how the processor can respond to a seat being clicked while a report is running. **[2]**
3. Distinguish between a compiler and an interpreter. **[3]**
4. Name two IDE features and show how one could be used to inspect a seat number. The program runs but occasionally allocates the same seat twice. Recommend the more useful feature for finding the cause and explain why the other is less useful. **[4]**

## Question 5 — The Internet and Its Uses [15]

An online ticket service lets customers create accounts and pay for events.

1. Distinguish between the internet and the World Wide Web. **[2]**
2. Explain how a web browser uses a URL and DNS to request a web page from a server. **[3]**
3. Describe two features of a strong password policy. **[2]**
4. A customer receives a message containing a link to a fake login page. Name this threat and explain how it may compromise the account. **[3]**
5. A manager proposes removing two-factor authentication because a firewall is installed. Evaluate this proposal if a customer’s password becomes known to someone else. Give a recommendation supported by a limitation of each control. **[3]**
6. State two characteristics of a digital currency. **[2]**

## Question 6 — Automated and Emerging Technologies [12]

A greenhouse uses a sliding shade to control how much light reaches the plants. The controller changes the shade opening in small steps to keep the light level between two stored limits.

1. Identify one suitable sensor and one suitable actuator for this system. **[2]**
2. Describe how feedback controls the shade. Explain what happens above the upper limit, below the lower limit and within the target range. **[4]**
3. A greenhouse robot has a programmable jointed arm with interchangeable tools. A separate temperature controller can only switch a fixed fan on or off. Compare the two systems in terms of mechanical movement and the range of tasks they can perform. **[2]**
4. The owner proposes an artificial-intelligence system that predicts watering needs. Evaluate this proposal, giving two benefits, one limitation and a justified conclusion. **[4]**

<span id="mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

## Indicative Marking Points

<span id="question-1-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [12]

1. Select powers of two that sum to the number, e.g. `128 + 32 + 8 + 4 + 1` **[1]**. Write `10101101` **[1]**. **[2]**
2. The left digit counts sixteens **[1]**. `13 × 16 + 9 = 217` **[1]**. **[2]**
3. Correct lower four bits `0100` **[1]** and upper four bits `1010` **[1]**. No overflow as there is no carry out of the top bit in this unsigned addition **[1]**. **[3]**
4. Width × height × colour depth in bits **[1]**. `640 × 400 × 1 = 256000` bits or `32000` bytes **[1]**. `31.25 KiB` **[1]**. **[3]**
5. Reject lossy-only storage because losing fine markings may prevent later identification **[1]**. Weigh the saving against this irreversible loss, e.g. keep a lossless master and use a smaller lossy preview **[1]**. **[2]**

<span id="question-2-mark-scheme-12" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [12]

1. Serial sends one bit at a time over one channel; parallel sends several bits simultaneously over multiple channels. **[2]**
2. Choose serial because fewer data lines fit the cable **[1]**. Explain why avoiding skew between parallel bits over this distance outweighs the possible speed gain **[1]**. Accept a different choice only if both constraints are addressed. **[2]**
3. Parity bit `0` **[1]** because the data already contains four `1` bits, an even count **[1]**. **[2]**
4. Sender calculates a value from the block and transmits it **[1]**; receiver independently recalculates the checksum **[1]**; unequal values indicate corruption, although a matching checksum cannot prove that no error occurred **[1]**. **[3]**
5. Acknowledgement confirms successful receipt **[1]**; timeout prevents the sender waiting indefinitely if data or acknowledgement is lost **[1]**; after the timeout, the block is retransmitted **[1]**. **[3]**

<span id="question-3-mark-scheme-13" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [13]

1. Control unit coordinates processor operations / issues control signals **[1]**; ALU performs arithmetic and logical operations **[1]**. **[2]**
2. Any two valid register-and-content pairs, one mark for the register and one for its content: PC holds the address of the next instruction; MAR holds the address currently being accessed; MDR holds data or an instruction moving to/from memory; CIR holds the current instruction; accumulator stores an intermediate result. **[4]**
3. A larger cache can retain more of the instructions and data the processor reuses **[1]**. More requests can then be served from cache, reducing waits for slower main memory **[1]**. A description of cache with no effect of the extra capacity earns at most one mark. **[2]**
4. Any two contextual benefits: direct selection, intuitive for visitors, no separate input devices, less desk space, easier sealed/kiosk installation, supports on-screen accessibility controls. **[2]**
5. Higher price per unit of storage or limited write endurance for solid-state storage **[1]**. Prefer solid-state because a knock is less likely to damage a device with no moving parts **[1]**. Weigh the drawback, e.g. extra cost is justified because a failed terminal cancels a school demonstration **[1]**. Accept a supported alternative. **[3]**

### Question 4 Indicative Marking Points [11]

1. Any two: user interface, memory management, processor scheduling, peripheral management, file management, security/user management. **[2]**
2. An interrupt requests processor attention **[1]**. Save the interrupted state, service the click and resume the report **[1]**. **[2]**
3. A compiler translates the whole source program and produces executable/object code **[1]**; an interpreter translates and executes one statement at a time **[1]**; compiled code can run without the compiler whereas interpreted execution needs the interpreter / errors are reported differently **[1]**. **[3]**
4. Name two relevant features, e.g. a debugger and syntax highlighting **[1]**. Show a concrete use, e.g. inspect the seat number at a breakpoint before allocation **[1]**. Prefer the debugger because it can expose a repeated allocation while the program runs **[1]**. Compare the alternative, e.g. highlighting distinguishes tokens but cannot show the stored seat number changing **[1]**. Accept other justified pairs, including using the run-time environment to display and compare seat numbers on successive bookings. **[4]**

<span id="question-5-mark-scheme-15" class="legacy-anchor" aria-hidden="true"></span>

### Question 5 Indicative Marking Points [15]

1. The internet is the global network infrastructure connecting networks/devices **[1]**; the Web is a service of linked pages/resources accessed over the internet **[1]**. **[2]**
2. Browser interprets the URL to identify protocol/domain/resource **[1]**; DNS maps the domain to an IP address **[1]**; browser sends an HTTP/HTTPS request to that server and receives the resource **[1]**. **[3]**
3. Any two: minimum length, mixture of character types where appropriate, block common/compromised passwords, rate limiting/lockout, do not reuse recent passwords. **[2]**
4. Phishing **[1]**; user is deceived into entering credentials on the attacker's page **[1]**; attacker captures and uses the credentials **[1]**. **[3]**
5. Reject relying on the firewall alone because a login using the stolen password can arrive over permitted web traffic **[1]**. A second factor would still be needed, but it cannot filter unrelated unwanted connections **[1]**. Justify keeping both with their complementary roles, or defend an equivalent layered alternative **[1]**. **[3]**
6. Any two: exists electronically, transactions are recorded electronically, may be decentralised, may use a distributed ledger/cryptography, value can change, can transfer without physical cash. **[2]**

### Question 6 Indicative Marking Points [12]

1. Light sensor / light-dependent resistor **[1]** and a motor that moves the shade **[1]**. **[2]**
2. The microprocessor compares the measured light level with the stored limits **[1]**. Above the upper limit it signals the motor to close the shade a step, reducing light **[1]**. Below the lower limit it opens the shade a step to admit more light **[1]**. It samples the light again to decide whether another step is needed and keeps the shade still while the reading is in range **[1]**. **[4]**
3. The arm can position a tool at different points while the fan blades rotate about a fixed axis **[1]**. Changing the tool and program lets the robot perform different jobs, such as picking fruit and pruning, while the controller can only switch the fan on or off **[1]**. Accept equivalent comparisons. Sensing or following programmed rules alone earns no credit. **[2]**
4. Suggested allocation: one mark each for two distinct benefits, such as adapting water to conditions and reducing waste **[2]**; one mark for one developed limitation, such as poor training data producing unreliable predictions, sensor failure supplying misleading inputs, or cost outweighing the saving **[1]**; one mark for a conclusion justified using the scenario, such as trial it with human override and measured validation before full control **[1]**. **[4]**
