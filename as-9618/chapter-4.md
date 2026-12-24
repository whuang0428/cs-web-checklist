# AS 9618 Chapter 4: Processor Fundamentals

<div class="chapter-meta"><strong>AS 9618 · Paper 1</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: CPU architecture; registers and buses; instruction cycle; assembly language and addressing modes.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


<span id="_3-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to trace instructions, move data, handle interrupts and read assembly code.

### Trace fetch-decode-execute

<span lang="zh-CN">把每一步的寄存器传送和总线方向写清楚。</span>

- Fetch the next instruction using the PC, MAR, memory, MDR and CIR.
- Increment the PC so it identifies the following instruction.
- Decode the opcode, then execute the operation using the required data and registers.

**Exam cue:** State each register transfer in the correct order.

### Use registers and buses

<span lang="zh-CN">寄存器保存什么，与哪条总线传输什么必须对应。</span>

- The address bus carries locations, while the data bus carries instructions or data.
- The control bus carries timing and command signals between components.
- PC, MAR, MDR, CIR, ACC, IX and SR each hold a specific value during processing.

**Exam cue:** Name the register or bus and describe the value it carries.

### Handle interrupts

<span lang="zh-CN">中断答案要包含优先级判断、保存状态和恢复执行。</span>

- The processor checks for enabled interrupt requests and compares their priorities.
- It saves the current processor state before executing the interrupt service routine.
- The saved state is restored so the original process resumes correctly.

**Exam cue:** Include the interrupt flag, stack and ISR where the question requires them.

### Read assembly code

<span lang="zh-CN">先分辨操作码、操作数和寻址方式，再跟踪数据变化。</span>

- Separate each mnemonic into its opcode and operand.
- Apply immediate, direct, indirect, indexed or relative addressing correctly.
- Use masks and shifts to clear, set, toggle or reposition selected bits.

**Exam cue:** Trace register and memory values after every instruction.

---

## 4.1 Central Processing Unit Architecture

Sources: [9618/13 · October/November 2023 · Q9(a)(i), Q9(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=9); [9618/12 · May/June 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=4); [9618/11 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=5); [9618/13 · May/June 2025 · Q2(a)(i), Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=5); [9618/13 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=10).

### Von Neumann model

#### Core idea

Von Neumann architecture <span lang="zh-CN">的核心是</span> **stored program concept**：

> Program instructions and data are stored in the same main memory and are fetched, decoded and executed by the CPU.

<span lang="zh-CN">中文理解</span>：

+ <span lang="zh-CN">程序指令和数据都放在</span> main memory / IAS <span lang="zh-CN">中</span>。
+ CPU <span lang="zh-CN">一条一条取出指令</span>。
+ <span lang="zh-CN">每条指令经过</span> fetch → decode → execute。
+ <span lang="zh-CN">同一套</span> buses <span lang="zh-CN">用来传输地址</span>、<span lang="zh-CN">数据和控制信号</span>。

#### Key exam terms

+ **stored program concept**
+ **instructions and data stored in memory**
+ **main memory / IAS**
+ **fetched, decoded and executed**
+ **CPU**
+ **buses**

#### Common weak answer

> Von Neumann is a computer model.

Too vague. <span lang="zh-CN">必须说出</span> **stored program** <span lang="zh-CN">和</span> **instructions/data in same memory**。

---

### CPU main components

| Component | Chinese explanation | Exam-style phrasing |
| --- | --- | --- |
| ALU | <span lang="zh-CN">进行算术和逻辑运算</span> | carries out arithmetic and logical operations |
| CU | <span lang="zh-CN">控制</span> CPU <span lang="zh-CN">内部数据流和指令执行</span> | controls and coordinates the operation of the CPU |
| System clock | <span lang="zh-CN">产生</span> timing signals，<span lang="zh-CN">让操作同步</span> | provides timing signals to synchronise CPU operations |
| IAS / main memory | <span lang="zh-CN">存放当前正在使用的程序和数据</span> | stores programs and data currently in use |
| Registers | CPU <span lang="zh-CN">内部非常快的小存储位置</span> | small high-speed storage locations inside the CPU |

#### ALU

ALU = **Arithmetic Logic Unit**

It carries out:

+ arithmetic operations: `ADD`, `SUBTRACT`, increment, decrement
+ logical operations: `AND`, `OR`, `XOR`, `NOT`
+ comparisons: greater than, equal to, less than

#### CU

CU = **Control Unit**

Exam-style answer:

> The control unit decodes instructions and sends control signals to coordinate the movement of data and the execution of instructions.

#### System clock

Exam-style answer:

> The system clock generates timing pulses / timing signals used to synchronise processor operations.

Do not write:

> The clock tells the time.

That is not computer science meaning.

---

## Registers

Sources: [9618/12 · May/June 2025 · Q1(a), Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=4); [9618/12 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=4); [9618/11 · October/November 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=7); [9618/11 · October/November 2024 · Q8(a), Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=9); [9618/13 · October/November 2023 · Q9(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=9).

### Register summary table

| Register | Full name | Main role |
| --- | --- | --- |
| PC | Program Counter | stores the address of the next instruction to be fetched |
| MAR | Memory Address Register | stores the address of the memory location being accessed |
| MDR | Memory Data Register | stores data/instruction being transferred to or from memory |
| CIR | Current Instruction Register | stores the current instruction being decoded/executed |
| ACC | Accumulator | stores results of calculations / intermediate values |
| IX | Index Register | stores an offset used in indexed addressing |
| SR | Status Register | stores status flags as individual bits |
| IR / Interrupt Register | Interrupt Register | stores interrupt flags / identifies interrupt requests |

---

### PC — Program Counter

#### Role

> The PC stores the address of the next instruction to be fetched.

#### During FDE

1. PC holds address of next instruction.
2. Address is copied from PC to MAR.
3. PC is incremented so it points to the next instruction.

#### Common mistake

| Wrong answer | Why weak |
| --- | --- |
| PC stores the current instruction | That is CIR |
| PC stores the program | Program is in memory |
| PC counts programs | Too vague |

---

### MAR — Memory Address Register

#### Role

> The MAR stores the address of the memory location that is about to be read from or written to.

#### Bus link

+ MAR sends the address onto the **address bus**.
+ Address bus is usually **one-directional** from CPU to memory.

---

### MDR — Memory Data Register

#### Role

> The MDR stores the data or instruction being transferred between the CPU and memory.

#### Bus link

+ MDR is connected to the **data bus**.
+ Data bus is **bi-directional** because data can move CPU → memory or memory → CPU.

---

### CIR — Current Instruction Register

#### Role

> The CIR stores the instruction currently being decoded and executed.

#### Common mistake

Do not confuse:

| Register | Stores |
| --- | --- |
| PC | address of next instruction |
| MAR | memory address being accessed |
| MDR | data/instruction transferred |
| CIR | current instruction |

---

### ACC — Accumulator

#### Role

> The accumulator stores intermediate results and results of arithmetic or logical operations.

Example:

```text
LDM #10
ADD #5
```

After this code, ACC = 15.

---

### IX — Index Register

#### Role

> The index register stores an offset used to calculate an effective address in indexed addressing.

Example:

```text
IX = 2
LDX 14
```

If `LDX 14` means load from address `14 + IX`, then effective address = 16.

---

### SR — Status Register

#### Role

> The status register stores status flags as individual bits that show the result of an operation.

#### Important flags

| Flag | Meaning |
| --- | --- |
| Zero flag | result is zero |
| Carry flag | carry produced from calculation |
| Overflow flag | result too large/small for available bits |
| Negative flag | result is negative |
| Interrupt flag | interrupt has occurred / interrupt requested |

#### Exam-style answer

> The SR stores flags, where each flag is represented by an individual bit. These bits indicate conditions such as zero, carry, overflow, negative or interrupt status.

#### Common weak answer

> The SR stores the status of the CPU.

This is too vague because it repeats the name. Add **flags** and **individual bits**.

---

### General purpose vs special purpose registers

| Type | Meaning | Examples |
| --- | --- | --- |
| General purpose register | used by programmers/instructions to temporarily store different data values | R1, R2, R3 |
| Special purpose register | has a fixed role in CPU operation | PC, MAR, MDR, CIR, ACC, IX, SR |

#### Exam-style distinction

A strong answer says:

+ special purpose registers have **specific predefined roles**
+ they are used for **specific CPU functions**
+ general purpose registers can be used more flexibly to hold temporary data during program execution

Weak answer:

> General purpose is general and special purpose is special.

Too vague to demonstrate the required distinction.

---

## Buses

Sources: [9618/11 · May/June 2025 · Q6(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=10); [9618/13 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=10); [9618/12 · October/November 2023 · Q8(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=10); [9618/12 · May/June 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=4); [9618/12 · May/June 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=7).

### Bus overview

A bus is a set of parallel wires / communication pathways used to transfer data, addresses or control signals.

| Bus | Direction | Carries | Example |
| --- | --- | --- | --- |
| Address bus | CPU → memory / I/O | address of memory location | MAR sends address 105 |
| Data bus | both directions | data or instruction | instruction copied from memory to MDR |
| Control bus | both directions | control signals | read, write, interrupt, clock signal |

---

### Address bus

#### Exam-style answer

> The address bus carries the address of the memory location or I/O device to be accessed.

#### Key points

+ Usually one-way from CPU to memory / I/O.
+ Width affects maximum addressable memory.

Example:

```text
16-bit address bus → 2^16 addresses = 65536 addresses
```

---

### Data bus

#### Exam-style answer

> The data bus carries data or instructions between CPU, memory and I/O devices.

#### Key points

+ Bi-directional.
+ Width affects how much data can be transferred at once.
+ Wider data bus can improve performance.

---

### Control bus

#### Exam-style answer

> The control bus carries control signals used to coordinate operations, such as read, write, interrupt and clock signals.

#### Common control signals

+ Memory read
+ Memory write
+ Interrupt request
+ Clock / timing signals
+ Reset

---

## Fetch-Decode-Execute Cycle

Sources: [9618/11 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=5); [9618/13 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=10); [9618/13 · October/November 2023 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=10); [9618/13 · May/June 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=11); [9618/13 · May/June 2025 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=5).

### Basic sequence

The fetch-decode-execute cycle is the repeated process used by the CPU to process instructions.

```mermaid
flowchart TD
A[PC stores address of next instruction] --> B[PC copied to MAR]
B --> C[Address sent on address bus]
C --> D[Memory read signal sent on control bus]
D --> E[Instruction copied from memory to MDR on data bus]
E --> F[MDR copied to CIR]
F --> G[PC is incremented]
G --> H[CU decodes instruction in CIR]
H --> I[Instruction is executed]
I --> A
```

---

### Fetch stage

#### Step-by-step

1. The address of the next instruction is copied from **PC to MAR**.
2. The address is placed on the **address bus**.
3. A **memory read signal** is sent on the **control bus**.
4. The instruction is copied from memory into the **MDR** using the **data bus**.
5. The instruction is copied from **MDR to CIR**.
6. The **PC is incremented**.

#### Exam-style phrasing

> The address in the PC is copied to the MAR. The instruction at that address is fetched from memory into the MDR and then copied to the CIR. The PC is incremented.

---

### Decode stage

The CU decodes the instruction stored in the CIR.

It identifies:

+ opcode
+ operand
+ addressing mode
+ required operation
+ registers / memory locations needed

#### Example

```text
ADD #5
```

+ opcode = `ADD`
+ operand = `#5`
+ addressing mode = immediate
+ operation = add 5 to ACC

---

### Execute stage

The CPU performs the instruction.

Examples:

| Instruction | Execute action |
| --- | --- |
| `LDM #7` | load 7 into ACC |
| `LDD 20` | copy contents of memory address 20 into ACC |
| `ADD #3` | add 3 to ACC |
| `SUB 10` | subtract contents of address 10 from ACC |
| `STO 30` | store ACC into memory address 30 |
| `JMP label` | change PC to address of label |

---

### FDE common mistake table

| Mistake | Correction |
| --- | --- |
| Saying instruction goes directly from PC to CIR | PC stores address, not instruction |
| Forgetting MAR | MAR stores memory address for access |
| Forgetting MDR | MDR stores instruction/data transferred from memory |
| Saying PC increments before copying to MAR | Usually PC address is used first, then incremented |
| Mixing data bus and address bus | address bus carries address; data bus carries instruction/data |

---

## Interrupts

Sources: [9618/11 · May/June 2023 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=9); [9618/12 · May/June 2025 · Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=4); [9618/13 · October/November 2023 · Q9(c), Q9(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=10).

### What is an interrupt?

An interrupt is a signal that tells the processor that an event needs attention.

Examples:

+ key pressed
+ mouse clicked
+ printer needs data
+ disk operation completed
+ error occurred
+ timer event

---

### Interrupt handling sequence

```mermaid
flowchart TD
A[Interrupt occurs] --> B[Interrupt flag is set]
B --> C[CPU completes current FDE cycle]
C --> D[CPU checks interrupt priority]
D --> E{Higher priority?}
E -- No --> F[Continue current process]
E -- Yes --> G[Save current register values on stack]
G --> H[Call Interrupt Service Routine ISR]
H --> I[Process interrupt]
I --> J[Restore register values from stack]
J --> K[Return to previous process]
```

---

### Exam-style answer

> An interrupt sets a flag. At the end of the current fetch–execute cycle, the processor checks priority. For an accepted interrupt it saves the register state on the stack and runs the appropriate **ISR**. After servicing, it checks for further higher-priority requests; when none requires service, it restores the saved registers and resumes the interrupted process.

#### Required ideas / marking points

+ **interrupt flag**
+ **at end of current FDE cycle**
+ **priority**
+ **stack**
+ **register contents saved**
+ **ISR / interrupt service routine**
+ **restore registers**
+ **return to previous process**

---

## Processor Performance

Sources: [9618/11 · October/November 2023 · Q5(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=7); [9618/11 · October/November 2023 · Q5(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=8); [9618/11 · May/June 2025 · Q6(a)(ii), Q6(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=10); [9618/12 · May/June 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=7); [9618/11 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=10); [9618/12 · October/November 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=5).

### Factors affecting performance

| Factor | How it affects performance |
| --- | --- |
| Processor type | different processor designs can complete different operations or amounts of work per cycle |
| Number of cores | can process more tasks in parallel if software supports it |
| Bus width | more bits can be transferred at once |
| Clock speed | more cycles per second, so more instructions may be processed per second |
| Cache memory | a larger or faster cache can reduce accesses to slower main memory |

---

### Clock speed

Clock speed is measured in Hz.

Example:

```text
2.1 GHz = 2.1 billion cycles per second
4.0 GHz = 4.0 billion cycles per second
```

#### Exam-style answer

> A higher clock speed means more clock cycles per second, so more instructions can be fetched/decoded/executed per second.

---

### Multiple cores

A core is an independent processing unit inside the CPU.

#### Why dual-core is not always twice as fast

Strong answer:

> A dual-core processor can run tasks in parallel, but the program must be written to use multiple cores. Some tasks are sequential and cannot be split. The operating system and other processes also create overhead, so performance is not exactly doubled.

#### Key exam terms

+ **parallel processing**
+ **software must support multiple cores**
+ **tasks may be sequential**
+ **overhead**
+ **operating system scheduling**
+ **shared resources**

---

## Peripheral Ports

Sources: [9618/12 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=4); [9618/11 · October/November 2024 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=6); [9618/13 · October/November 2023 · Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=8); [9618/13 · May/June 2025 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=5); [9618/12 · May/June 2023 · Q5(c)(i), Q5(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=7).

A port provides a physical connection and an agreed interface for a peripheral. Select the port from the data and display requirements, not from the connector's appearance alone.

| Port | Principal operation | Suitable use | Selection point |
|---|---|---|---|
| USB | transfers serial data and control signals; can also supply electrical power | keyboard, external storage, printer or phone | general-purpose, supports many device types and hot-plugging |
| HDMI | carries digital video and digital audio together | monitor, projector or television | avoids separate audio cable and preserves a digital signal |
| VGA | carries an analogue video signal only | connecting an older monitor or projector | useful for legacy equipment, but needs a separate audio connection and conversion may reduce quality |

**Common error:** HDMI and VGA are display interfaces; USB is a general peripheral interface. Do not claim that VGA carries digital audio.

### Worked port selection

A presentation computer must send picture and sound to a modern projector through one cable. **HDMI** is the justified choice because it carries digital video and audio together. VGA would require a separate audio connection; USB is not the stated display input.

---

## Assembly Language

Sources: [9618/12 · May/June 2025 · Q7(a)(i), Q7(a)(ii), Q7(a)(iii), Q7(b)(i), Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=12); [9618/13 · May/June 2025 · Q5(a)(i), Q5(a)(ii), Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=9); [9618/11 · October/November 2023 · Q8(b)(i), Q8(b)(ii), Q8(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=10); [9618/12 · October/November 2023 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=10); [9618/12 · October/November 2023 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=11); [9618/13 · May/June 2024 · Q3(a), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=4).

### Assembly language vs machine code

| Feature | Assembly language | Machine code |
| --- | --- | --- |
| Form | mnemonics and labels | binary instructions |
| Readability | easier for humans | directly executed by processor |
| Translation | needs assembler | no translation needed |
| Example | `LDM #10` | binary opcode + operand |

#### Exam-style answer

> Assembly language uses mnemonics and symbolic addresses. It must be translated by an assembler into machine code, which is binary and can be executed by the processor.

---

### Instruction format

Most assembly instructions contain:

```text
OPCODE OPERAND
```

| Part | Meaning |
| --- | --- |
| Opcode | operation to perform |
| Operand | value, register or address used by the operation |

Example:

```text
ADD #5
```

+ opcode = `ADD`
+ operand = `#5`

---

### Common instruction groups

| Group | Examples | Meaning |
| --- | --- | --- |
| Data movement | LDM, LDD, LDI, LDX, LDR, MOV, STO | move data between memory/registers |
| Input/output | IN, OUT | communicate with I/O devices |
| Arithmetic and shift | ADD, SUB, INC, DEC, LSL, LSR | calculations and logical bit shifts |
| Unconditional/conditional | JMP, JPE, JPN | change flow of execution; `JPE` follows a true comparison and `JPN` a false comparison |
| Compare | CMP, CMI | compare ACC with an immediate/direct operand or with a value found indirectly |
| Program control | END | return control to the operating system |

---

### Current example instruction set

In this example instruction set, `ACC` is the only general-purpose working register available to the programmer. The architecture section classifies it by its dedicated role in arithmetic and logic.

| Instruction | Effect |
| --- | --- |
| `LDM #n` | load the immediate denary value `n` into ACC |
| `LDD address` | load the contents of the directly addressed location into ACC |
| `LDI address` | use the contents of `address` as a second address, then load from that location |
| `LDX address` | load from the effective address `address + IX` |
| `LDR #n` | load the immediate denary value `n` into IX |
| `MOV IX` | copy ACC into IX |
| `STO address` | store ACC at the directly addressed location |
| `ADD address` / `ADD #n` | add a directly addressed value / immediate value to ACC |
| `SUB address` / `SUB #n` | subtract a directly addressed value / immediate value from ACC |
| `INC register` / `DEC register` | add one to / subtract one from ACC or IX |
| `JMP address` | jump unconditionally to an absolute or symbolic address |
| `CMP address` / `CMP #n` | compare ACC with a directly addressed / immediate value |
| `CMI address` | compare ACC with the value reached through indirect addressing |
| `JPE address` | jump when the preceding comparison was true |
| `JPN address` | jump when the preceding comparison was false |
| `IN` | read one character and place its ASCII code in ACC |
| `OUT` | display the character whose ASCII code is held in ACC |
| `LSL #n` | logically shift ACC left by `n` places; zeros enter at the right and outgoing left bits are lost |
| `LSR #n` | logically shift ACC right by `n` places; zeros enter at the left and outgoing right bits are lost |
| `END` | return control to the operating system |

An immediate operand supplies a value. The prefixes `#`, `B` and `&` indicate denary, binary and hexadecimal respectively. For example, `#65`, `B01000001` and `&41` represent the same value. If `IN` reads `A`, ACC becomes 65. After `INC ACC`, `OUT` displays `B`.

An address may be absolute or symbolic. With bitwise `AND`, `OR` and `XOR`, distinguish a literal mask from the contents at an address. Starting each time with ACC = `&2C` and memory location 8 holding `&04`:

| Operation | Immediate mask | Mask from memory |
| --- | --- | --- |
| Test | `AND #8` gives `&08` | `AND 8` gives `&04` |
| Set | `OR B00000010` gives `&2E` | `OR 8` gives `&2C` |
| Toggle | `XOR &20` gives `&0C` | `XOR 8` gives `&28` |

---

## Addressing Modes

Sources: [9618/12 · May/June 2025 · Q7(a)(ii), Q7(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=12); [9618/13 · May/June 2025 · Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=9); [9618/11 · October/November 2023 · Q8(b)(ii), Q8(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=10); [9618/12 · May/June 2023 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=6); [9618/12 · October/November 2025 · Q3(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=5).

### Immediate addressing

#### Example

```text
LDM #10
```

#### Meaning

The operand is the actual value.

> Load the value 10 into ACC.

#### Keyword

+ **literal value**
+ **actual value**
+ A constant such as `#10`, `B00001010` or `&0A` supplies the value 10. Check the whole operand and the operation. In `LDD BUFFER`, `BUFFER` is a symbolic address even though it starts with B.

---

### Direct addressing

#### Example

```text
LDD 10
```

#### Meaning

The operand is the memory address.

> Load the contents of memory address 10 into ACC.

If memory address 10 contains 45, then ACC becomes 45.

---

### Indirect addressing

#### Example

```text
LDI 10
```

#### Meaning

The operand gives an address that stores another address.

If:

```text
Memory[10] = 25
Memory[25] = 99
```

Then:

```text
LDI 10
```

loads `99` into ACC.

#### Exam-style phrasing

> The address to be used is stored at the given address.

---

### Indexed addressing

#### Example

```text
IX = 3
LDX 20
```

#### Meaning

Effective address = base address + index register.

```text
20 + 3 = 23
```

The contents of memory address 23 are loaded into ACC.

#### Used for

+ arrays
+ tables
+ repeated data structures

---

### Relative addressing

#### Meaning

The operand gives an **offset from a base address**. If the base is the program counter, the effective address is PC + offset; use the base stated in the question.

Example in a question that specifies PC-relative jumps:

```text
JMP +4
```

The target is the stated PC value plus 4. An ordinary `JMP label` in the example instruction set gives a named target.

#### Used for

+ branch instructions
+ loops
+ position-independent code

---

### Addressing mode comparison table

| Mode | Operand represents | Example | Final action |
| --- | --- | --- | --- |
| Immediate | actual value | `LDM #5` | ACC = 5 |
| Direct | memory address | `LDD 20` | ACC = Memory[20] |
| Indirect | address containing another address | `LDI 20` | ACC = Memory[Memory[20]] |
| Indexed | base address + IX | `LDX 20` | ACC = Memory[20 + IX] |
| Relative | offset from PC | `JMP +4` | PC = PC + 4 |

---

## Assembly Trace Method

### How to trace ACC / IX questions

Use this checklist:

1. Identify starting ACC and IX.
2. Read the instruction set carefully.
3. For each instruction, decide if operand is:
   + value
   + address
   + address of address
   + address + IX
4. Update ACC or IX.
5. Do not change memory unless instruction stores data.
6. Write final ACC / IX.

---

### Worked example

Memory:

| Address | Data |
| ---: | ---: |
| 10 | 1 |
| 11 | 3 |
| 12 | 5 |
| 13 | 11 |
| 14 | 10 |
| 15 | 16 |
| 16 | 12 |

Initial:

```text
ACC = 10
IX = 0
```

Program:

```text
LDR #2
LDX 14
ADD #2
```

Step-by-step:

| Instruction | Meaning | ACC | IX |
| --- | --- | ---: | ---: |
| Start | initial values | 10 | 0 |
| `LDR #2` | load 2 into IX | 10 | 2 |
| `LDX 14` | load Memory[14 + IX] = Memory[16] | 12 | 2 |
| `ADD #2` | ACC = 12 + 2 | 14 | 2 |

Answer:

```text
ACC = 14
IX = 2
```

---

## Two-Pass Assembler

Sources: [9618/12 · May/June 2023 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=6); [9618/11 · October/November 2023 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=10).

### Why two passes?

Assembly language uses labels and symbolic addresses.  
The assembler may not know the address of a label when it first sees it.

So it uses two passes:

+ **Pass 1:** build symbol table
+ **Pass 2:** generate machine code

---

### Pass 1

Pass 1 usually:

+ scans the source code
+ removes comments / spaces
+ records labels and their addresses
+ creates a symbol table
+ calculates addresses
+ reports some syntax errors

#### Exam-style phrasing

> Pass 1 builds the symbol table by storing labels and their corresponding memory addresses.

---

### Pass 2

Pass 2 usually:

+ replaces mnemonics with binary opcodes
+ replaces labels with addresses
+ converts operands into binary
+ generates object code / machine code
+ reports remaining errors

#### Exam-style phrasing

> Pass 2 uses the symbol table to translate mnemonics and symbolic addresses into machine code.

---

## Bit Manipulation

Sources: [9618/12 · October/November 2024 · Q8(b)(i), Q8(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=9); [9618/13 · October/November 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=10); [9618/13 · October/November 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=8); [9618/11 · October/November 2025 · Q4(a), Q4(b), Q4(c), Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=7); [9618/11 · May/June 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=5).

### Why bit manipulation is used

Bit manipulation means working directly with individual bits.

It is used to:

+ check sensor states
+ set control bits
+ clear bits
+ toggle bits
+ pack multiple Boolean values into one byte
+ control hardware devices

Example:

```text
Bit 0 = door sensor
Bit 1 = light sensor
Bit 2 = motion sensor
Bit 3 = alarm output
```

---

### Bitwise AND

#### Purpose

AND is often used to **check / mask** whether a bit is 1.

Rule:

| A | B | A AND B |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

Example:

```text
ACC  = 10110110
Mask = 00000100
AND  = 00000100
```

Result is not zero, so bit 2 was set.

#### Exam-style phrasing

> AND with a mask is used to isolate/check a specific bit.

---

### Bitwise OR

#### Purpose

OR is often used to **set a bit to 1**.

Rule:

| A | B | A OR B |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

Example:

```text
ACC  = 10110000
Mask = 00000100
OR   = 10110100
```

Bit 2 is set to 1.

---

### Bitwise XOR

#### Purpose

XOR is often used to **toggle** a bit.

Rule:

| A | B | A XOR B |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Example:

```text
ACC  = 10110100
Mask = 00000100
XOR  = 10110000
```

Bit 2 changed from 1 to 0.

---

### Logical shift

#### Rules

| Shift | What happens |
| --- | --- |
| Logical left shift | bits move left; zeros enter on right |
| Logical right shift | bits move right; zeros enter on left |
| Bits shifted out | lost |

Example:

```text
Original: 00110110
Logical left shift 2:
11011000
```

```text
Original: 10110110
Logical right shift 2:
00101101
```

On an 8-bit unsigned value, a logical left shift by one is equivalent to multiplying by 2 only when no significant `1` is lost. A logical right shift by one performs integer division by 2 and discards any remainder bit.

The syllabus assembly instructions apply these exact logical operations to ACC:

```text
ACC = 00110110
LSL #2          // ACC becomes 11011000
LSR #3          // ACC becomes 00011011
```

`LSL #n` and `LSR #n` do not preserve a negative sign: zeros always enter the vacant positions.

---

### Arithmetic shift

An arithmetic shift treats the bit pattern as a signed two's-complement integer.

- arithmetic left: bits move left and zeros enter on the right, so its bit movement matches logical left shift; overflow can change the sign or discard a significant bit
- arithmetic right: bits move right and copies of the original sign bit enter on the left, preserving the sign

```text
Original: 11110100
Arithmetic left shift 1:
11101000
```

Example:

```text
Original: 11110100
Arithmetic right shift 2:
11111101
```

The leftmost sign bit remains 1, so the number stays negative.

#### Difference from logical right shift

```text
Original: 11110100

Logical right shift 2:     00111101
Arithmetic right shift 2:  11111101
```

---

### Cyclic shift / rotate

In a cyclic shift, bits shifted out at one end re-enter at the other end.

Example:

```text
Original: 10110010
Cyclic left shift 1:
01100101
```

The leftmost `1` moves to the rightmost position.

```text
Original: 10110010
Cyclic right shift 2:
10101100
```

For a cyclic right shift, each bit leaving the right end re-enters at the left. No bit is lost and no zero is automatically inserted.

### Choosing the correct shift

| Required behaviour | Correct shift |
| --- | --- |
| move bits and fill with zeros | logical left/right |
| divide a negative signed value while retaining its sign | arithmetic right |
| move a signed value left while checking for overflow | arithmetic left |
| rotate a fixed-width bit pattern without losing a bit | cyclic left/right |

### Worked monitor-and-control mask

Suppose ACC stores eight sensor flags. Bit 2 is a door sensor and bit 3 controls an alarm. Number bits from 0 on the right. Start each operation with the original byte.

1. Test the door with `ACC AND 00000100`; a non-zero result means the door is open.
2. Set the alarm with `ACC OR 00001000`.
3. Clear the alarm with `ACC AND 11110111`.
4. Toggle the alarm with `ACC XOR 00001000`.

Testing with AND clears every other bit in the result. Save or reload the original byte before changing the alarm. For `10110110` the test produces `00000100`. Setting the alarm on the original byte gives `10111110`, keeping all other flags intact.

---

## Key exam terms

### CPU / architecture

+ **stored program concept**
+ **instructions and data stored in memory**
+ **fetch-decode-execute cycle**
+ **ALU carries out arithmetic and logical operations**
+ **CU coordinates operations / sends control signals**
+ **system clock synchronises operations**
+ **IAS stores programs and data currently in use**

### Registers

+ **PC stores address of next instruction**
+ **MAR stores memory address being accessed**
+ **MDR stores data/instruction transferred to/from memory**
+ **CIR stores current instruction**
+ **ACC stores intermediate/result of calculation**
+ **IX stores offset for indexed addressing**
+ **SR stores status flags as individual bits**

### Buses

+ **address bus carries memory address**
+ **data bus carries data/instructions**
+ **control bus carries control signals**
+ **read/write signal**
+ **bi-directional data bus**
+ **data-bus width affects bits transferred per transfer; address-bus width affects addressable memory**

### Interrupts

+ **interrupt flag is raised**
+ **checked at end of current FDE cycle**
+ **priority**
+ **register contents saved on stack**
+ **ISR called**
+ **registers restored**
+ **returns to previous process**

### Assembly

+ **mnemonic**
+ **opcode**
+ **operand**
+ **assembler**
+ **machine code**
+ **symbol table**
+ **immediate / direct / indirect / indexed / relative addressing**

### Bit manipulation

+ **mask**
+ **isolate a bit**
+ **set a bit**
+ **toggle a bit**
+ **logical shift**
+ **arithmetic shift**
+ **cyclic shift**
+ **bits shifted out are lost**
+ **zeros shifted in**

---

## Topic-Specific Common Confusions

| Mistake | Why it is weak | Correct version |
| --- | --- | --- |
| PC stores the instruction | PC stores address, not instruction | PC stores address of next instruction |
| MDR stores memory address | That is MAR | MDR stores data/instruction transferred |
| SR stores “status” only | Too vague | SR stores flags as individual bits |
| CU does calculations | ALU does calculations | CU coordinates and sends control signals |
| Data bus carries addresses | Address bus does | Data bus carries data/instructions |
| Address bus is bi-directional | Usually one-way CPU to memory | address bus carries address from CPU |
| Dual-core always twice as fast | Depends on software/tasks | can run parallel tasks if supported |
| Assembly = machine code | Assembly needs translation | assembler converts mnemonics to binary |
| `#5` means address 5 | In this syllabus, `#` usually immediate value | `#5` means literal value 5 |
| Indirect = direct | Not same | indirect uses address stored at given address |
| Indexed uses address only | Missing IX | effective address = base + IX |
| Logical right shift preserves sign | That is arithmetic right shift | logical shift inserts zeros |
| XOR sets a bit | XOR toggles if mask bit is 1 | OR sets; XOR toggles |

---

## Scenario Answer Bank

### “Describe the role of register X”

Template:

> The [register] stores [specific item]. It is used during [specific CPU process] to [specific action].

Example:

> The MAR stores the address of the memory location being accessed. During the fetch stage, the address from the PC is copied into the MAR and sent on the address bus.

---

### “Explain why a dual-core CPU is not always twice as fast”

Template:

> Multiple cores allow some tasks to be processed in parallel. However, the program must be designed to split work across cores. Some tasks are sequential and cannot be parallelised. There is also OS scheduling overhead and shared resources, so performance is not exactly doubled.

---

### “Describe the FDE cycle”

Template:

> The address of the next instruction is copied from the PC to the MAR. The address is sent on the address bus and a memory read signal is sent on the control bus. The instruction is copied from memory to the MDR using the data bus, then copied to the CIR. The PC is incremented. The CU decodes the instruction and the CPU executes it.

---

### “Describe how an interrupt is handled”

Template:

> An interrupt flag is raised. At the end of the current fetch-execute cycle, the CPU checks the interrupt register and priority. If the interrupt has higher priority, the current register contents are saved on the stack. The relevant ISR is called. After it has run, the register contents are restored and execution returns to the previous process.

---

### “Identify the addressing mode”

Template:

| Clue | Addressing mode |
| --- | --- |
| the instruction uses a literal value, e.g. `#8`, `B00000010` or `&20` | immediate |
| the instruction accesses the stated address itself | direct |
| the instruction reads an address from the stated location, then uses that address | indirect |
| the instruction adds IX to a base address | indexed |
| the instruction adds a displacement to the specified base, such as PC | relative |

---

### “Explain use of bitwise AND with a mask”

Template:

> A mask is chosen with 1 in the bit position to be tested. The value is ANDed with the mask. If the result is non-zero, that bit was set. If the result is zero, that bit was not set.

---

## Mermaid Process Diagrams

### Register transfer in fetch stage

```mermaid
sequenceDiagram
participant PC
participant MAR
participant Memory
participant MDR
participant CIR
PC->>MAR: copy address of next instruction
MAR->>Memory: send address on address bus
Memory->>MDR: send instruction on data bus
MDR->>CIR: copy instruction
PC->>PC: increment
```

### Assembly addressing modes

Read the opcode and operand together. The diagram covers the five modes above. For example, if location 23 contains 21 and location 21 contains 7, `LDD 23` loads 21 but `LDI 23` loads 7. The opcode determines whether to follow the second address.

```mermaid
flowchart TD
A["Read the instruction definition"] --> B{"Uses a literal as data?"}
B -- Yes --> C["Immediate<br/>use the value itself"]
B -- No --> D{"Adds IX to an address?"}
D -- Yes --> E["Indexed<br/>base address + IX"]
D -- No --> F{"Uses a relative offset?"}
F -- Yes --> G["Relative<br/>stated base + offset"]
F -- No --> H{"Reads a second address<br/>from memory?"}
H -- Yes --> I["Indirect<br/>follow the stored address"]
H -- No --> J["Direct<br/>use the given address"]
```

### Bit mask selection

```mermaid
flowchart LR
A[Input byte] --> B[Choose mask]
B --> C[AND to test bit]
B --> D[OR to set bit]
B --> E[XOR to toggle bit]
C --> F[Result zero or non-zero]
D --> G[Selected bit becomes 1]
E --> H[Selected bit changes]
```

---

---

## Targeted Syllabus Drill

1. Distinguish a general-purpose register from a special-purpose register. State the purpose of `PC`, `MAR`, `MDR`, `ACC`, `IX`, `CIR` and the status register. **[9]**
2. State the roles of the ALU, control unit, system clock and immediate access store. Explain what the address, data and control buses carry and give the direction of each transfer where appropriate. **[10]**
3. Explain how processor type, number of cores, bus width, clock speed and cache memory can affect computer performance. **[5]**
4. Select USB, HDMI or VGA for each requirement: a general-purpose hot-pluggable peripheral; digital video with audio; connection to an older analogue monitor. Justify each choice. **[6]**
5. Use register-transfer notation to describe a complete fetch, decode and execute cycle. **[8]**
6. Name the five required instruction groups, then state the effect of every instruction in this example set: `LDM`, `LDD`, `LDI`, `LDX`, `LDR`, `MOV`, `STO`, `ADD`, `SUB`, `INC`, `DEC`, `JMP`, `CMP`, `CMI`, `JPE`, `JPN`, `IN`, `OUT`, `END`. **[24]**
7. For each operation, start again with the 8-bit pattern `10110011`, give the result of: logical left by one; logical right by one; arithmetic left by one; arithmetic right by one; cyclic left by one; cyclic right by one. In a pump controller, bit 5 is 1 when the tank is full and bit 6 switches on a warning lamp. Number bits from 0 on the right. Use an AND mask to determine whether the tank is full. Start again with the original byte and use an OR mask to switch on the lamp. Show each mask and result. **[10]**
8. Explain the stored-program concept in a Von Neumann computer. State what is stored together and how this lets the computer perform a different task. **[2]**

### Targeted Syllabus Drill Answers

1. A general-purpose register holds working data/results for different instructions; a special-purpose register has a defined control/processor role **[2]**. `PC`: address of the next instruction **[1]**; `MAR`: address currently being accessed **[1]**; `MDR`: data/instruction moving to or from memory **[1]**; `ACC`: operand/intermediate ALU result **[1]**; `IX`: offset used in indexed addressing **[1]**; `CIR`: current instruction being decoded/executed **[1]**; status register: condition/interrupt flags **[1]**. **[9]**
2. ALU performs arithmetic, logic and shift operations; CU decodes instructions and issues control signals; clock supplies timing pulses; IAS holds instructions/data currently needed by the processor **[4]**. Address bus carries an address from processor to memory/device and is normally one-way **[2]**. Data bus carries data/instructions in either direction **[2]**. Control bus carries control/timing/status signals, with direction depending on the signal **[2]**. **[10]**
3. Processor type affects the work/instructions a design can complete per cycle **[1]**. More cores can execute more work in parallel when software supports it **[1]**. A wider bus transfers more bits in one operation **[1]**. A higher clock speed supplies more cycles per second **[1]**. A larger/faster cache can satisfy more accesses without waiting for slower main memory **[1]**. **[5]**
4. USB for a general-purpose hot-pluggable peripheral because it carries data and can provide power using a standard connection **[2]**. HDMI for digital video with audio because it carries both digitally **[2]**. VGA for the older analogue display because VGA carries analogue video **[2]**. **[6]**
5. One valid sequence is **[8]**:

   ```text
   MAR <- [PC]
   MDR <- [[MAR]]
   CIR <- [MDR]
   PC <- [PC] + 1
   decode [CIR]
   fetch any required operand
   execute the instruction in the ALU/CU
   store the result and update status flags if required
   ```

6. Groups: data movement; input/output; arithmetic; unconditional/conditional; compare **[5]**. Effects **[19]**: `LDM` loads an immediate value into ACC; `LDD` loads a directly addressed value; `LDI` follows a stored address and loads the indirectly addressed value; `LDX` loads from address plus IX; `LDR` loads an immediate value into IX; `MOV` copies ACC to the named register; `STO` stores ACC; `ADD` adds to ACC; `SUB` subtracts from ACC; `INC` adds one to ACC/IX; `DEC` subtracts one; `JMP` jumps unconditionally; `CMP` compares ACC with a direct/immediate operand; `CMI` compares ACC with an indirectly addressed value; `JPE` jumps after a true comparison; `JPN` jumps after a false comparison; `IN` inputs a character code to ACC; `OUT` outputs the character whose code is in ACC; `END` returns control to the OS. **[24]**
7. Logical left: `01100110`; logical right: `01011001`; arithmetic left: `01100110` (signed overflow because −154 is out of range); arithmetic right: `11011001`; cyclic left: `01100111`; cyclic right: `11011001` **[6]**. Test with `AND 00100000` **[1]**. The result is `00100000`, so the tank is full **[1]**. Use `OR 01000000` **[1]** on the original byte to get `11110011`, switching on the lamp without changing any other bit **[1]**. **[10]**
8. Main memory holds both program instructions and data **[1]**. The processor can fetch and execute a different set of stored instructions without rewiring the hardware **[1]**. **[2]**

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

1. State the role of the PC. [1]  
2. State the role of the MAR. [1]  
3. Give one difference between the address bus and the data bus. [1]  
4. Name the CPU component that carries out arithmetic operations. [1]  
5. What does the system clock do? [1]  
6. In `LDM #12`, identify the addressing mode. [1]  
7. In `LDX 20`, if IX = 3, what effective address is used? [1]  
8. If the PC contains `120` and a relative branch has operand `-8`, state the target address. [1]
9. What bitwise operation is commonly used to test a bit using a mask? [1]  
10. ACC contains `11010111`. State the result after `LSR #3`. [1]

## Quick Check Answers

1. Stores address of next instruction.  
2. Stores memory address being accessed.  
3. Address bus carries addresses and is usually one-way; data bus carries data/instructions and is bi-directional.  
4. ALU.  
5. Generates timing signals / synchronises CPU operations.  
6. Immediate addressing.  
7. 23.  
8. `112`.
9. AND.  
10. `00011010`.

---

## 20-Mark Exam Practice

**Total: 20 marks**

### Question 1: Registers, FDE cycle and ports [6]

(a) State the role of each register. [2]

| Register | Role |
| --- | --- |
| PC | |
| MDR | |

(b) Describe the fetch stage of the fetch-decode-execute cycle. [3]

(c) State why HDMI is more suitable than VGA when one cable must carry a presentation's picture and sound. [1]

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points

(a)

+ PC stores address of next instruction [1]
+ MDR stores data/instruction being transferred to/from memory [1]

(b)

+ PC copied to MAR [1]
+ address sent to memory / on address bus and memory read signal sent [1]
+ instruction copied through MDR to CIR and PC incremented [1]

(c) HDMI carries both digital video and digital audio, whereas VGA carries analogue video only [1].

---

### Question 2: Two-pass assembly and trace [7]

(a) A two-pass assembler receives this source program.

```text
00  JMP START
01  VALUE: 5
02  START: LDD VALUE
03  END
```

State the two symbol-table entries created in pass one, the numeric operands substituted in pass two, and what pass two produces. [3]

(b) Complete the final ACC for each program. [4]

Memory:

| Address | Data |
| ---: | ---: |
| 20 | 4 |
| 21 | 7 |
| 22 | 12 |
| 23 | 21 |
| 24 | 8 |
| 25 | 3 |

Initial values:

```text
ACC = 0
IX = 0
```

Instruction set:

| Instruction | Meaning |
| --- | --- |
| `LDM #n` | load value n into ACC |
| `LDD address` | load contents of address into ACC |
| `LDI address` | load contents of second address stored at given address into ACC |
| `LDR #n` | load value n into IX |
| `LDX address` | load contents of address + IX into ACC |
| `ADD #n` | add value n to ACC |
| `ADD address` | add contents of address to ACC |
| `SUB #n` | subtract value n from ACC |

| Program | Code | ACC |
| --- | --- | --- |
| 1 | `LDM #20`<br>`ADD #5` | |
| 2 | `LDD 22`<br>`SUB #2` | |
| 3 | `LDI 23`<br>`ADD #1` | |
| 4 | `LDR #2`<br>`LDX 20`<br>`ADD 25` | |

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points

**(a)** Pass one records `VALUE = 01` and `START = 02` in the symbol table **[1]**; pass two replaces `START` in `JMP START` with `02` and `VALUE` in `LDD VALUE` with `01` **[1]**; pass two translates the resolved instructions/data into machine/object code **[1]**. **[3]**

**(b)**

Program 1:

```text
LDM #20 → ACC = 20
ADD #5 → ACC = 25
```

ACC = 25 [1]

Program 2:

```text
LDD 22 → ACC = Memory[22] = 12
SUB #2 → ACC = 10
```

ACC = 10 [1]

Program 3:

```text
LDI 23 → Memory[23] = 21, Memory[21] = 7
ACC = 7
ADD #1 → ACC = 8
```

ACC = 8 [1]

Program 4:

```text
LDR #2 → IX = 2
LDX 20 → Memory[20 + 2] = Memory[22] = 12
ADD 25 → ACC = 12 + Memory[25] = 15
```

ACC = 15 [1]

---

### Question 3: Interrupts and bit manipulation [7]

(a) A keyboard interrupt occurs while the CPU is running another process. Describe how the interrupt is handled. [3]

(b) A sensor byte is stored in ACC:

```text
ACC = 11001011
```

Bit 4 indicates whether a door is open. Number the bits from 0 at the right. A value of 1 means open. Give a mask and show how to use it to determine the state of this door. [2]

(c) ACC contains `10011010`. Give the result of a logical right shift by two and an arithmetic right shift by two. Explain the difference. [2]

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points

(a) Suggested allocation: up to [3]: interrupt request/flag is raised and checked after the current instruction/FDE cycle [1]; CPU checks priority and saves the current process/register state [1]; ISR runs, then saved state is restored and the interrupted process can resume [1].

(b)

+ AND ACC with `00010000` to isolate bit 4 [1]
+ `11001011 AND 00010000 = 00000000`, so the door is closed [1]

(c) Logical right gives `00100110` [1]. Arithmetic right gives `11100110` because it copies the sign bit into the two vacated positions [1].

---

## Final Revision Checklist

- [ ] I can trace FDE, registers, buses and interrupts accurately.
- [ ] I can select USB, HDMI or VGA from a stated requirement.
- [ ] I can trace the current instruction set and five addressing modes.
- [ ] I can explain two-pass assembly, shifts and bit masks.
- [ ] I can complete and self-mark both chapter practices.
