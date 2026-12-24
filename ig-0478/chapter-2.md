# IGCSE 0478 Chapter 2: Data Transmission

<div class="chapter-meta"><strong>IGCSE 0478 · Paper 1</strong><span>0478 · 2026–2028 · Version 6</span></div>

## Official Syllabus Checklist

Revise: packet structure and switching; transmission methods; error detection; symmetric and asymmetric encryption.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

<span id="_chapter-2-at-a-glance" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to trace transmission, select a method, detect errors and protect data.

### Trace packet delivery

<span lang="zh-CN">从拆包开始，跟踪路由、编号和重组。</span>

- Identify header, payload and trailer information.
- Explain why packets may take different routes and arrive out of order.
- Link packet numbers and checks to reassembly and retransmission.

**Exam cue:** describe the journey in sequence, not as disconnected definitions.

### Select transmission

<span lang="zh-CN">根据距离、方向、线路数量和可靠性选择方式。</span>

- Compare serial with parallel transmission using distance and interference.
- Distinguish simplex, half duplex and full duplex direction.
- Explain how USB provides serial data transfer and device connection.

**Exam cue:** make the advantage specific to the stated link or device.

### Detect errors

<span lang="zh-CN">说明发送端和接收端分别计算或比较什么。</span>

- Apply parity, checksum, check digit and echo checking correctly.
- Explain acknowledgements, timeouts and retransmission in ARQ.
- State what each method can detect and what it cannot guarantee.

**Exam cue:** include the comparison and the response to a mismatch.

### Protect messages

<span lang="zh-CN">区分共享密钥和公钥、私钥的角色。</span>

- Explain why plaintext is converted to ciphertext.
- Use one shared secret key for symmetric encryption.
- Use public/private key roles accurately for asymmetric encryption.

**Exam cue:** name which key encrypts and which key decrypts in the scenario.

---

## 2.1 Types and Methods of Data Transmission
---

### 2.1.1 Packet Structure

Sources: [0478/11 · October/November 2024 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=7); [0478/12 · February/March 2025 · Q2(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=6); [0478/13 · October/November 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=7); [0478/11 · May/June 2024 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=5); [0478/12 · February/March 2023 · Q5(a)(i), Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=8).

#### What Is a Packet?
<span lang="zh-CN">当数据通过网络传输时</span>，<span lang="zh-CN">整段数据通常不会一次性发送</span>，<span lang="zh-CN">而是被分成很多小的数据包</span>，<span lang="zh-CN">叫</span> **packets**。

A packet contains three main parts:

| Part | <span lang="zh-CN">中文理解</span> | Key exam terms |
| --- | --- | --- |
| **Header** | <span lang="zh-CN">包头</span>，<span lang="zh-CN">告诉网络这个包从哪里来</span>、<span lang="zh-CN">到哪里去</span>、<span lang="zh-CN">顺序是多少</span> | **destination address, originator address, packet number** |
| **Payload** | <span lang="zh-CN">真正要传输的数据</span> | **actual data being carried** |
| **Trailer** | <span lang="zh-CN">包尾</span>，<span lang="zh-CN">表示</span> packet <span lang="zh-CN">结束</span>，<span lang="zh-CN">也可能包含错误检测信息</span> | **end of packet, error checking method** |


#### Exam answer template
> A packet contains a **header**, **payload** and **trailer**.  
The header stores the **destination address**, **originator address** and **packet number**.  
The payload contains the **actual data**.  
The trailer identifies the **end of the packet** and may contain an **error checking method**.
>

---

### 2.1.2 Packet Switching

Sources: [0478/11 · May/June 2023 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=5); [0478/12 · February/March 2025 · Q2(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=6); [0478/11 · May/June 2025 · Q4(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=8); [0478/13 · May/June 2023 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=7); [0478/11 · October/November 2023 · Q7](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=8).

#### Core Process
```mermaid
flowchart LR
accTitle: Packet switching and reassembly
accDescr: A message is split into packets that may take different routes before being reordered and reassembled at the destination.
    A[Original data/message] --> B[Data is split into packets]
    B --> C[Each packet has header, payload and trailer]
    C --> D{Routers choose routes}
    D --> E[Packet 1 takes route A]
    D --> F[Packet 2 takes route B]
    D --> G[Packet 3 takes route C]
    E --> H[Packets arrive at destination]
    F --> H
    G --> H
    H --> I[Packets may arrive out of order]
    I --> J[Packets are reordered using packet number]
    J --> K[Original message is reassembled]
```

#### Required Process
1. Data is split into packets.  
2. Each packet has a header, payload and trailer.  
3. Routers control/direct the route each packet takes.  
4. Each packet can take a different route.  
5. Packets may arrive out of order.  
6. Once all packets arrive, they are reordered/reassembled using packet numbers.  
7. If a packet is lost/corrupted, it can be requested again.

#### Benefits of packet switching
| Benefit | Exam wording |
| --- | --- |
| <span lang="zh-CN">网络线路不被一个</span> message <span lang="zh-CN">独占</span> | No need to tie up a single communication line |
| <span lang="zh-CN">可以绕开故障线路</span> | Packets can be re-routed around failed/busy/faulty lines |
| <span lang="zh-CN">网络利用率更高</span> | More efficient use of network resources |
| <span lang="zh-CN">容易扩展</span> | Easier to expand network usage |


#### Drawbacks of packet switching
| Drawback | Exam wording |
| --- | --- |
| packet <span lang="zh-CN">可能丢失</span> | Packets can be lost and need to be re-sent |
| packet <span lang="zh-CN">可能乱序到达</span> | Packets may arrive out of order |
| <span lang="zh-CN">目的地需要时间重组</span> | Delay while packets are reordered |
| real-time streaming <span lang="zh-CN">可能受影响</span> | Less suitable for real-time streaming |


---

### 2.1.3 Data Transmission Directions

Sources: [0478/11 · October/November 2024 · Q4(b)(i), Q4(b)(ii), Q4(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=8); [0478/12 · October/November 2023 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=6); [0478/11 · May/June 2025 · Q4(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=7); [0478/11 · October/November 2025 · Q7](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=14); [0478/12 · May/June 2025 · Q3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=10).

| Type | <span lang="zh-CN">中文理解</span> | English definition | Example |
| --- | --- | --- | --- |
| **Simplex** | <span lang="zh-CN">单向传输</span> | Data is transmitted in one direction only | keyboard to computer, sensor to microprocessor |
| **Half-duplex** | <span lang="zh-CN">双向</span>，<span lang="zh-CN">但不能同时</span> | Data can be transmitted in both directions, but not at the same time | walkie-talkie |
| **Full-duplex** | <span lang="zh-CN">双向</span>，<span lang="zh-CN">同时</span> | Data can be transmitted in both directions at the same time | phone call, video call |


#### Exam Language
+ **Simplex:** data only needs to be sent in one direction.  
+ **Half-duplex:** data needs to go both ways, but not simultaneously.  
+ **Full-duplex:** data needs to go both ways at the same time, for example to send data and receive error notifications.

---

### 2.1.4 Serial vs Parallel Transmission

Sources: [0478/12 · October/November 2024 · Q5(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=7); [0478/12 · October/November 2024 · Q5(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=8); [0478/13 · May/June 2024 · Q7(a), Q7(b), Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=8); [0478/11 · May/June 2025 · Q4(a)(i), Q4(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=7); [0478/12 · October/November 2023 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=6); [0478/11 · October/November 2024 · Q4(b)(i), Q4(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=8).

| Feature | Serial transmission | Parallel transmission |
| --- | --- | --- |
| How data is sent | **one bit at a time** | **multiple bits at the same time** |
| Channel/wire | **single wire/channel** | **multiple wires/channels** |
| Distance | better for **long distance** | better for **short distance** |
| Speed in the syllabus comparison | one bit per transfer | several bits per transfer; useful when a short connection needs a high transfer rate |
| Reliability | less skew / less crosstalk | more likely to suffer skew/crosstalk over longer distance |
| Cost | cheaper | more expensive |


#### Serial transmission — Indicative marking points
+ Data is sent **one bit at a time**.  
+ Data is sent down a **single wire/channel**.  
+ Bits arrive **in sequence / in order**.  
+ There is **less chance of skew**.  
+ There is **less crosstalk/interference**.  
+ It is more reliable over **long distances**.

#### Parallel transmission — Indicative marking points
+ Multiple bits are sent **at the same time**.  
+ Multiple wires/channels are used.  
+ It can transmit data **faster**.  
+ Suitable for **short distances** because skew is less likely.  
+ Over longer distances, bits may arrive out of synchronisation.

---

### 2.1.5 How to answer “suitability” questions

Sources: [0478/12 · May/June 2025 · Q3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=10); [0478/12 · October/November 2024 · Q5(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=8); [0478/11 · October/November 2024 · Q4(b)(i), Q4(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=8); [0478/11 · May/June 2025 · Q4(a)(i), Q4(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=7); [0478/12 · February/March 2023 · Q5(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=8).

#### Question type
> Explain why serial full-duplex transmission is suitable in this scenario.
>

#### Answer structure
**Step 1: Identify method**  
Serial transmission sends data **one bit at a time down a single wire**.

**Step 2: Link to scenario**  
This is suitable because the data may travel over a **long distance**, so it is less likely to suffer **skew/crosstalk**.

**Step 3: Identify direction**  
Full-duplex is suitable because data needs to travel **in both directions at the same time**.

**Step 4: Link to scenario**  
This allows the device to send data and receive **error notifications/acknowledgements** at the same time.

#### Exam-style template
> Serial transmission is suitable because data is sent **one bit at a time down a single wire**, so bits are less likely to arrive **skewed** and there is less **crosstalk/interference**. It is also reliable over a **long distance**.  
Full-duplex is suitable because data can be sent **in both directions at the same time**, allowing the device to send data while also receiving **error messages/acknowledgements**.
>

---

### 2.1.6 USB Interface

Sources: [0478/12 · October/November 2025 · Q5(c)(ii), Q5(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=10).

#### What happens when a USB device is plugged in?

The computer detects the device and selects a suitable driver. When a USB scanner sends an image, the interface transfers the data in packets. Each serial lane carries bits in sequence.

```mermaid
flowchart TD
    A[USB device connected] --> B[Device automatically detected]
    B --> C[Suitable driver loaded]
```

#### Benefits of USB
| Benefit | Exam wording |
| --- | --- |
| <span lang="zh-CN">自动配置</span> | self-configuring / automatically detected |
| <span lang="zh-CN">自动加载驱动</span> | device driver can be automatically loaded |
| <span lang="zh-CN">向后兼容</span> | backward compatible |
| <span lang="zh-CN">支持多种速度</span> | supports several transmission rates |
| <span lang="zh-CN">可供电</span> | cable can supply power |
| <span lang="zh-CN">连接通用</span> | standard connection used by many peripheral devices |


#### Drawbacks of USB
| Drawback | Exam wording |
| --- | --- |
| <span lang="zh-CN">连接线的限制</span> | a wired mouse is restricted by its cable, which can get in the way |
| <span lang="zh-CN">结合题目比较速度</span> | the cited question accepts slower transmission than a parallel connection |


---

## 2.2 Methods of Error Detection
---

### 2.2.1 Why errors can occur

Sources: [0478/11 · May/June 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=10); [0478/11 · October/November 2024 · Q4(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=8); [0478/11 · May/June 2025 · Q4(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=8); [0478/12 · October/November 2025 · Q7(f)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=13); [0478/13 · May/June 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=15).

Data transmission errors may happen because of:

| Cause | Meaning |
| --- | --- |
| **Interference** | external signals affect data |
| **Crosstalk** | signals from nearby wires interfere |
| **Skew** | parallel bits arrive out of synchronisation |
| **Data loss** | bits/packets are missing |
| **Data gain** | extra bits/data are added |
| **Data change** | bits change from 0 to 1 or 1 to 0 |
| **Packets arrive in wrong order** | packet switching issue |
| **Packets time out / reach hop count** | packet does not reach destination in time |


#### Exam template
> Errors can occur because of **interference** or **crosstalk**.  
This can cause data to be **lost**, **gained** or **changed**.  
In parallel transmission, bits may become **skewed**, meaning they arrive out of synchronisation.
>

---

### 2.2.2 Parity Check

Sources: [0478/11 · May/June 2024 · Q9(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=11); [0478/12 · February/March 2024 · Q6(e)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=11); [0478/12 · February/March 2023 · Q5(c)(i), Q5(c)(ii), Q5(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=8); [0478/12 · May/June 2025 · Q3(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=11); [0478/11 · October/November 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=6).

#### Basic idea
A **parity bit** is an extra bit sent with a group of data bits. In these examples, it comes before an 8-bit data byte, so 9 bits are transmitted. Count all 9 bits when checking parity.

There are two types:

| Type | Rule |
| --- | --- |
| **Even parity** | total number of 1s must be even |
| **Odd parity** | total number of 1s must be odd |


#### Even parity example
| Data byte | 1s in data | Parity bit | Transmitted bits (9) |
| --- | ---: | ---: | --- |
| 10110010 | 4 | 0 | 010110010 |
| 10110011 | 5 | 1 | 110110011 |


#### Odd parity example
| Data byte | 1s in data | Parity bit | Transmitted bits (9) |
| --- | ---: | ---: | --- |
| 10110010 | 4 | 1 | 110110010 |
| 10110011 | 5 | 0 | 010110011 |


#### Parity process template
> The sender chooses a **parity bit** so the total number of 1s is even for even parity or odd for odd parity. The receiver counts the 1s in each received group, **including its parity bit**. A mismatch with the agreed rule indicates an error.
>

#### Limitation of parity check
Parity check may fail if:

+ an **even number of bits** change
+ two bits are interchanged, e.g. `1 → 0` and `0 → 1`
+ the total number of 1s still matches the parity rule

#### Exam sentence
> A parity check may not detect an error if an **even number of bits** are changed, because the total number of 1s may still match the parity rule.
>

---

### 2.2.3 Parity Block / Parity Byte

Sources: [0478/12 · February/March 2024 · Q6(e)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=11); [0478/12 · February/March 2023 · Q5(c)(i), Q5(c)(ii), Q5(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=8); [0478/12 · May/June 2024 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=7); [0478/11 · May/June 2025 · Q4(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=8); [0478/12 · October/November 2024 · Q5(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=8).

#### What is parity block?
A block of data is checked both:

+ horizontally across each data row, including its parity bit
+ vertically down each data column, including its bit from the parity byte

A **parity byte** is added at the end for the vertical check.

#### Why it matters
Parity block checking can identify some errors that a single row-parity check misses because it checks both rows and columns.

```mermaid
flowchart TD
    A[Block of data is prepared] --> B[Parity bit added to each byte horizontally]
    B --> C[Vertical parity is calculated for each column]
    C --> D[Parity byte is added]
    D --> E[Receiver checks horizontal and vertical parity]
    E --> F{Parity correct?}
    F -->|Yes| G[No error detected]
    F -->|No| H[Error detected]
```

---

### 2.2.4 Checksum

Sources: [0478/11 · May/June 2025 · Q4(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=8); [0478/13 · October/November 2024 · Q2(f)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=5); [0478/12 · May/June 2024 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=7); [0478/11 · May/June 2024 · Q9(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=11); [0478/12 · October/November 2024 · Q5(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=8).

#### What is checksum?
A checksum is a calculated value that is sent with the data.  
The receiver recalculates the value and compares it with the received checksum.

#### Complete checksum process
```mermaid
flowchart TD
    A[Sender has block of data] --> B[Checksum is calculated from the data]
    B --> C[An agreed algorithm is used]
    C --> D[Checksum value is transmitted with the data]
    D --> E[Receiver recalculates checksum from received data]
    E --> F[Receiver compares both checksum values]
    F --> G{Values match?}
    G -->|Yes| H[No error detected]
    G -->|No| I[Error detected]
    I --> J[Request data to be resent]
```

#### Checksum answer structure
> The checksum is **calculated from the data** using an **algorithm**.  
The checksum value is **transmitted with the data**.  
After transmission, the receiver **recalculates** the checksum from the received data using the same algorithm.  
The two checksum values are **compared**.  
If the values do not match, an **error is detected** and the data is **resent**.
>

---

### 2.2.5 Echo Check

Sources: [0478/12 · February/March 2024 · Q6(e)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=11); [0478/11 · October/November 2025 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=8); [0478/13 · October/November 2024 · Q2(f)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=5); [0478/13 · May/June 2025 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=15); [0478/12 · May/June 2024 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=7).

#### Basic idea
Echo check sends data to the receiver, then the receiver sends a copy back to the sender.

```mermaid
sequenceDiagram
    participant S as Sender
    participant R as Receiver
    S->>R: Send data
    R->>S: Send copy of data back
    S->>S: Compare returned data with original data
    alt Same
        S->>R: Data accepted
    else Different
        S->>R: Error detected / resend data
    end
```

#### Exam template
> A copy of the data is sent back to the sender by the receiver.  
The sender compares the returned data with the original data.  
If the data is different, an error has occurred.
>

---

### 2.2.6 Check Digit

Sources: [0478/12 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=7); [0478/12 · May/June 2024 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=7).

#### Important distinction
**Check digit is for data entry errors, not data transmission errors.**

A check digit is an extra digit added to the end of a number/code.

Used in:

+ barcodes
+ ISBN
+ identification numbers

#### Errors detected by check digit
These are possible errors. Which ones the check catches depends on the calculation. A match alone cannot prove that the code was copied correctly.

| Error type | Example |
| --- | --- |
| incorrect digit | 5327 instead of 5307 |
| transposition error | 5037 instead of 5307 |
| omitted digit | 537 instead of 5307 |
| extra digit | 53107 instead of 5307 |
| phonetic error | 13 instead of 30 |


#### Process template
> A calculation is performed using the digits in the identification number.  
The result is added as the **check digit**.  
When the number is entered, the same calculation is repeated.  
The calculated check digit is compared with the entered check digit.  
If they match, the number is accepted; if not, an error is detected.
>

---

### 2.2.7 Automatic Repeat Query / Request (ARQ)

Sources: [0478/11 · May/June 2024 · Q9(b)(i), Q9(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=11); [0478/13 · October/November 2023 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=6); [0478/13 · May/June 2025 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=15); [0478/12 · May/June 2024 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=7); [0478/12 · October/November 2024 · Q5(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=8).

#### What ARQ uses
ARQ uses:

+ **acknowledgement**
+ **timeout**
+ **resend / retransmission**

#### Positive ARQ process
```mermaid
flowchart TD
    A[Send packet and start timer] --> B{Reply received?}
    B -->|ACK| C[Continue to next packet]
    B -->|NAK| D[Resend same packet and restart timer]
    B -->|None| E{Timer expired?}
    E -->|No| F[Keep waiting]
    F --> B
    E -->|Yes| D
    D --> B
```

#### Complete ARQ process
> The sender starts a **timer** when sending a packet. The receiver checks the packet for errors. If the check passes, it returns a positive acknowledgement (ACK). If an error is detected, it may return a negative acknowledgement (NAK) or stay silent. The sender moves on only when it receives the ACK. A NAK triggers an immediate retry. If no reply arrives before timeout, the sender retries even if the original packet arrived and only its ACK was lost. Each retry restarts the timer.
>

---

## 2.3 Encryption

### 2.3.1 Why encryption is needed

Sources: [0478/11 · May/June 2025 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=10); [0478/13 · October/November 2024 · Q2(g)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=5); [0478/13 · October/November 2024 · Q2(g)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=6); [0478/12 · October/November 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=7); [0478/12 · May/June 2024 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=4).

Encryption is used to protect data during transmission.

#### Key points
+ Data may be intercepted during transmission.
+ Encryption makes data **meaningless** to anyone without the decryption key.
+ It keeps sensitive/confidential data secure.

#### Exam template
> Encryption is used to make data **meaningless** if it is intercepted.  
It helps keep transmitted data **secure/confidential** because only someone with the correct key can decrypt it.
>

---

### 2.3.2 Key terms

Sources: [0478/12 · May/June 2024 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=4); [0478/11 · May/June 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=10); [0478/13 · October/November 2024 · Q2(g)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=6); [0478/11 · May/June 2024 · Q7](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=8).

| Term | Meaning |
| --- | --- |
| **Plain text** | original readable data before encryption |
| **Cipher text** | encrypted data after encryption |
| **Encryption algorithm** | method used to scramble data |
| **Encryption key** | value used by the algorithm to encrypt/decrypt |
| **Decryption** | converting cipher text back into plain text |


```mermaid
flowchart LR
    A[Plain text] --> B[Encryption algorithm + key]
    B --> C[Cipher text / meaningless data]
    C --> D[Decryption algorithm + key]
    D --> E[Plain text again]
```

---

### 2.3.3 Symmetric Encryption

Sources: [0478/13 · October/November 2024 · Q2(g)(ii), Q2(g)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=6); [0478/12 · February/March 2024 · Q7(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=12); [0478/12 · May/June 2024 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=4); [0478/11 · October/November 2025 · Q2(e)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=8).

#### Meaning
Symmetric encryption uses the **same key** to encrypt and decrypt data.

#### Key handling
+ Sender and receiver use one shared key.
+ The key must be exchanged securely before the receiver can decrypt the message.

#### Drawback
+ The key must be shared between sender and receiver.
+ If the key is intercepted, the data can be decrypted.

#### Exam template
> Symmetric encryption uses the **same key** to encrypt and decrypt the data.  
The main issue is that the key must be shared, so if the key is intercepted, the data may be decrypted.
>

---

### 2.3.4 Asymmetric Encryption

Sources: [0478/13 · October/November 2024 · Q2(g)(ii), Q2(g)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=6); [0478/11 · May/June 2025 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=10); [0478/12 · February/March 2024 · Q7(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=12); [0478/11 · May/June 2024 · Q7](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=8); [0478/11 · October/November 2025 · Q2(e)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=8).

#### Meaning
Asymmetric encryption uses two keys:

| Key | Use |
| --- | --- |
| **Public key** | can be shared; used to encrypt data |
| **Private key** | kept secret; used to decrypt data |


#### Process
```mermaid
sequenceDiagram
    participant Sender
    participant Receiver
    Receiver->>Sender: Sends / makes public key available
    Sender->>Sender: Encrypts plain text using receiver's public key
    Sender->>Receiver: Sends cipher text
    Receiver->>Receiver: Decrypts cipher text using private key
```

#### Exam template
> The data is encrypted using the receiver’s **public key**.  
The public key cannot decrypt the data.  
The data can only be decrypted using the receiver’s **private key**.  
This makes the data secure because only the receiver has the private key.
>

---

## Exam-Style Answer Templates
---

### Template 1 — Packet structure
> A packet contains a **header**, **payload** and **trailer**.  
The header contains the **destination address**, **originator address** and **packet number**.  
The payload contains the **actual data**.  
The trailer identifies the **end of the packet** and contains an **error checking method**.
>

---

### Template 2 — Packet switching
> The data is split into **packets**.  
Each packet can take a **different route** through the network.  
A **router** controls/directs the route each packet takes.  
Packets may arrive **out of order**.  
When the last packet arrives, the packets are **reordered** and the message is reassembled.
>

---

### Template 3 — Serial vs parallel
> Serial transmission sends data **one bit at a time** down a **single wire/channel**.  
It is more suitable over long distances because there is less **skew**, **crosstalk** and **interference**.  
Parallel transmission sends **multiple bits at the same time** using **multiple wires/channels**.  
It is faster over short distances, but more likely to suffer from skew over long distances.
>

---

### Template 4 — Checksum
> The checksum is calculated from the data using an algorithm.  
The checksum is transmitted with the data.  
The receiver recalculates the checksum using the received data.  
The two values are compared.  
If they do not match, an error is detected and the data is requested again.
>

---

### Template 5 — ARQ
> Send the packet and start the timer. On ACK, move on. On NAK, resend the same packet immediately. With no reply, wait until timeout and resend. Restart the timer on each retry.
>

---

### Template 6 — Asymmetric encryption
> Plain text is encrypted into cipher text using an algorithm and a key.  
The receiver’s public key is used to encrypt the data.  
The public key cannot decrypt the data.  
Only the receiver’s private key can decrypt the cipher text back into plain text.
>

---

## Topic-Specific Common Confusions
| Mistake | Why it is weak | Better answer |
| --- | --- | --- |
| “Packet has address.” | <span lang="zh-CN">太泛</span>，<span lang="zh-CN">没有结构</span> | packet has **header, payload and trailer** |
| “Header has address.” | <span lang="zh-CN">不完整</span> | **destination address, originator address, packet number** |
| “Packet switching means packet goes through internet.” | <span lang="zh-CN">没有流程</span> | data is split into packets; each can take different route; router controls route; reordered |
| “Serial is slower.” | <span lang="zh-CN">只有缺点</span>，<span lang="zh-CN">不解释适合性</span> | serial is reliable over long distance because bits arrive in order and less skew/crosstalk |
| “Parallel is better because faster.” | <span lang="zh-CN">没有限制条件</span> | parallel is faster over short distance because multiple bits are sent at the same time |
| “Full-duplex means two computers.” | <span lang="zh-CN">错误理解</span> | data can be sent **both directions at the same time** |
| “Parity checks if data is correct.” | <span lang="zh-CN">太泛</span> | parity bit is added; number of 1s is counted; odd/even rule checked |
| “Checksum is a number.” | <span lang="zh-CN">不够</span> | checksum is calculated from data using algorithm, sent with data, recalculated and compared |
| “Echo check sends data twice.” | <span lang="zh-CN">不准确</span> | receiver sends a copy back; sender compares returned data with original |
| “Check digit checks transmission errors.” | <span lang="zh-CN">错</span> | check digit detects **data entry errors**, e.g. barcode/ISBN |
| “ARQ checks errors.” | <span lang="zh-CN">不够</span> | ARQ uses **acknowledgement + timeout + resend** |
| “Encryption hides data.” | <span lang="zh-CN">太泛</span> | encryption turns plain text into cipher text, making it meaningless without key |
| “Public key decrypts data.” | <span lang="zh-CN">对</span> asymmetric <span lang="zh-CN">理解错误</span> | public key encrypts; private key decrypts |


---

## Scenario Answer Bank
| Scenario | Best points to use |
| --- | --- |
| Data sent over long distance | serial, less skew, less crosstalk, reliable |
| Data sent inside a device / very short cable | parallel, faster, multiple bits at same time |
| Printer needs to send error messages back | full-duplex or half-duplex, two-way communication |
| Sensor only sends readings to microprocessor | simplex, one-way only |
| Live streaming | packet switching can cause delay/reordering issues |
| Barcode / ISBN | check digit, data entry error |
| File transmitted over network | checksum / parity / ARQ |
| Sensitive data transmitted online | encryption, cipher text, key, meaningless if intercepted |
| Public/private key question | asymmetric encryption |


---

## Targeted Syllabus Drill

**Received block for Question 4.** The sender used even parity. Exactly one data bit changed in transit. Columns 1 to 8 run from left to right. The last row is the parity byte.

| Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Row parity bit |
|---|---|---|---|---|---|---|---|---|---|
| A | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| B | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| C | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 |
| Parity byte | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | — |

1. Distinguish simplex, half-duplex and full-duplex transmission and give one suitable use for each. **[6]**
2. Describe how a computer recognises a USB scanner and how the image data reaches the computer. State one benefit and one drawback of USB. **[4]**
3. Explain why transmitted data is checked for errors, naming the three possible effects of interference specified by the syllabus. **[4]**
4. Explain how the sender set the row parity bits and the parity byte. Use both checks on the received block above to locate the changed data bit. Show your counts. **[4]**
5. A sender transmits packet 7 at time 0 ms. Its ARQ timeout is 20 ms. A NAK arrives at 8 ms, then there is silence until an ACK for packet 7 at 32 ms. Explain how the timer is used, when and why packet 7 is resent, and which packet is sent next. Assume each transmission starts immediately when due. **[4]**
6. Explain the purpose of encryption during transmission, then distinguish symmetric from asymmetric encryption. **[5]**

### Targeted Syllabus Drill Answers

1. Simplex sends in one direction only, for example a sensor sending readings **[2]**; half-duplex sends in both directions but not simultaneously, for example a walkie-talkie **[2]**; full-duplex sends in both directions simultaneously, for example a phone call **[2]**. **[6]**
2. The computer detects the scanner and loads its driver **[1]**. Image data travels serially, one bit after another on each lane **[1]**. A common interface lets many peripherals use the same port **[1]**. Cable length limits where the scanner can be placed **[1]**. **[4]**
3. Interference can change transmitted data, so the receiver may not receive the original **[1]**; it can cause data loss, data gain and data change **[3]**. **[4]**
4. The sender adds one bit to each data row to make its count of `1` bits even **[1]**. The eight bits of the parity byte each make the corresponding data column even **[1]**. Row B has seven `1` bits including its row parity bit **[1]**. Column 5 has three including its parity bit, so the error is at B5 **[1]**. Changing that `1` back to `0` restores both counts to even. **[4]**
5. Start the timer at 0 ms and restart it with each retry **[1]**. On NAK at 8 ms, resend packet 7 immediately **[1]**. With no reply, the new timer expires at 8 + 20 = 28 ms, so resend packet 7 then **[1]**. On ACK at 32 ms, move on to packet 8 **[1]**. **[4]**
6. Encryption makes intercepted data unreadable without the correct key **[2]**; symmetric encryption uses the same shared key to encrypt and decrypt **[1]**; asymmetric encryption uses a public/private key pair **[1]**, with the private key kept secret for decryption in the described process **[1]**. **[5]**

---

## Required Ideas and Exam Language

Use technical terms as part of a complete statement: identify the component or method, state what it does, then link its effect to the question context. A keyword without a correct relationship is not a complete marking point.

## Common Confusions

- Do not substitute a related term for the process named in the question.
- Do not list advantages or definitions without linking them to the stated context.

## Worked Examples

The worked calculations, process templates and scenario answers above model the chain of reasoning expected in examination responses. Rework each example before reading its answer.

## 10-Mark Quick Check

**Total: 10 marks**
### Questions
1. State the three parts of a packet. `[3]`  
2. Give two items stored in a packet header. `[2]`  
3. State one reason why packets may arrive out of order. `[1]`  
4. State one difference between serial and parallel transmission. `[1]`  
5. What two things are used in ARQ? `[2]`  
6. A library card number uses the units digit of the sum of its first three digits as its final check digit. For the entry `5826`, show the check and decide whether to accept the entry. `[1]`

## Quick Check Answers
1. Header, payload, trailer.  
2. Destination address, originator address, packet number.  
3. Each packet can take a different route.  
4. Serial sends one bit at a time; parallel sends multiple bits at the same time.  
5. Acknowledgement and timeout.  
6. `5 + 8 + 2 = 15`. The calculated check digit 5 differs from the entered 6, so reject the entry. The comparison and decision are both required.

---

## 20-Mark Exam Practice

**Total: 20 marks**

---

### Question 1 — Packet switching `[5]`
A student sends a large video file to a friend over the internet.

(a) Explain why the file is divided into packets. `[1]`

(b) Describe the structure of one packet. `[2]`

(c) Describe how packet switching delivers and reconstructs the file. `[2]`

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points
**(a)** Smaller units can be routed/shared/retransmitted independently rather than reserving one complete path. `[1]`

**(b)** Header, payload and trailer identified `[1]`; header example such as destination/originator address or packet number `[1]`.

**(c)** Routers may send packets by different routes `[1]`; packet numbers are used to reorder/reassemble them at the destination `[1]`.

---

### Question 2 — Transmission method `[4]`
A sensor sends one short temperature reading per minute to a microprocessor in an automated greenhouse. The microprocessor does not need to send data back to the sensor.

(a) Explain why serial simplex transmission is suitable. `[3]`

(b) State one benefit of using a USB interface when transferring stored readings to a computer. `[1]`

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points
**(a)** Serial transmission sends one bit at a time over one data channel `[1]`. This can easily carry one short reading per minute `[1]`. Simplex is suitable because readings travel only from the sensor to the microprocessor and no reply is needed `[1]`.

**(b)** One valid benefit, such as automatic device recognition, a common standard connector, high transfer rate, or support for plug-and-play. `[1]`

---

### Question 3 — Checksum `[5]`
Describe how a checksum is used to detect transmission errors.

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points
+ The sender calculates a checksum from the original data. `[1]`
+ The sender transmits the checksum with the data. `[1]`
+ The receiver uses the same algorithm to calculate a checksum from the received data. `[1]`
+ The receiver compares its result with the transmitted checksum. `[1]`
+ Different values indicate a transmission error. `[1]`

---

### Question 4 — Parity check `[4]`
A data transmission uses even parity.

Describe how parity check works.

<span id="question-4-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 4 Indicative Marking Points
+ The sender adds a parity bit to each group of data bits. `[1]`
+ It chooses the bit to make the total number of 1s even. `[1]`
+ The receiver counts the 1s in each group, including the parity bit. `[1]`
+ An odd count indicates an error. `[1]`

---

### Question 5 — Encryption `[2]`
Explain how asymmetric encryption keeps a message confidential during transmission.

<span id="question-5-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 5 Indicative Marking Points
+ The sender encrypts the message with the receiver's public key. `[1]`
+ Decryption requires the matching private key, which the receiver keeps secret. `[1]`

---

## Final Revision Checklist

- [ ] I can trace packet switching from segmentation to reassembly.
- [ ] I can select transmission direction and serial/parallel methods.
- [ ] I can apply parity, checksum, check digit, echo check and ARQ.
- [ ] I can explain symmetric and asymmetric key roles accurately.
- [ ] I can complete and self-mark both chapter practices.
