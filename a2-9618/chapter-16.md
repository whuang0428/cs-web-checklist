# A2 9618 Chapter 16: System Software

<div class="chapter-meta"><strong>A2 9618 · Paper 3</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: operating-system scheduling and memory; translation software; BNF, syntax diagrams and RPN.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


<span id="_3-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to schedule processes, manage memory, handle interrupts and translate languages.

### Schedule processes

<span lang="zh-CN">根据进程状态、优先级和调度规则跟踪执行顺序。</span>

- A process control block stores the state and management data for a process.
- Processes move between ready, running and blocked states as resources become available.
- FCFS, round robin, SJF and SRT select work using different fairness and response-time rules.

**Exam cue:** Apply the named scheduling algorithm one decision at a time.

### Manage memory

<span lang="zh-CN">说明逻辑地址怎样映射到内存，以及页面不足时发生什么。</span>

- Paging divides memory into fixed-size pages and page frames.
- Virtual memory moves pages between RAM and secondary storage using a replacement policy.
- Segmentation uses variable logical units, while excessive paging can cause disk thrashing.

**Exam cue:** Distinguish the memory structure from the movement of data.

### Handle interrupts

<span lang="zh-CN">完整过程包括检测、保存、服务和恢复。</span>

- The processor detects an interrupt and pauses the current process at a safe point.
- Register values and process state are saved before the ISR runs.
- The saved context is restored so the interrupted process can continue.

**Exam cue:** Keep the steps in order and identify where state is stored.

### Parse and translate code

<span lang="zh-CN">区分词法、语法、代码生成和表达式求值阶段。</span>

- Lexical analysis groups source characters into tokens and records identifiers.
- Syntax analysis checks tokens against grammar expressed using BNF or syntax diagrams.
- Code generation and optimisation produce target code, while RPN can be evaluated with a stack.

**Exam cue:** Name the phase and describe its input, check and output.

---

## 16.1 Purposes of an Operating System

### What the OS does

Sources: [9618/31 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=9); [9618/32 · October/November 2024 · Q9(b)(i), 9(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=11); [9618/33 · May/June 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=10); [9618/33 · October/November 2025 · Q5(a), 5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=8); [9618/31 · May/June 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=12).

#### Exam-style answer
> An operating system manages the computer system resources, provides a user interface, hides the complexity of the hardware, and provides a platform for programs to run.
>

#### Required ideas / marking points
+ **manages resources**
+ **user interface**
+ **hides hardware complexity**
+ **process management**
+ **memory management**
+ **file management**
+ **hardware / I/O management**
+ **security management**

#### Chinese explanation
OS <span lang="zh-CN">可以理解为用户</span>、<span lang="zh-CN">应用程序和硬件之间的</span>“<span lang="zh-CN">中间层</span>”。<span lang="zh-CN">用户不需要知道</span> CPU register、memory address、device driver <span lang="zh-CN">怎么工作</span>，<span lang="zh-CN">也可以通过</span> GUI / CLI <span lang="zh-CN">使用电脑</span>。

---

### How the user interface hides hardware complexity

Sources: [9618/31 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=9); [9618/31 · October/November 2023 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=6).

| User action | Hidden complexity |
| --- | --- |
| clicking an icon | no need to type machine-level commands |
| opening a file | no need to know disk sector / physical address |
| printing a document | no need to control printer hardware directly |
| using a GUI | no need to understand memory locations, buses or CPU instructions |

#### Exam-style answer
> The user interface hides the complexities of the hardware by allowing the user to perform tasks using commands, menus, icons or windows instead of directly controlling memory locations, buses, devices or processor instructions.
>

#### Common weak answer
> The OS makes the computer easier to use.
>

This is true but too vague. Say **what is hidden** and **how the user interacts instead**.

---

## Process Management

### Process

Sources: [9618/32 · October/November 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10).

#### Definition
> A process is a program that is currently being executed.
>

A process is not just the program file. It includes:

+ program code
+ current state
+ values in registers
+ memory location
+ program counter
+ process priority
+ data in the Process Control Block / PCB

---

### Process states

Sources: [9618/32 · October/November 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10); [9618/31 · October/November 2023 · Q7(b), 7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=6); [9618/32 · May/June 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=6).

| State | Meaning | Example |
| --- | --- | --- |
| Running | currently using the CPU | a process is executing instructions |
| Ready | able to run but waiting for CPU time | waiting in ready queue |
| Blocked | cannot continue until an event happens | waiting for input / file read / printer / network response |

#### Exam-style phrasing
+ **running process has access to the CPU**
+ **ready process is waiting to be allocated CPU time**
+ **blocked process is waiting for an event / I/O operation**
+ **scheduler decides which process runs next**

---

### State transition diagram

```mermaid
stateDiagram-v2
    [*] --> Ready: process created
    Ready --> Running: scheduler allocates CPU
    Running --> Ready: time slice expires / pre-empted
    Running --> Blocked: waits for I/O / event
    Blocked --> Ready: event complete
    Running --> [*]: process terminates
```

#### Exam warning
Blocked <span lang="zh-CN">通常不是</span>“<span lang="zh-CN">坏了</span>”，<span lang="zh-CN">而是</span> **waiting for an event**。<span lang="zh-CN">比如正在等用户输入</span>、<span lang="zh-CN">文件读取</span>、<span lang="zh-CN">网络响应</span>。

---

## Scheduling

### Why scheduling is needed

Sources: [9618/33 · May/June 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=10); [9618/32 · October/November 2024 · Q9(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=11); [9618/33 · October/November 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=8).

#### Exam-style answer
> Scheduling is needed because several processes may be ready to use the CPU, but a single core with one hardware thread executes only one process at a time. The scheduler decides which process is allocated CPU time next.
>

#### Benefits
+ improves CPU utilisation
+ reduces waiting time
+ gives fair access to CPU
+ supports multi-tasking
+ improves response time for interactive systems

Scheduling maximises resource use by allocating the CPU to another ready process when the running process blocks for I/O. The CPU therefore does useful work instead of waiting for a slower device; queues and process states also let the OS coordinate memory and I/O access among competing processes.

---

### First Come First Served / FCFS

Sources: [9618/31 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8); [9618/32 · October/November 2022 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w22_ms_32.pdf#page=13). The 2025 question identifies FCFS by name; the older question supplies its operation and benefit.

#### How it works
> Processes are executed in the order they arrive in the ready queue.
>

| Benefit | Drawback |
| --- | --- |
| simple to implement | short jobs may wait behind long jobs |
| fair by arrival order | poor response time if first process is long |
| low overhead | not suitable for highly interactive systems |

#### Exam-style phrasing
> Processes are queued as they arrive and are executed in that order.
>

---

### Round Robin

Sources: [9618/33 · May/June 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=11); [9618/31 · October/November 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=6); [9618/31 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8).

#### How it works
> Each process is given a fixed time slice. When the time slice expires, the process is pre-empted and moved to the back of the ready queue if it has not finished.
>

```mermaid
flowchart LR
A[Ready queue] --> B[Process gets time slice]
B --> C{Finished?}
C -->|Yes| D[Terminate]
C -->|No| E[Pre-empted]
E --> F[Move to back of queue]
F --> A
```

| Benefit | Drawback |
| --- | --- |
| fair access to CPU | too small time slice causes many context switches |
| good for time-sharing systems | too large time slice behaves like FCFS |
| avoids one process holding CPU forever | overhead from switching processes |

#### Common mistake
> Round robin means all processes run at the same time.
>

Wrong. On a single core with one hardware thread, only one process executes at a time. Round robin just switches quickly between them.

---

### Shortest Job First / SJF

Sources: [9618/32 · May/June 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=6); [9618/31 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8). Non-pre-emptive; do not merge this with shortest remaining time.

#### How it works
> The ready process with the shortest estimated CPU burst is selected. Shortest Job First is non-pre-emptive: once started, it continues until it completes or waits for I/O. New shorter jobs do not by themselves pre-empt it; repeated selection of short jobs can starve long jobs.
>

| Benefit | Drawback |
| --- | --- |
| short jobs finish quickly | long jobs may starve |
| can reduce average waiting time | needs estimated burst time |
| efficient for batch systems | not always fair |

---

### Shortest Remaining Time / SRT

Sources: [9618/31 · May/June 2025 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=12); [9618/31 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8).

#### How it works
> The process with the shortest remaining burst time is executed first. It is pre-emptive, so a running process can be replaced if a new process with a shorter remaining time arrives.
>

#### Exam-style phrasing
+ **pre-emptive scheduling**
+ **shortest burst time / shortest remaining time**
+ **current process may be replaced**
+ **waiting time is minimised**
+ **longer jobs can suffer starvation**

---

## Interrupt Handling

Sources: [9618/31 · May/June 2024 · Q11(b), 11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=14); [9618/32 · October/November 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=11); [9618/32 · October/November 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10); [9618/31 · October/November 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=6).

### What is an interrupt?

#### Definition
> An interrupt is a signal sent to the processor that requires immediate attention and may cause the current process to be temporarily stopped.
>

#### Common sources
+ I/O completed
+ keyboard input
+ hardware error
+ timer interrupt
+ software error
+ higher priority process needs CPU

---

### Interrupt handling process

```mermaid
flowchart TD
A[Interrupt occurs] --> B[CPU detects interrupt]
B --> C[Current process is temporarily stopped]
C --> D[Registers / process status stored]
D --> E[Kernel runs Interrupt Service Routine / ISR]
E --> F[Interrupt is serviced]
F --> G[Registers / process status restored]
G --> H[Process continues or scheduler chooses next process]
```

#### Exam-style answer
> When an interrupt is detected, the current process is temporarily stopped and the contents of registers / process status are stored. The kernel runs the interrupt service routine. After the interrupt is serviced, the saved register values / process status can be restored.
>

#### Interrupts as part of low-level scheduling

1. A timer or I/O device raises an interrupt while a process is running.
2. The kernel checks interrupt priority, uses the interrupt vector/dispatch table to locate the ISR, saves the current process context and runs the appropriate routine.
3. The ISR records the event: for example, a completed I/O operation can move a process from **Blocked** to **Ready**, while a timer expiry can move the running process to **Ready**.
4. The kernel invokes the low-level scheduler to select one process from the ready queue.
5. The dispatcher restores that process's context and changes it to **Running**.

The ISR handles the cause of the interrupt; the scheduler makes the separate allocation decision. Together they allow pre-emption, rapid response to completed I/O and high CPU utilisation.

#### Common mistake
| Mistake | Correction |
| --- | --- |
| "interrupt deletes the program" | it usually pauses the current process |
| "CPU ignores current work" | current state must be stored first |
| "ISR is the same as scheduler" | ISR services interrupt; scheduler may then choose next process |

---

## Memory Management

### Virtual memory

Sources: [9618/32 · October/November 2023 · Q5(a), 5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=4); [9618/31 · October/November 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=11).

#### Definition
> Virtual memory uses secondary storage as an extension of main memory so that programs can run even when there is not enough RAM to hold all required pages at once.
>

#### Why it is used
+ RAM is running low
+ many processes are running
+ a program is too large to fit fully into RAM
+ not all parts of a program are needed at the same time

#### Exam-style answer
> Virtual memory is used when RAM is running low. Pages that are not immediately needed can be moved from RAM to secondary storage, allowing other pages / processes to use main memory.
>

---

### Paging

Sources: [9618/31 · October/November 2022 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w22_ms_31.pdf#page=10). Older question supplies the fixed-size versus variable-size distinction. Page-table mechanics below are supplementary explanation.

#### Key idea
> Paging divides a process into fixed-size pages and divides memory into fixed-size page frames. Pages can be loaded into any available frame.
>

| Term | Meaning |
| --- | --- |
| Page | fixed-size block of a process / virtual memory |
| Frame | fixed-size block of physical RAM |
| Page table | maps pages to frames |
| Page fault | occurs when a required page is not currently in RAM |

#### Paging process
```mermaid
flowchart TD
A[Process divided into pages] --> B[RAM divided into page frames]
B --> C[Required page loaded into available frame]
C --> D[Page table records page-frame mapping]
D --> E{Required page in RAM?}
E -->|Yes| F[Continue execution]
E -->|No| G[Page fault]
G --> H[Load required page from secondary storage]
H --> I[May replace another page]
I --> D
```

---

### Page replacement

Sources: [9618/32 · October/November 2023 · Q5(a), 5(b) MS](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=4) ([QP](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_qp_32.pdf#page=4)); [9618/31 · October/November 2024 · Q8(b) MS](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=11) ([QP](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_qp_31.pdf#page=8)). Related questions assess why virtual memory is needed and how pages are swapped when RAM fills. FIFO and least-recently-used page selection are not assessed in these parts.

#### Why replacement is needed
If RAM is full and a required page is not in RAM, the OS must remove / replace a page to make room.

#### Simple exam-style answer
> A page that is not currently needed is moved from RAM to secondary storage. The required page is then loaded into the freed page frame.
>

#### Possible replacement methods
| Method | Simple idea |
| --- | --- |
| FIFO | replace the page that has been in memory the longest |
| least recently used idea | replace a page that has not been used recently |

Do not over-learn advanced algorithms unless your course specifically requires them.

---

### Segmentation

Sources: [9618/31 · October/November 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=10).

#### Key idea
> Segmentation divides a program into variable-sized logical sections called segments.
>

Examples of segments:

+ code segment
+ data segment
+ stack segment
+ procedure / function segment
+ module segment

#### Exam-style answer
> Segmentation divides the logical address space into variable-sized segments. An address identifies a segment and an offset within it; the segment table maps the segment to physical memory. Segments can be loaded separately when required.
>

---

### Paging vs segmentation

Sources: [9618/31 · October/November 2022 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w22_ms_31.pdf#page=10).

| Feature | Paging | Segmentation |
| --- | --- | --- |
| Size | fixed-size blocks | variable-size blocks |
| Unit | page / frame | logical segment |
| Based on | physical memory management | program logic |
| Main benefit | easier allocation of memory frames | matches logical structure of program |
| Main issue | page faults / page replacement | external fragmentation can occur |

#### Exam phrase
> Pages are fixed-size blocks, while segments are variable-sized logical divisions of a program.
>

---

### Disk thrashing

Sources: [9618/31 · October/November 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=11); [9618/32 · October/November 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=4).

#### Definition
> Disk thrashing occurs when the system spends more time swapping pages between RAM and secondary storage than executing useful instructions.
>

#### Cause and effect
```mermaid
flowchart TD
A[RAM becomes full] --> B[More pages need swapping]
B --> C[Page faults occur frequently]
C --> D[Pages moved between RAM and secondary storage]
D --> E[High disk activity]
E --> F[More time swapping than processing]
F --> G[System performance becomes very slow]
```

#### Exam-style answer
> Disk thrashing occurs when frequent transfers between main memory and secondary storage take place. As main memory fills up, pages are repeatedly swapped in and out, so more time is spent swapping pages than processing data.
>

#### Common mistake
| Mistake | Correction |
| --- | --- |
| "disk thrashing means hard disk failure" | it means excessive swapping |
| "more virtual memory always improves performance" | too much swapping can reduce performance |
| "page fault is always bad" | occasional page faults are normal; frequent page faults cause problems |

---

## 16.2 Translation Software

### Interpreter

Sources: [9618/31 · May/June 2025 · Q6](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=11).

#### What an interpreter does
> An interpreter translates and executes a high-level language program one statement / line at a time without producing a stored executable file.
>

#### Exam-style answer
> In a simple line-by-line model, the interpreter translates one statement at a time. If the line is syntax error free, it is executed. The translated code is not stored in executable format. If an error is found, the program halts with an error message. This model repeats translation when a line runs again. Other interpreters can reuse an intermediate representation.
>

#### Benefits
| Benefit | Explanation |
| --- | --- |
| easier debugging | stops when error is found |
| good during development | programmer can fix errors immediately |
| portable if interpreter exists | same source may run on different systems |

#### Drawbacks
| Drawback | Explanation |
| --- | --- |
| slower execution | translation may be repeated in a line-by-line model |
| source code needed | user may need access to source |
| errors may appear later | code path not executed may still contain errors |

---

### Compiler

Sources: [9618/13 · October/November 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=12); [9618/13 · May/June 2023 · Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=7); [9618/12 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=11). These AS questions assess the compiler benefits and development drawbacks used here.

#### What a compiler does
> A compiler translates the whole source code into object code / executable code before the program is run.
>

#### Benefits
| Benefit | Explanation |
| --- | --- |
| repeated execution/testing | executable can be run repeatedly without translating again |
| source code hidden | executable can be distributed without source |
| errors can be reported together | compiler analyses whole program |

#### Drawbacks
| Drawback | Explanation |
| --- | --- |
| slower development cycle | must compile before running |
| incomplete code is difficult to test | compiler may require errors to be corrected before the program can run |
| dependent error messages | one fault can produce several later reported errors |

---

### Compiler stages

Sources: [9618/32 · May/June 2025 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=9); [9618/33 · May/June 2025 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=11); [9618/32 · October/November 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=13); [9618/31 · October/November 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=12); [9618/33 · October/November 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=10); [9618/32 · October/November 2022 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w22_ms_32.pdf#page=4).

```mermaid
flowchart LR
A[Source code] --> B[Lexical analysis]
B --> C[Syntax analysis]
C --> D[Code generation]
D --> E[Optimisation]
E --> F[Object code / executable]
```

### Lexical analysis

Sources: [9618/32 · May/June 2025 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=9); [9618/31 · October/November 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=12).

#### What happens
+ removes unnecessary spaces / comments
+ groups characters into tokens
+ identifies keywords, identifiers, operators, constants
+ records identifiers in a symbol table
+ reports invalid tokens
+ passes the token stream to the syntax analyser

#### Exam-style phrasing
> The lexical analyser removes comments and unnecessary whitespace, converts the source into categorised tokens, records identifiers in the symbol table and reports invalid tokens. It passes the token stream to syntax analysis.
>

---

### Syntax analysis

Sources: [9618/33 · May/June 2025 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=11).

#### What happens
+ checks tokens against grammar rules
+ detects syntax errors
+ checks statement structure
+ produces a parse tree
+ reports syntax errors

#### Exam-style phrasing
> Syntax analysis receives the lexical analyser’s token stream, parses it against the language grammar, produces a parse tree and reports syntax errors.
>

---

### Code generation

**Supplementary explanation:** No direct question assessing this explanation was found in the reviewed 2023–2025 papers or the targeted 2021–2022 fallback. Retained for [syllabus 16.2](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf); it is not an extra scoring rule. Explanation source: [LLVM: instruction selection and register allocation](https://llvm.org/docs/CodeGenerator.html).

#### What happens
+ produces machine code / object code
+ converts analysed source into instructions for the processor
+ allocates registers / memory where needed

#### Exam-style phrasing
> Code generation produces object code / machine code from the analysed source program.
>

---

### Optimisation

Sources: [9618/32 · October/November 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=13); [9618/33 · October/November 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=10).

#### What happens
+ improves efficiency of object code
+ may reduce execution time
+ may reduce memory use
+ may remove redundant instructions

#### Exam-style phrasing
> Optimisation improves the object code so that it runs faster and / or uses fewer resources.
>

---

## BNF and Syntax Diagrams

Sources: [9618/32 · May/June 2023 · Q3(a), 3(b), 3(c)(i), 3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=5); [9618/32 · October/November 2024 · Q7(a), 7(b), 7(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=9); [9618/32 · October/November 2024 · Q7(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=10); [9618/33 · May/June 2025 · Q9(a), 9(b), 9(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=12); [9618/31 · October/November 2024 · Q10(a), 10(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=13); [9618/31 · October/November 2024 · Q10(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=14); [9618/32 · May/June 2025 · Q9(a), 9(b), 9(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=9); [9618/32 · May/June 2025 · Q9(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=10).

### What BNF is

#### Definition
> Backus-Naur Form / BNF is a notation used to describe the grammar rules of a programming language.
>

#### Common symbols
| Symbol | Meaning |
| --- | --- |
| `::=` | is defined as |
| `\|` | OR / alternative |
| `<digit>` | non-terminal symbol |
| `A` or `+` | terminal symbol |

---

### BNF examples

```bnf
<digit> ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9

<letter> ::= A | B | C | D

<identifier> ::= <letter> | <identifier><letter> | <identifier><digit>
```

#### How to read
+ `<digit>` can be any single digit.
+ `<letter>` can be A, B, C or D.
+ `<identifier>` begins with a letter and can continue with letters or digits.

---

### Syntax diagram rules

Sources: [9618/31 · October/November 2024 · Q10(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=13); [9618/31 · October/November 2024 · Q10(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=14); [9618/32 · May/June 2025 · Q9(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=9); [9618/32 · May/June 2025 · Q9(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=10); [9618/32 · October/November 2024 · Q7(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=9); [9618/32 · October/November 2024 · Q7(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=10); [9618/32 · May/June 2023 · Q3(c)(i), 3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=5); [9618/31 · May/June 2023 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=6).

A syntax diagram is a visual way to show the same grammar.

| Diagram feature | Meaning |
| --- | --- |
| path splits | alternatives / OR |
| loop arrow | repetition |
| sequence of boxes | items must appear in order |
| terminal box | actual character / symbol |
| non-terminal box | another rule is used |

#### Exam strategy
When checking if a string is valid:

1. Start at the left of the diagram.
2. Follow arrows exactly.
3. Check every character in order.
4. If a character cannot follow any path, it is invalid.
5. Make sure the string ends at the diagram exit.

### Worked syntax diagram — identifier

The diagram below expresses the same identifier rule as the BNF example. Follow the arrows from the start circle to the end circle. The first path must pass through `<letter>`. The lower loop may then be followed zero or more times, consuming one additional `<letter>` or `<digit>` each time.

![Syntax diagram for an identifier that starts with a letter and may continue with letters or digits](../assets/identifier-syntax-diagram.svg)

| String | Valid? | Reason |
| --- | --- | --- |
| `A` | yes | follows `<letter>` and then exits |
| `B7` | yes | starts with `<letter>`, then loops through `<digit>` |
| `A3D` | yes | starts with `<letter>`, then follows digit and letter loop paths |
| `7A` | no | the first item cannot be `<digit>` |
| `AB-2` | no | there is no path for `-` |

To convert the diagram into BNF, identify the compulsory first item and the repeated alternatives. One equivalent rule is:

```bnf
<identifier> ::= <letter> | <identifier><letter> | <identifier><digit>
```

---

## Reverse Polish Notation / RPN

Sources: [9618/32 · October/November 2023 · Q6(a), 6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=5); [9618/31 · October/November 2023 · Q9(a)(i), 9(a)(ii), 9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=7); [9618/42 · May/June 2025 · Q1(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=14); [9618/32 · May/June 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=5); [9618/32 · May/June 2024 · Q5(b), 5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=6); [9618/31 · May/June 2024 · Q5(a), 5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=7); [9618/31 · May/June 2024 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=8).

### What RPN is

#### Definition
> Reverse Polish Notation writes the operator after the operands.
>

| Infix | RPN |
| --- | --- |
| `A + B` | `A B +` |
| `(A + B) * C` | `A B + C *` |
| `(5 - 2) * (5 + 4) / 9` | `5 2 - 5 4 + * 9 /` |

---

### Why stack is used

RPN is normally evaluated using a stack because the most recent operands are used first.

#### Stack evaluation method
1. Read the RPN expression from left to right.
2. Push operands onto the stack.
3. For a binary operator, pop the right operand first and the left operand second.
4. Evaluate `left operator right`. For `5 2 -` this gives `5 - 2 = 3`.
5. Push the result back onto the stack.
6. Repeat until one final value remains.

#### Exam-style answer
> The RPN expression is read from left to right. Values are pushed onto a stack until an operator is found. The last two values are popped, the operator is applied, and the result is pushed back onto the stack. This repeats until a single value remains.
>

---

### Worked RPN example

Evaluate:

```text
5 2 - 5 4 + * 9 /
```

| Step | Token | Stack |
| --- | --- | --- |
| 1 | 5 | 5 |
| 2 | 2 | 5, 2 |
| 3 | - | 3 |
| 4 | 5 | 3, 5 |
| 5 | 4 | 3, 5, 4 |
| 6 | + | 3, 9 |
| 7 | * | 27 |
| 8 | 9 | 27, 9 |
| 9 | / | 3 |

Answer:

```text
3
```

---

## Key exam terms

### Operating system
+ **manages resources**
+ **hides complexity of hardware**
+ **provides user interface**
+ **process management**
+ **memory management**
+ **file management**
+ **I/O management**
+ **security management**

### Process management
+ **process**
+ **running / ready / blocked**
+ **ready queue**
+ **scheduler**
+ **CPU time**
+ **time slice**
+ **pre-empted**
+ **context switch**
+ **starvation**

### Interrupts
+ **interrupt detected**
+ **current process temporarily stopped**
+ **registers stored**
+ **process status saved**
+ **interrupt service routine / ISR**
+ **registers restored**

### Memory management
+ **virtual memory**
+ **secondary storage**
+ **page**
+ **frame**
+ **page table**
+ **page fault**
+ **page replacement**
+ **segmentation**
+ **disk thrashing**
+ **more time swapping than processing**

### Translation software
+ **source code**
+ **object code**
+ **executable**
+ **line by line**
+ **syntax error**
+ **lexical analysis**
+ **syntax analysis**
+ **code generation**
+ **optimisation**
+ **tokens**
+ **grammar rules**

### Grammar and RPN
+ **Backus-Naur Form / BNF**
+ **syntax diagram**
+ **terminal / non-terminal**
+ **operator after operands**
+ **stack**
+ **push / pop**

---

## Topic-Specific Common Confusions

| Mistake | Why it is weak | Better answer |
| --- | --- | --- |
| OS only means GUI | OS does much more than interface | OS manages resources and provides an interface |
| blocked means crashed | blocked is a valid process state | blocked means waiting for I/O or an event |
| round robin runs all processes simultaneously | only one process gets CPU at a time | each process gets a time slice |
| SJF is always best | long jobs may starve | SJF reduces waiting time for short jobs but may starve long jobs |
| interrupt deletes current process | current state is saved | process is paused, state stored, ISR runs |
| virtual memory is RAM | it uses secondary storage | secondary storage is used as extension of RAM |
| paging and segmentation are the same | size and purpose differ | pages fixed size; segments variable logical sections |
| disk thrashing means disk is damaged | it is a performance issue | frequent swapping causes slowdown |
| interpreter creates executable | it does not store executable | translates and executes line by line |
| compiler runs source line by line | that is interpreter behaviour | compiler translates whole program before running |
| BNF `|` means AND | it means OR | choose one alternative |
| RPN is read right to left | it is read left to right | operands pushed, operators applied using stack |

---

## Scenario Answer Bank

### User says the computer can run many apps at once
> This is multi-tasking. The OS stores several processes in memory and the scheduler allocates CPU time to one process at a time. Processes may move between ready, running and blocked states.

### A running process is waiting for printer output
> The process becomes blocked because it cannot continue until the I/O operation is complete. When the event occurs, it can return to the ready queue.

### A system needs fair CPU access for many users
> Round robin is suitable because each process is given a fixed time slice. If a process does not finish, it is pre-empted and moved to the back of the queue.

### Short tasks should finish quickly
> Shortest job first or shortest remaining time can be suitable because processes with short burst times are executed first, reducing waiting time. However, long jobs may suffer starvation.

### RAM is full but a program still runs
> Virtual memory is used. Pages not immediately needed are moved to secondary storage and required pages are loaded into RAM when needed.

### Computer becomes very slow with many programs open
> Disk thrashing may occur because pages are frequently swapped between RAM and secondary storage. More time is spent swapping pages than processing data.

### Programmer is debugging a program
> An interpreter may be useful because it translates and executes one line at a time and stops with an error message when an error is found.

### Finished software is distributed to users
> A compiler may be better because it produces executable object code. The program can run faster and the source code does not need to be distributed.

### A grammar rule must describe valid strings
> BNF or a syntax diagram can be used. BNF uses symbols such as `::=` to define rules and `|` to show alternatives.

### An expression must be evaluated without brackets
> Reverse Polish Notation can be used. Operands are written before the operator and the expression is evaluated using a stack.

---

## Targeted System Software Drill

1. Explain how an operating system can maximise use of CPU time, main memory and input/output devices while several programs are active. **[4]**
2. Compare FCFS, round robin, SJF and SRT scheduling for a ready queue containing both long and short jobs. Explain one role of an interrupt in low-level scheduling. **[6]**
3. A referenced page is not present in RAM and every frame is occupied. Describe page replacement, including the page table and a possible cause of disk thrashing. **[5]**
4. Explain the purpose of lexical analysis, syntax analysis, code generation and optimisation in a compiler. **[4]**

**Total: 19 marks**

### Targeted System Software Drill Answers

1. The scheduler gives ready processes CPU time so the processor need not remain idle while another process waits for I/O **[1]**; memory management allocates/protects RAM and can move inactive pages to secondary storage **[1]**; buffering/queues allow a process and slower I/O device to work at different rates **[1]**; the OS releases and reallocates resources between competing processes **[1]**. **[4]**
2. FCFS runs jobs in arrival order and a long first job can delay short jobs **[1]**. Round robin gives each ready process a time slice, improving fairness but causing context-switch overhead **[1]**. SJF selects the ready process with the shortest estimated next CPU burst and can reduce average waiting time, but needs an estimate and can starve long jobs **[1]**. SRT is the pre-emptive form: a newly ready job with a shorter remaining time can replace the running job **[1]**. A hardware/timer/I/O interrupt transfers control to the kernel/ISR **[1]**, which may save state and invoke the scheduler before restoring or selecting a process **[1]**. **[6]**
3. The page fault transfers control to the OS **[1]**; a replacement policy selects a victim frame **[1]**; a modified victim is written back if necessary and the required page is loaded **[1]**; page-table entries (and any cached translation) are updated before execution restarts **[1]**; too few frames for the active working sets can cause repeated faults and swapping, producing thrashing **[1]**. **[5]**
4. Lexical analysis groups characters into tokens and removes/ignores irrelevant layout or comments **[1]**. Syntax analysis checks the token sequence against grammar and can build a parse/syntax tree **[1]**. Code generation translates the checked representation into target/intermediate code **[1]**. Optimisation improves time or space use without changing the program's meaning **[1]**. **[4]**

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

1. Explain how an operating system can keep the CPU in use when the running process blocks for input. [2]
2. Name and distinguish the three process states. [3]
3. Explain why a blocked process cannot continue. [1]  
4. State what the kernel does after a timer interrupt makes the running process ready. [1]
5. Define virtual memory. [1]  
6. State one difference between paging and segmentation. [1]  
7. Explain one way an operating-system user interface hides hardware details from a user. [1]

## Quick Check Answers

1. It records/moves the blocked process out of the running state [1] and the scheduler allocates the CPU to a ready process instead of leaving it idle [1].
2. Running uses the processor [1]. Ready can run as soon as scheduled [1]. Blocked must wait for an event such as I/O completion [1].
3. It is waiting for an event / I/O operation to complete.  
4. It invokes the low-level scheduler, which selects a process from the ready queue for dispatch.
5. Secondary storage is used as an extension of main memory / RAM.  
6. Paging uses fixed-size pages; segmentation uses variable-sized logical segments.  
7. It presents standard controls such as files, icons, menus or commands and converts the user's request into device-specific operations through the OS and device drivers.

---

## 20-Mark Exam Practice

**Total: 20 marks**

### Question 1: OS process management and scheduling [7]

A computer is running several processes at the same time.

(a) Define a process. [1]

(b) Describe the difference between the ready and blocked states. [2]  
(c) A and B enter the ready queue in that order at time 0. A needs 5 CPU units and B needs 2. Neither blocks. Trace round robin with a time slice of 3, ignoring switching time. Show the running intervals and explain who runs when the first slice ends. [2]

(d) State one benefit and one drawback of shortest job first scheduling. [2]

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points

(a) A process is a program currently being executed. [1]

(b)  
+ Ready: process can run but is waiting for CPU time. [1]  
+ Blocked: process cannot continue until an event / I/O operation occurs. [1]

(c) A runs from 0 to 3, B from 3 to 5, then A from 5 to 7 [1]. A is still runnable at time 3, so it goes to the rear of the ready queue behind B [1]. B finishes before its slice expires.

(d)  
+ Benefit: short jobs finish quickly / average waiting time reduced. [1]  
+ Drawback: long jobs may suffer starvation / needs burst-time estimate. [1]

---

### Question 2: Memory management [6]

A student opens many large programs at the same time. The computer becomes very slow.

(a) Explain how virtual memory allows programs to run when RAM is low. [2]  
(b) State one difference between paging and segmentation. [2]  
(c) Explain what is meant by disk thrashing. [2]

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points

(a)  
+ Secondary storage is used as an extension of RAM. [1]  
+ Pages not immediately needed are moved out of RAM / required pages are loaded into RAM when needed. [1]

(b)  
+ Paging divides memory / processes into fixed-size pages / frames. [1]  
+ Segmentation divides a program into variable-sized logical sections. [1]

(c)  
+ Frequent swapping of pages occurs between RAM and secondary storage. [1]  
+ More time is spent swapping pages than processing data, so performance falls. [1]

---

### Question 3: Translation software, BNF and RPN [7]

(a) Describe how an interpreter executes a program. [2]

(b) Name two stages of compilation and describe one of them. [2]

(c) Use the identifier syntax diagram in this chapter. Using the letter and digit sets in the BNF, state whether `D29A` and `A2E` are valid identifiers. [1]

(d) Write a BNF rule named `<bit>` that allows either `0` or `1`. [1]

(e) Calculate the value of the RPN expression `5 2 - 4 *`. [1]

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points

(a)  
+ Translates source code one line / statement at a time. [1]  
+ Executes each valid line immediately and does not produce / store an executable file. [1]

(b) Any two stages: lexical analysis, syntax analysis, code generation, optimisation. [1]  
Description example: lexical analysis breaks code into tokens / syntax analysis checks grammar rules / code generation produces object code / optimisation improves efficiency. [1]

(c) `D29A` is valid. `A2E` is invalid because `E` is outside the letter set A–D. Both required. [1]

(d) `<bit> ::= 0 | 1` [1]

(e) `12`: subtract `2` from `5`, then multiply the result by `4`. [1]

---

## Final Revision Checklist

- [ ] I can compare scheduling algorithms with correct trace evidence.
- [ ] I can explain paging, segmentation and replacement policies.
- [ ] I can trace interrupt and process-state changes.
- [ ] I can explain compiler stages, syntax notation and RPN evaluation.
- [ ] I can complete and self-mark both chapter practices.
