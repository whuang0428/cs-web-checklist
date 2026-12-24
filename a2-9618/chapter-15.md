# A2 9618 Chapter 15: Hardware and Virtual Machines

<div class="chapter-meta"><strong>A2 9618 · Paper 3</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: processor architectures; parallel processing and virtual machines; Boolean algebra and sequential logic.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


<span id="_3-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to compare processors, explain virtual execution, simplify Boolean expressions and build circuits.

### Compare processors

<span lang="zh-CN">用指令复杂度、长度、周期和流水线建立成对比较。</span>

- RISC uses fewer simple fixed-format instructions and many registers.
- CISC uses a larger set of complex variable-length instructions that may take several cycles.
- Regular RISC instructions simplify pipelining, while CISC may reduce the number of instructions per task.

**Exam cue:** Compare the same processor feature on both sides.

### Explain parallel processing and VMs

<span lang="zh-CN">先区分指令流和数据流，再说明主机、客户机和虚拟机监控器。</span>

- SISD, SIMD, MISD and MIMD classify systems by instruction and data streams.
- Massively parallel systems divide suitable work across many processing elements.
- A hypervisor runs isolated guest systems on a host but introduces resource overhead.

**Exam cue:** Link the architecture or virtual-machine benefit to the workload.

### Simplify Boolean expressions

<span lang="zh-CN">每一步只应用一条代数定律，并保持补运算准确。</span>

- Apply identity, complement, absorption and distributive laws systematically.
- Use De Morgan's laws by changing the operator and complementing every term.
- Confirm a simplification with a truth table or Karnaugh map when appropriate.

**Exam cue:** Name or show each transformation so method marks remain visible.

### Build logic circuits

<span lang="zh-CN">把表达式、真值表和组合或时序电路逐步对应。</span>

- Half and full adders combine gates to produce sum and carry outputs.
- SR and JK flip-flops store state according to inputs and the current output.
- Karnaugh-map groups must contain powers of two and may wrap across edges.

**Exam cue:** Label intermediate signals and use the required gate or flip-flop notation.

---

## 15.1 Processors, Parallel Processing and Virtual Machines

### RISC processors

Sources: [9618/31 · May/June 2024 · Q11(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=14); [9618/31 · October/November 2024 · Q2](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=5).

#### Core idea
RISC means **Reduced Instruction Set Computer**.

RISC processor <span lang="zh-CN">的设计思想是</span>：
<span lang="zh-CN">用较少</span>、<span lang="zh-CN">较简单</span>、<span lang="zh-CN">格式较固定的指令</span>，<span lang="zh-CN">让</span> CPU <span lang="zh-CN">更容易快速执行和流水线处理</span>。

#### Exam-style answer
> A RISC processor uses a relatively small number of simple instructions, often fixed length and fixed format. It uses general-purpose registers. Simple operations may need only one cycle in the execution stage, making a regular pipeline easier to design.
>

#### Required ideas / marking points
+ **Reduced Instruction Set Computer**
+ **few instructions**
+ **simple instructions**
+ **fixed length / fixed format**
+ **single-cycle execution stage for simple operations in this model**
+ **general-purpose registers**
+ **pipelining**
+ **hard-wired control unit**

#### Processor design features
| Feature | Explanation |
| --- | --- |
| Few instructions | instruction set is reduced |
| Simple instructions | each instruction does a small operation |
| Fixed length / fixed format | easier to fetch and decode |
| Single-cycle execution stage | an ALU operation may take one cycle here, even though fetching, decoding and writing back need other stages |
| Many registers | less need to access main memory |
| Easier pipelining | regular instructions fit pipeline stages better |
| Software emphasis | compiler may do more work |

#### Common weak answer
> RISC is faster and simpler.
>

This is too vague. You need features such as **fixed length instructions**, **few/simple instructions**, **one cycle in the execution stage**, **registers**, or **pipelining**.

---

### CISC processors

Sources: [9618/32 · October/November 2024 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=10).

CISC means **Complex Instruction Set Computer**.

CISC processor <span lang="zh-CN">的设计思想是</span>：
<span lang="zh-CN">一条指令可以完成更复杂的操作</span>，<span lang="zh-CN">因此程序可能需要更少的指令</span>，<span lang="zh-CN">但</span> CPU <span lang="zh-CN">解码和执行会更复杂</span>。

#### Exam-style answer
> A CISC processor has a larger instruction set with more complex instructions. Instructions may be variable length and may take several clock cycles to execute. The design emphasis is more on hardware.
>

#### RISC vs CISC comparison

| Area | RISC | CISC |
| --- | --- | --- |
| Full name | Reduced Instruction Set Computer | Complex Instruction Set Computer |
| Number of instructions | fewer | more |
| Instruction complexity | simple | complex |
| Instruction length | usually fixed | may be variable |
| Execution stage in this model | often one cycle for a simple operation | complex operations may need several cycles |
| Registers | many general-purpose registers | may use fewer registers |
| Pipelining | easier to apply | more difficult because instructions vary |
| Design emphasis | software / compiler | hardware |
| Program length | may need more instructions | may need fewer instructions |

#### Exam sentence
> RISC uses simpler fixed-length instructions, so pipelining is easier. CISC uses more complex instructions that may take several cycles, so decoding and pipelining are more complex.
>

---

### Interrupt handling on RISC and CISC processors

Sources: [9618/31 · May/June 2024 · Q11(b), 11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=14).

For both RISC and CISC, detect the interrupt at an instruction-cycle boundary, save register state on the stack, execute the ISR and restore that state. The pipelined case adds several instructions already in progress. In the pipeline model used by the cited question, unfinished instructions are discarded except the final/write-back instruction; execution resumes at the next instruction after servicing. Keep this question-specific pipeline model separate from the shared save–service–restore sequence.

#### Basic interrupt sequence
Interrupt handling <span lang="zh-CN">的核心不是</span>“CPU stop”，<span lang="zh-CN">而是</span>：

1. interrupt is detected
2. current process/program is temporarily stopped
3. registers / program counter / status are saved
4. Interrupt Service Routine (**ISR**) is executed
5. saved register values are restored
6. original program continues

#### Exam-style answer
> When an interrupt is detected, the current program is temporarily stopped and the status of registers / program counter is stored on the stack. The Interrupt Service Routine is executed. After the interrupt has been serviced, the saved register values are restored and the original program continues.
>

#### Pipeline issue
Pipelining <span lang="zh-CN">会让</span> interrupt handling <span lang="zh-CN">更复杂</span>，<span lang="zh-CN">因为</span> pipeline <span lang="zh-CN">里可能已经有多条</span> instruction <span lang="zh-CN">正在不同</span> stage <span lang="zh-CN">中执行</span>。

#### Exam phrase
> Several instructions may be active when the interrupt arrives. Flush the unfinished pipeline work as specified by the processor model, preserve the correct restart position and, after the ISR, restart with the next instruction in sequence.
>

#### Common mistake
| Mistake | Correction |
| --- | --- |
| saying "CPU deletes the current program" | current state is saved, not deleted |
| forgetting ISR | include **Interrupt Service Routine** |
| saying registers are saved in RAM only | state that the processor saves its state, commonly on the stack |
| ignoring pipeline issue | for RISC/pipelining questions, mention instructions already in pipeline |

---

### Pipelining in RISC processors

Sources: [9618/32 · May/June 2023 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8); [9618/32 · May/June 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=9); [9618/31 · May/June 2024 · Q11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=14).

#### Core idea
Pipelining means different instructions can be at different stages of execution at the same time.

Example stages:

```mermaid
flowchart LR
A[Fetch] --> B[Decode]
B --> C[Execute]
C --> D[Memory access]
D --> E[Write back]
```

If each of these five stages takes one clock cycle, one instruction still takes five cycles to cross the pipeline (**latency**). Once full, the pipeline can finish one instruction per cycle (**throughput**) if there are no stalls. Three consecutive instructions then finish at the ends of cycles 5, 6 and 7.

#### Why RISC works well with pipelining
RISC instructions are usually:

+ simple
+ fixed length
+ fixed format
+ easy to divide into regular stages

This makes pipeline stages more regular.

#### Exam-style answer
> Pipelining allows several instructions to be processed at the same time, with each instruction at a different stage. RISC processors are suitable for pipelining because instructions are simple and fixed length.
>

#### Benefits
+ improves instruction throughput
+ less idle time in CPU stages
+ multiple instructions are in progress at once

#### Limitation
+ branch / jump instructions may disrupt pipeline
+ interrupts can cause pipeline flushing
+ dependencies between instructions can create hazards

---

## Parallel Processing Architectures

### Flynn's four architectures

Sources: [9618/31 · October/November 2023 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4); [9618/32 · October/November 2023 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=8).

The four basic computer architectures are:

+ **SISD**
+ **SIMD**
+ **MISD**
+ **MIMD**

The key exam skill is:
**Instruction stream** <span lang="zh-CN">和</span> **data stream** <span lang="zh-CN">分别是</span> single <span lang="zh-CN">还是</span> multiple。

---

### SISD

Sources: [9618/31 · October/November 2023 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4).

#### Full name
**Single Instruction, Single Data**

#### Exam-style answer
> SISD has one processor executing one instruction stream on one data stream. Instructions are executed sequentially.
>

#### Example
A traditional single-core computer running one instruction at a time.

#### Keywords
+ **single instruction**
+ **single data**
+ **one processor**
+ **sequential execution**

---

### SIMD

Sources: [9618/32 · October/November 2023 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=8).

#### Full name
**Single Instruction, Multiple Data**

#### Exam-style answer
> SIMD performs the same instruction on multiple data items at the same time.
>

#### Example
Applying the same image filter to many pixels at once.

#### Keywords
+ **same instruction**
+ **multiple data streams**
+ **simultaneously**
+ **parallel processing**

#### Common mistake
> SIMD means many instructions happen at once.
>

Wrong. SIMD = one instruction, many data items.

---

### MISD

Sources: [9618/32 · October/November 2023 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=8).

#### Full name
**Multiple Instruction, Single Data**

#### Exam-style answer
> MISD performs different instructions on the same data stream.
>

#### Example
A fault-tolerant system where the same data is processed by different processors using different operations.

#### Keywords
+ **multiple instructions**
+ **single data stream**
+ **same data**
+ **independent processors**

#### Exam warning
MISD is less common in real systems, but it is still syllabus content.

---

### MIMD

Sources: [9618/31 · October/November 2023 · Q5](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4).

#### Full name
**Multiple Instruction, Multiple Data**

#### Exam-style answer
> MIMD has multiple processors that can execute different instructions on different data streams independently or asynchronously.
>

#### Example
A multi-core computer running different tasks on different cores.

#### Keywords
+ **multiple instructions**
+ **multiple data streams**
+ **many processors**
+ **independent / asynchronous**

---

### Quick comparison table

| Architecture | Instructions | Data | Simple exam phrase |
| --- | --- | --- | --- |
| SISD | single | single | one processor runs one instruction on one data item |
| SIMD | single | multiple | same operation applied to many data items |
| MISD | multiple | single | different operations applied to same data |
| MIMD | multiple | multiple | different processors run different instructions on different data |

---

## Massively Parallel Computers

Sources: [9618/31 · May/June 2023 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=7).

### Definition
A massively parallel computer uses a large number of processors or separate computers to perform coordinated computations at the same time.

#### Exam-style answer
> A massively parallel computer contains a large number of processors / computers connected together, simultaneously performing coordinated computations and communicating using messages.
>

#### Required ideas / marking points
+ **large number of processors**
+ **separate computers connected together**
+ **simultaneously**
+ **coordinated computations**
+ **message interface**
+ **network infrastructure**

#### Uses
| Use | Why massively parallel is suitable |
| --- | --- |
| weather forecasting | huge number of repeated calculations |
| scientific simulation | can divide problem into smaller parts |
| AI training | many matrix/vector operations |
| image/video rendering | independent frames/pixels can be processed |
| cryptography research | many possible keys can be tested |

#### Common mistake
> It is just a very fast computer.
>

Too vague. A complete answer identifies **many processors** and **parallel coordinated processing**.

---

## Virtual Machines

### Concept of a virtual machine

Sources: [9618/32 · May/June 2024 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=12).

A **virtual machine (VM)** is a software-based emulation of a computer system. It runs on a physical computer but behaves like a separate computer.

#### Key terms
| Term | Meaning |
| --- | --- |
| Host machine | physical computer that provides resources |
| Guest machine | virtual machine running on the host |
| Host OS | controls physical resources and runs the VM software in the hosted model |
| Guest OS | runs inside the VM and controls its virtual resources through the VM/host |
| Hypervisor | software that creates and manages VMs |
| Emulation / virtualisation | making software behave like hardware |

#### Exam-style answer
> A virtual machine is a software implementation / emulation of a computer system that runs on a host computer and allows a guest operating system or program to run as if it had its own hardware.
>

---

### Roles / examples of virtual machines

Sources: [9618/32 · May/June 2024 · Q9(a), 9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=12).

| Role | Example |
| --- | --- |
| running different OS | running Linux on a Windows host |
| testing software safely | test malware or unstable programs in isolated VM |
| server consolidation | several virtual servers on one physical server |
| legacy software | run old software on a modern machine |
| cloud computing | cloud providers allocate virtual servers |
| education | students practise OS/network setup safely |

#### Scenario answer
> A VM allows the company to run several virtual servers on one physical server, reducing hardware cost and making better use of resources.
>

---

### Benefits of virtual machines

Sources: [9618/32 · May/June 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=12).

| Benefit | Explanation |
| --- | --- |
| Isolation | software inside one VM is separated from host/other VMs |
| Portability | VM can be moved or copied more easily than physical machine |
| Cost saving | fewer physical machines needed |
| Resource sharing | host resources can be divided among VMs |
| Testing safety | risky software can be tested without damaging host |
| Legacy support | old OS/software can still run |
| Easy backup | VM image can be snapshotted or restored |

#### Exam-style answer
> Virtual machines allow several operating systems or servers to run on one physical machine. They provide isolation, make testing safer, reduce hardware costs, and allow VM images to be backed up or moved easily.
>

---

### Limitations of virtual machines

Sources: [9618/32 · May/June 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=12).

| Limitation | Explanation |
| --- | --- |
| Performance overhead | extra code and shared CPU/RAM can make the guest slower than equivalent native execution |
| Hardware support | some hardware cannot be emulated or directly accessed from the guest |
| Resource competition | multiple VMs share CPU/RAM/storage |
| Single point of failure | if host fails, all VMs on it may fail |
| Security risk | misconfigured VM can still be attacked |
| Management complexity | many VMs can be hard to maintain |
| Licensing cost | some OS/software licences may still be needed |

#### Exam-style answer
> Virtual machines can reduce performance because resources are shared and the hypervisor adds overhead. If the host machine fails, all virtual machines on that host may be affected.
>

---

## 15.2 Boolean Algebra and Logic Circuits

At AS level, basic gate questions normally use gates with no more than two inputs. At A2, an AND, OR, NAND or NOR gate may have **more than two inputs**. Apply the gate rule across every input; NOT remains a single-input gate and XOR questions should follow the definition supplied by the circuit.

### Worked three-input gate example

For `X = (A AND B AND C) OR (NOT C)`, the three-input AND gate outputs 1 only when all three inputs are 1. Its output and `NOT C` feed the final OR gate.

| A | B | C | A AND B AND C | NOT C | X |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 1 |

When drawing the circuit, show `A`, `B` and `C` entering one three-input AND symbol. Send `C` through NOT, then join both intermediate outputs at OR. Do not silently replace the three-input gate with an unexplained two-input symbol.

### Boolean algebra notation

Sources: [9618/32 · May/June 2025 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=8); [9618/32 · May/June 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=9); [9618/33 · October/November 2025 · Q6(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=9); [9618/33 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=10); [9618/32 · October/November 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=8); [9618/32 · October/November 2024 · Q6(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=9); [9618/31 · October/November 2023 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=5); [9618/31 · October/November 2024 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=8); [9618/31 · October/November 2024 · Q7(d)(i), 7(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=10).

| Symbol | Meaning | Logic gate |
| --- | --- | --- |
| `.` | AND | AND |
| `+` | OR | OR |
| overbar / `'` / NOT | NOT | NOT |

Example:

```text
A.B + C
```

means:

```text
(A AND B) OR C
```

#### Common mistake
`+` does not mean arithmetic addition in Boolean algebra.
It means **OR**.

---

### Core Boolean laws

Sources: [9618/32 · May/June 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=9); [9618/31 · October/November 2023 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=5); [9618/32 · October/November 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=6); [9618/33 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=10); [9618/31 · May/June 2023 · Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=7).

| Law | AND form | OR form |
| --- | --- | --- |
| Identity | `A.1 = A` | `A + 0 = A` |
| Null | `A.0 = 0` | `A + 1 = 1` |
| Idempotent | `A.A = A` | `A + A = A` |
| Complement | `A.A' = 0` | `A + A' = 1` |
| Commutative | `A.B = B.A` | `A + B = B + A` |
| Distributive | `A.(B + C) = A.B + A.C` | `A + B.C = (A + B).(A + C)` |
| Absorption | `A.(A + B) = A` | `A + A.B = A` |
| Double complement | `(A')' = A` | — |

#### Showing Boolean-law working
An exam answer can show valid working by applying laws such as:

+ **De Morgan's laws**
+ **Idempotent law**
+ **Distributive law**
+ **Absorption law**

So when showing working, write the law name if possible.

---

### De Morgan's laws

Sources: [9618/32 · May/June 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=9); [9618/33 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=10).

#### Law 1
```text
(A.B)' = A' + B'
```

Meaning:

> NOT(A AND B) = NOT A OR NOT B

#### Law 2
```text
(A + B)' = A'.B'
```

Meaning:

> NOT(A OR B) = NOT A AND NOT B

#### Exam method
When applying De Morgan:

1. change AND ↔ OR
2. complement each term
3. remove the outer NOT

#### Common mistake
| Wrong | Why wrong |
| --- | --- |
| `(A + B)' = A' + B'` | forgot to change OR to AND |
| `(A.B)' = A'.B` | forgot to complement every term |
| `(A + B.C)' = A'.B' + C'` | must treat grouped expression carefully |

#### Example
Simplify:

```text
(A + B)' . B
```

Step:

```text
(A + B)' . B
= A'.B'.B       De Morgan
= A'.0          Complement
= 0             Null
```

---

## Truth Tables

Sources: [9618/32 · May/June 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=8); [9618/32 · October/November 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=11); [9618/31 · October/November 2023 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=5); [9618/32 · May/June 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=7); [9618/31 · May/June 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=9).

### Truth table method

For Paper 3, when a circuit or expression is given, do not jump straight to the answer. Make working columns.

Example expression:

```text
Z = (A + B).C'
```

Truth table:

| A | B | C | A + B | C' | Z |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 |

#### Answer-writing advice
Useful working can include:

+ intermediate working columns
+ first half of output rows
+ second half of output rows
+ correct final output

So always show working columns.

---

### Sum-of-products

Sources: [9618/32 · October/November 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=8); [9618/31 · May/June 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=10); [9618/33 · May/June 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=7); [9618/31 · October/November 2024 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=8); [9618/32 · May/June 2024 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=7).

A **sum-of-products** expression is made by OR-ing together product terms.

#### Method
1. Find rows where output = 1
2. For each row, write one AND term
3. If input is 1, write normal variable
4. If input is 0, write complemented variable
5. OR all terms together

#### Example
| A | B | C | Z |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 |

Rows with `Z = 1`:

```text
001, 011, 101, 111
```

Expression:

```text
Z = A'.B'.C + A'.B.C + A.B'.C + A.B.C
```

This simplifies to:

```text
Z = C
```

#### Common mistake
| Mistake | Correction |
| --- | --- |
| using rows where output = 0 | sum-of-products uses rows where output = 1 |
| forgetting complements | 0 means complemented variable |
| missing one minterm | check every row with output 1 |
| writing `A+B+C` for a row | each row gives an AND term, not OR |

---

## Half Adders and Full Adders

Sources: [9618/31 · May/June 2021 · Q7](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s21_ms_31.pdf#page=8); [9618/32 · May/June 2022 · Q6](https://bestexamhelp.com/exam/cambridge-international-a-level/computer-science-9618/2022/9618_s22_ms_32.pdf#page=7). The older questions assess the full- and half-adder outputs.

### Half adder

A half adder adds two one-bit inputs.

Inputs:

+ `A`
+ `B`

Outputs:

+ `S` = Sum
+ `C` = Carry

#### Truth table
| A | B | Sum S | Carry C |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

#### Expressions
```text
S = A XOR B
C = A.B
```

#### Exam phrase
> A half adder adds two binary bits and produces a sum bit and a carry bit.
>

---

### Full adder

A full adder adds three one-bit inputs:

+ `A`
+ `B`
+ `Cin`

Outputs:

+ `S`
+ `Cout`

#### Truth table
| A | B | Cin | Sum S | Carry Cout |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

#### Expressions
```text
S = A XOR B XOR Cin
Cout = A.B + A.Cin + B.Cin
```

#### Exam phrase
> A full adder adds two input bits and an incoming carry, producing a sum output and an outgoing carry.
>

---

## Flip-Flops

Sources: [9618/32 · October/November 2022 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w22_ms_32.pdf#page=10); [9618/32 · October/November 2022 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w22_ms_32.pdf#page=11). The SR circuit and one-bit storage purpose are assessed here; the JK operation below is supplementary syllabus explanation.

### What is a flip-flop?

A flip-flop is a logic circuit that can store one bit of data.

#### Exam-style answer
> A flip-flop is a bistable circuit that can store one bit. Its output remains in the same state until the input causes it to change.
>

#### Required ideas / marking points
+ **bistable**
+ **stores one bit**
+ **data storage element**
+ **state**
+ **output retained**

The upper diagram shows a NOR SR latch. Read it from left to right. `R` enters the upper gate producing `Q`, and `S` enters the lower gate producing `Q'`. Each output feeds the other gate. The lower diagram shows an edge-triggered JK flip-flop. Use the representation requested in the question and label every input, clock signal and output.

![A cross-coupled NOR SR latch and a standard edge-triggered JK flip-flop symbol](../assets/flip-flop-circuits.svg)

---

### SR flip-flop

SR means:

+ `S` = Set
+ `R` = Reset

#### Deriving the SR truth table from the circuit

For the NOR latch shown above:

```text
Q(next)  = NOT(R OR Q')
Q'(next) = NOT(S OR Q)
```

Trace one input pair at a time:

- `S=0, R=0`: neither input forces a change, so the cross-coupled feedback retains the previous `Q`.
- `S=1, R=0`: the lower NOR output `Q'` becomes `0`, allowing the upper NOR output `Q` to become `1`.
- `S=0, R=1`: the upper NOR output `Q` becomes `0`, allowing `Q'` to become `1`.
- `S=1, R=1`: both NOR outputs are forced to `0`; when both inputs return to `0`, the final stored state is not predictable, so this input is invalid.

#### Basic SR truth table
| S | R | Q next | Meaning |
| --- | --- | --- | --- |
| 0 | 0 | Q | no change |
| 0 | 1 | 0 | reset |
| 1 | 0 | 1 | set |
| 1 | 1 | invalid / not allowed | undefined |

#### Key point
SR flip-flop can store a bit because when `S = 0` and `R = 0`, the output stays the same.

---

### JK flip-flop

Supplementary source: [TI JK flip-flop function table](https://www.ti.com/lit/ds/symlink/sn74f112.pdf#page=1). The clocked operation assumes the asynchronous preset/clear inputs are inactive.

JK flip-flop solves the invalid state problem of SR.

The block symbol shows `J`, `K`, the active clock edge and complementary outputs `Q` and `Q'`. The stored value changes only at the active clock edge. Internal feedback uses the current outputs so that `J=1, K=1` toggles the state instead of producing the invalid SR input combination.

#### JK truth table
| J | K | Q next | Meaning |
| --- | --- | --- | --- |
| 0 | 0 | Q | no change |
| 0 | 1 | 0 | reset |
| 1 | 0 | 1 | set |
| 1 | 1 | Q' | toggle |

#### Exam phrase
> A JK flip-flop has no invalid state; when both inputs are 1, the output toggles.
>

---

## Karnaugh Maps

Sources: [9618/33 · May/June 2025 · Q3(b)(i), 3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=8); [9618/33 · May/June 2025 · Q3(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=9); [9618/31 · May/June 2025 · Q5(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=10); [9618/31 · May/June 2025 · Q5(b)(ii), 5(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=11); [9618/32 · October/November 2024 · Q6(b), 6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=8); [9618/32 · October/November 2024 · Q6(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=9); [9618/31 · October/November 2024 · Q7(b), 7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=9); [9618/31 · October/November 2024 · Q7(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=10); [9618/32 · October/November 2025 · Q6(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=11); [9618/32 · October/November 2025 · Q6(b)(ii), 6(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=12); [9618/33 · October/November 2025 · Q6(a)(i), 6(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=9).

### What is a K-map?

A Karnaugh map is a visual method for simplifying Boolean expressions.

#### Exam-style answer
> A Karnaugh map represents a truth table in a grid so adjacent 1s can be grouped to produce a simplified Boolean expression.
>

#### Benefit
+ Adjacent cells make it easier to spot terms that differ in only one variable.
+ Grouping several cells at once can replace multiple algebraic steps, reducing the risk of a transcription error.

---

### K-map order

For two variables:

| A\B | 0 | 1 |
| --- | --- | --- |
| 0 |  |  |
| 1 |  |  |

For three variables:

| A\BC | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 0 |  |  |  |  |
| 1 |  |  |  |  |

For four variables:

| AB\CD | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 00 |  |  |  |  |
| 01 |  |  |  |  |
| 11 |  |  |  |  |
| 10 |  |  |  |  |

#### Important
K-map order is **Gray code**:

```text
00, 01, 11, 10
```

Not:

```text
00, 01, 10, 11
```

---

### Grouping rules

| Rule | Explanation |
| --- | --- |
| group only 1s | for sum-of-products simplification |
| each group is a rectangle | its width and height must each be a power of two, including groups that wrap across the edges |
| group size must be powers of 2 | 1, 2, 4, 8, 16 |
| make groups as large as possible | larger group = simpler term |
| groups can overlap | allowed if it simplifies |
| wrap-around is allowed | left/right and top/bottom edges are adjacent |
| no groups of 3, 5, 6 | not powers of 2 |

#### Common mistake
| Mistake | Correction |
| --- | --- |
| grouping three 1s | group 2 or 4, not 3 |
| not using wrap-around | edge cells can be adjacent |
| using normal binary order | use Gray code |
| leaving an isolated 1 when it can join a group | make largest possible groups |
| including 0s in a group | only group 1s for SOP |

---

### Reading a group

When reading a group:

+ keep variables that stay the same
+ remove variables that change

Example:

| A\BC | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 | 0 |

The four 1s are in columns `01` and `11`.

+ A changes → remove A
+ B changes from 0 to 1 → remove B
+ C stays 1 → keep C

So:

```text
Z = C
```

---

## Key exam terms

### RISC / CISC
+ **Reduced Instruction Set Computer**
+ **Complex Instruction Set Computer**
+ **few instructions**
+ **simple instructions**
+ **fixed length / fixed format**
+ **one execution-stage cycle for a simple operation in this model**
+ **general-purpose registers**
+ **pipelining**
+ **hard-wired control unit**
+ **variable length instructions**
+ **several clock cycles**

### Interrupts
+ **interrupt detected**
+ **fetch-execute cycle**
+ **temporarily stopped**
+ **register status saved**
+ **program counter saved**
+ **stack**
+ **Interrupt Service Routine / ISR**
+ **registers restored**
+ **pipeline flushed / discarded instructions**

### Parallel processing
+ **SISD**
+ **SIMD**
+ **MISD**
+ **MIMD**
+ **single / multiple instruction stream**
+ **single / multiple data stream**
+ **many processors**
+ **asynchronously / independently**
+ **simultaneously**
+ **coordinated computations**
+ **message interface**

### Virtual machines
+ **software emulation**
+ **host**
+ **guest**
+ **hypervisor**
+ **isolation**
+ **portability**
+ **resource sharing**
+ **performance overhead**
+ **single point of failure**

### Boolean / K-map
+ **truth table**
+ **intermediate columns**
+ **sum-of-products**
+ **minterm**
+ **De Morgan's laws**
+ **Idempotent law**
+ **Distributive law**
+ **Absorption law**
+ **Karnaugh map / K-map**
+ **Gray code**
+ **group adjacent 1s**
+ **powers of two**
+ **wrap-around**
+ **simplified expression**

### Flip-flops and adders
+ **half adder**
+ **full adder**
+ **sum**
+ **carry**
+ **carry in / carry out**
+ **SR flip-flop**
+ **JK flip-flop**
+ **bistable**
+ **stores one bit**
+ **toggle**

---

## Topic-Specific Common Confusions

| Mistake | Why it is weak | Correct version |
| --- | --- | --- |
| RISC = fast, CISC = slow | too vague and too absolute | compare instruction set, length, cycles, pipelining |
| forgetting fixed length for RISC | important architectural detail omitted | RISC often uses fixed-length instructions |
| saying SIMD has many instructions | wrong acronym | SIMD = one instruction, multiple data |
| confusing MIMD and SIMD | does not distinguish the architectures | MIMD = multiple instructions and multiple data |
| saying VM is another physical computer | concept wrong | VM is software emulation running on host |
| only saying VM saves money | insufficient | explain reduced hardware / multiple guests on one host |
| using binary order in K-map | wrong map placement | use Gray code: 00, 01, 11, 10 |
| grouping 3 cells in K-map | invalid group size | groups must be 1, 2, 4, 8... |
| forgetting complements in SOP | wrong expression | 0 = complemented variable, 1 = normal variable |
| applying De Morgan incompletely | common loss | change AND/OR and complement every term |
| saying flip-flop stores many bits | wrong | one flip-flop stores one bit |
| treating half adder as full adder | missing Cin | half adder has no carry-in |

---

## Scenario Answer Bank

### Scenario 1: A CPU designer chooses RISC for a new embedded processor.
#### Answer template
> RISC is suitable because it uses fewer and simpler instructions. Fixed-length instructions simplify decoding. A simple ALU operation can use a single execution-stage cycle in this design, even if its total latency spans several stages. This can improve instruction throughput and reduce hardware complexity.
>

### Scenario 2: A graphics program applies the same filter to many pixels.
#### Answer template
> SIMD is suitable because the same instruction can be applied to multiple data items at the same time. Each pixel is a separate data item, so the operation can be parallelised.
>

### Scenario 3: A cloud provider hosts many servers on one physical machine.
#### Answer template
> Virtual machines are suitable because several guest operating systems can run on one host machine. This reduces hardware cost, allows resources to be shared, and provides isolation between servers.
>

### Scenario 4: A student is asked why a VM may be slower than a physical machine.
#### Answer template
> A VM may be slower because the hypervisor adds overhead and the VM shares CPU, memory and storage with other VMs on the same host.
>

### Scenario 5: A truth table has many output 1s.
#### Answer template
> A K-map can be used to group adjacent 1s and produce a simplified Boolean expression. This is faster and less error-prone than simplifying a long sum-of-products expression manually.
>

### Scenario 6: A circuit must store one binary digit.
#### Answer template
> A flip-flop can be used because it is a bistable circuit that stores one bit. Its output remains in the same state until the inputs cause it to change.
>

### Scenario 7: An interrupt occurs during pipelining.
#### Answer template
> Interrupt handling is more complex because several instructions may already be in different pipeline stages. Some instructions may need to be discarded, the current state saved, the ISR executed, and the processor restarted from the correct instruction.
>

---

## Mermaid Process Diagrams

### Interrupt handling process

```mermaid
flowchart TD
A[Interrupt detected] --> B[Finish / pause current instruction]
B --> C[Save PC and register status]
C --> D[Run Interrupt Service Routine]
D --> E[Restore saved state]
E --> F[Continue original program]
```

### Hosted (type-2) VM example

This diagram shows one possible VM arrangement: a hosted, or type-2, hypervisor runs above a host operating system. It is not the only VM structure; a type-1 hypervisor can run directly on the physical hardware.

```mermaid
flowchart TD
A[Physical Hardware<br/>CPU RAM Storage] --> B[Host Operating System]
B --> C[Hosted / type-2 hypervisor]
C --> D[Guest VM 1<br/>OS + Apps]
C --> E[Guest VM 2<br/>OS + Apps]
C --> F[Guest VM 3<br/>OS + Apps]
```

### K-map simplification process

```mermaid
flowchart LR
A[Truth table] --> B[Place output 1s in K-map]
B --> C[Group adjacent 1s]
C --> D[Use powers of 2 groups]
D --> E[Remove changing variables]
E --> F[Write simplified expression]
```

---

## Flip-Flop Circuit Construction Drill

To construct a clocked JK circuit, use two gated SR storage stages so that a change at the final output cannot repeatedly feed through the same open stage. The partial connection plan uses NOR storage gates. Use the behaviour below to infer each missing input (`?`). A bar in an identifier means the complementary output. The input values are held stable through the high-clock phase and the falling transition.

| Stage | Gate output | Gate and its inputs |
|---|---|---|
| Master input | `SM` | AND of `J`, `Clock`, `?` |
| Master input | `RM` | AND of `K`, `Clock`, `?` |
| Master storage | `M` | NOR of `RM`, `?` |
| Master storage | `Mbar` | NOR of `SM`, `?` |
| Clock | `LowClock` | NOT of `Clock` |
| Slave input | `SS` | AND of `?`, `LowClock` |
| Slave input | `RS` | AND of `?`, `LowClock` |
| Slave storage | `Q` | NOR of `RS`, `Qbar` |
| Slave storage | `Qbar` | NOR of `SS`, `Q` |

In this master–slave circuit SM and SS set their respective latches. RM and RS reset them. When the clock is high, the slave holds Q while the master responds to J, K and that held state. When the clock falls, the master holds its result and the slave copies it to Q. For J=K=1, the held Q selects set or reset in the master, so the next output is the opposite state. Separating the phases prevents repeated toggling during one clock pulse. In a real circuit, propagation delays and input timing requirements must also be satisfied.

1. Supply the missing master storage inputs in a drawing of the two cross-coupled NOR gates, labelling `SM`, `RM`, `M` and `Mbar`. **[3]**
2. Complete the missing AND gate inputs in your drawing and extend it to the full circuit. Label the four input-gating AND gates, the inverted clock and the slave feedback pair. **[4]**
3. Starting with Q=0, trace the next Q values for J,K pairs 1,0; 0,0; 1,1; 0,1 at successive falling clock edges. **[3]**
4. Explain why the circuit stores one bit and why J=K=1 does not produce the invalid simultaneous-set/reset state of a NOR SR latch. **[2]**

**Total: 12 marks**

### Flip-Flop Circuit Construction Drill Answers

1. Two NOR gates **[1]**; each output feeds the other gate's second input **[1]**; `RM` enters the gate producing M and `SM` enters the gate producing Mbar, with all four labels correct **[1]**.
2. Master gates have `J AND Clock AND Qbar` and `K AND Clock AND Q` **[1]**; inverted clock drives both slave input gates **[1]**; slave inputs are gated M and Mbar **[1]**; slave NOR pair is cross-coupled, outputs are labelled, and its Q/Qbar feed the correct master gates **[1]**. Specifically, `SM = J AND Clock AND Qbar`, `RM = K AND Clock AND Q`, `SS = M AND LowClock` and `RS = Mbar AND LowClock`.
3. After set: 1 **[1]**; after hold: 1 **[1]**; after toggle and reset: 0, 0 **[1]**.
4. Feedback preserves either of two stable states while input gates are disabled **[1]**. Complementary Q/Qbar allow only one of the master set/reset inputs to be active when J=K=1, so the next stored state is the complement **[1]**.

## Processor and Logic Construction Drill

1. Explain why a RISC processor's small set of simple, fixed-format instructions and large register set support pipelining. Include one effect of a branch or interrupt. **[5]**
2. Complete truth tables for (a) a half adder and (b) a full adder. Then produce the complete truth table for `F = (A AND B) OR C`. **[6]**

**Total: 11 marks**

### Processor and Logic Construction Drill Answers

1. Simple/fixed-format instructions have more predictable decode and execution stages **[1]**; different instructions can occupy fetch, decode and execute stages at the same time **[1]**; this increases instruction throughput after the pipeline fills **[1]**; many registers reduce slower memory accesses and hold operands/intermediate results **[1]**; a taken branch or interrupt may require in-flight instructions to be discarded/flushed and the pipeline restarted from the correct address **[1]**. **[5]**
2. Half adder rows `A B | Sum Carry`: `00|00`, `01|10`, `10|10`, `11|01` **[2]**. Full adder rows `A B Cin | Sum Cout`: `000|00`, `001|10`, `010|10`, `011|01`, `100|10`, `101|01`, `110|01`, `111|11` **[2]**. For `F = (A AND B) OR C`, rows `ABC=000,001,010,011,100,101,110,111` give `F=0,1,0,1,0,1,1,1` **[2]**. **[6]**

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

1. State two features of a RISC processor. `[2]`
2. Give one difference between RISC and CISC. `[1]`
3. A full adder receives `A=1`, `B=1`, `CarryIn=0`. State `Sum` and `CarryOut`. `[2]`
4. A JK flip-flop currently stores `0`. State its next value when `J=1` and `K=0`. `[1]`
5. State one benefit of a virtual machine. `[1]`
6. A three-input AND gate receives `1, 1, 0`. State its output. `[1]`
7. Write De Morgan's law for `(A + B)'`. `[1]`
8. In a K-map, why is the order `00, 01, 11, 10` used? `[1]`

## Quick Check Answers

1. Any two: few/simple instructions; fixed length instructions; a one-cycle execution stage for simple operations in this model; many registers; easier pipelining.
2. RISC has fewer/simple instructions, while CISC has more/complex instructions.
3. `Sum = 0`; `CarryOut = 1`.
4. `1` / set.
5. Isolation / cost saving / portability / allows different OS / safer testing.
6. `0`, because every input must be `1` for a multi-input AND gate to output `1`.
7. `(A + B)' = A'.B'`
8. It is Gray code, so only one bit changes between adjacent cells.

---

## 20-Mark Exam Practice

**Total: 20 marks**

### Question 1: RISC, interrupts and pipelining `[5]`

(a) Compare RISC and CISC processors in three ways. `[3]`

(b) State one step that both RISC and CISC processors must perform when handling an interrupt, then state one reason interrupt handling can be more complex when pipelining is used. `[2]`

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points
(a) One mark for each paired comparison, max 3:

+ RISC uses fewer, simpler instructions, whereas CISC uses more, more complex instructions
+ RISC instructions are usually fixed length/fixed format, whereas CISC instructions may have variable lengths/formats
+ in the given model a simple RISC operation may use one execution-stage cycle, whereas a complex CISC operation may need several
+ RISC commonly uses many general-purpose registers, whereas CISC may use fewer
+ regular RISC instructions make pipelining easier, whereas varied CISC instructions make it more complex
+ RISC design places more emphasis on software/the compiler, whereas CISC places more emphasis on hardware

(b) One mark for any one shared step:

+ save the current processor state / registers / program counter
+ run the interrupt service routine
+ restore the saved state
+ resume from a precise instruction boundary without skipping or repeating an instruction

One mark for a pipelining issue:

+ several instructions may already be in the pipeline when the interrupt is detected / instructions may need to be discarded / pipeline flushed / processor restarts at the correct next instruction after the ISR `[1]`

---

### Question 2: Parallel architectures and massively parallel systems `[4]`

(a) Complete the table to compare the instruction and data streams used by each architecture. Write `single` or `multiple` in every empty cell. `[2]`

| Architecture | Instruction streams | Data streams |
| --- | --- | --- |
| SISD |  |  |
| SIMD |  |  |
| MISD |  |  |
| MIMD |  |  |

(b) A weather model divides a large simulation into many smaller grid calculations. These calculations run at the same time on a connected system.

Explain two features that make this a massively parallel system. `[2]`

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points

(a) Suggested allocation: one mark for any two completely correct rows and two marks for all four completely correct rows. `[2]`

| Architecture | Instruction streams | Data streams |
| --- | --- | --- |
| SISD | single | single |
| SIMD | single | multiple |
| MISD | multiple | single |
| MIMD | multiple | multiple |

(b) One mark for each explained feature, max 2:

+ a large number of processors / separate computers are connected `[1]`
+ processors perform the smaller grid calculations simultaneously `[1]`
+ the work is divided into coordinated sub-problems / processors communicate results using messages `[1]`

---

### Question 3: Virtual machines `[2]`

A school wants students to test different operating systems without changing the computers in the classroom.

Explain one benefit and one limitation of using virtual machines. `[2]`

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points
Benefit, max 1:

+ different operating systems can run on one host machine
+ isolated from the host / other VMs
+ safer testing environment
+ VM can be restored from snapshot / backup
+ reduces need for extra physical machines

Limitation, max 1:

+ performance overhead due to hypervisor
+ VMs share CPU/RAM/storage resources
+ if host fails, VMs are affected
+ extra management complexity
+ security risk if poorly configured

---

### Question 4: Flip-flops and Boolean algebra `[5]`

(a) Draw an SR latch using two cross-coupled NOR gates. Label `S`, `R`, `Q` and `Q'`. `[1]`

(b) Complete the `Q next` column for a NOR-gate SR latch for inputs `00`, `01`, `10` and `11`, in `S,R` order. `[1]`

(c) Draw the standard block symbol for an edge-triggered JK flip-flop. Label `J`, `K`, the clock input, `Q` and `Q'`. `[1]`

(d) A JK flip-flop currently stores `Q=0`. State its next value and the operation performed when `J=1, K=1` at the active clock edge. `[1]`

(e) Simplify `(A + B)'.B + A.B`. `[1]`

<span id="question-4-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 4 Indicative Marking Points

**(a) and (c) reference diagrams**

![Reference SR latch circuit and JK flip-flop block symbol](../assets/flip-flop-circuits.svg)

**(a)** Two recognisable NOR gates with each output fed back to one input of the other; external inputs and complementary outputs correctly labelled. `[1]`

**(b)** `Q`, `0`, `1`, `invalid / undefined`, in `00`, `01`, `10`, `11` order. All four required. `[1]`

**(c)** A labelled JK block with `J` and `K` inputs, a clock/edge input and complementary `Q`, `Q'` outputs. `[1]`

**(d)** `Q next = 1`; the stored value toggles. Both required. `[1]`

**(e)** `(A + B)'.B + A.B = A'.B'.B + A.B = A.B`. `[1]`

---

### Question 5: K-map construction and simplification `[4]`

A logic function has output 1 for:

```text
A B C
0 0 0
0 1 0
1 0 0
1 1 0
```

(a) Copy and complete this K-map by entering all eight output values. Use Gray-code column order. `[1]`

| A\BC | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 0 |  |  |  |  |
| 1 |  |  |  |  |

(b) Draw one group containing all the `1` cells. Explain one advantage of using the map to simplify this function compared with manipulating its sum of products by hand. `[2]`

(c) Use the group to write the simplified Boolean expression for `Z`. `[1]`

<span id="question-5-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 5 Indicative Marking Points

(a) All eight values must be correct. `[1]`

| A\BC | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 0 | **1 ①** | 0 | 0 | **1 ①** |
| 1 | **1 ①** | 0 | 0 | **1 ①** |

(b) Enclose the four cells marked `①` in one group across columns `00` and `10`, which differ only in `B`. `[1]` The rectangle shows which inputs change across all four terms at once, so you can drop those variables without several separate algebraic steps. `[1]` **[2]** For the second mark, explain a benefit of the method. Simply stating that the final circuit uses fewer gates is insufficient.

(c) `Z = NOT C` because `A` and `B` vary while `C` stays at zero. `[1]`

---

## Final Revision Checklist

- [ ] I can compare RISC/CISC, architectures and processor systems.
- [ ] I can explain parallel processing and virtual machines.
- [ ] I can apply Boolean laws, De Morgan and Karnaugh maps.
- [ ] I can explain adders, flip-flops and construct logic circuits.
- [ ] I can complete and self-mark both chapter practices.
