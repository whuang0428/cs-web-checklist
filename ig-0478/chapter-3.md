# IGCSE 0478 Chapter 3: Hardware

<div class="chapter-meta"><strong>IGCSE 0478 · Paper 1</strong><span>0478 · 2026–2028 · Version 6</span></div>

## Official Syllabus Checklist

Revise: computer architecture; input, output and sensors; storage media; network hardware.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.

<span id="_chapter-3-at-a-glance" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to trace the CPU, select devices, explain storage and connect networks.

### Trace processor operation

<span lang="zh-CN">寄存器、总线和控制信号必须按顺序对应。</span>

- State the roles of CU, ALU, registers and buses.
- Trace fetch, decode and execute using PC, MAR, MDR and CIR.
- Link clock speed, cache and cores to processor performance.

**Exam cue:** state what value or address each register holds at that moment.

### Select devices and sensors

<span lang="zh-CN">选择设备时写出工作原理和场景理由。</span>

- Match input/output devices to the data and user requirement.
- Distinguish resistive, capacitive and infra-red touchscreens.
- Distinguish sensors that measure a condition from devices that capture media.

**Exam cue:** name the device, explain its operation and link one benefit to the task.

### Explain data storage

<span lang="zh-CN">区分介质、设备、容量、速度和耐用性。</span>

- Compare primary and secondary storage and virtual memory.
- Explain magnetic, optical and solid-state operation.
- Evaluate cloud storage using access, security, availability and backup.

**Exam cue:** compare both technologies against the same contextual criterion.

### Connect network hardware

<span lang="zh-CN">说明每个设备处理的是地址、信号还是连接。</span>

- Explain NIC and MAC-address roles within a network.
- Distinguish public/private and static/dynamic IP addressing.
- Explain how a router forwards data between networks.

**Exam cue:** do not use switch and router as interchangeable terms.

---

## 3.1 Computer Architecture
### 3.1.1 CPU and Microprocessor

Sources: [0478/13 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=10); [0478/13 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=4); [0478/12 · February/March 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=7); [0478/12 · October/November 2025 · Q1(e)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=6).

**CPU**
Processes instructions and data that are input into the computer so that results can be output.

**Microprocessor**
A type of integrated circuit on a single chip.

#### Core Exam Sentences
+ The CPU **processes instructions and data**.
+ The CPU performs the **fetch–decode–execute cycle**.
+ A microprocessor is **an integrated circuit on a single chip**.
+ A CPU contains the **control unit**, **arithmetic and logic unit**, **registers** and uses **buses**.

---

### 3.1.2 CPU Components｜CU, ALU, Registers and Buses

Sources: [0478/12 · May/June 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=11); [0478/13 · May/June 2024 · Q8(b)(i), Q8(b)(ii), Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=10); [0478/11 · October/November 2024 · Q5(a), Q5(b), Q5(c), Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=9); [0478/13 · May/June 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=7); [0478/13 · May/June 2025 · Q3(b), Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=8); [0478/13 · May/June 2023 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=4); [0478/13 · May/June 2023 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=5).

#### CPU Units
| Component | Full name | Exam function |
| --- | --- | --- |
| **CU** | Control Unit | sends control signals and manages the flow of data through the CPU |
| **ALU** | Arithmetic and Logic Unit | performs arithmetic calculations and logic operations |
| **Clock** | System clock | sends regular pulses to synchronise processor operations |


#### CPU Registers
| Register | Full name | Exam-style function |
| --- | --- | --- |
| **PC** | Program Counter | stores the address of the next instruction to be fetched |
| **MAR** | Memory Address Register | stores the address of the memory location currently being read from or written to |
| **MDR** | Memory Data Register | stores data immediately before it is written to RAM or immediately after it is read from RAM |
| **CIR** | Current Instruction Register | stores the current instruction being decoded / executed |
| **ACC** | Accumulator | stores interim results / data used by the ALU |


#### Buses
| Bus | Function | Direction |
| --- | --- | --- |
| **Address bus** | carries memory addresses from CPU to memory / I/O devices | usually one-way |
| **Data bus** | carries data between CPU, memory and I/O devices | two-way |
| **Control bus** | carries control signals such as read/write signals | two-way |


> **Common trap**：MAR stores an **address**. MDR stores **data/instruction**. PC stores the **address of the next instruction**.
>

---

<span id="313-fetchdecodeexecute-cycle6-mark-core-template" class="legacy-anchor" aria-hidden="true"></span>

### 3.1.3 Fetch–Decode–Execute Cycle｜Core Process

Sources: [0478/11 · May/June 2024 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=7); [0478/11 · October/November 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=13); [0478/12 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=8); [0478/13 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=6); [0478/11 · October/November 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=9).

```mermaid
flowchart TD
A[PC stores address of next instruction] --> B[Address copied from PC to MAR]
B --> C[Address bus carries MAR value to RAM]
C --> R[Control bus carries read signal]
R --> D[Data bus carries instruction from RAM to MDR]
D --> E[Instruction copied from MDR to CIR]
E --> F[PC is incremented]
F --> G[CU decodes instruction in CIR]
G --> H[Instruction split into opcode and operand]
H --> I[CU sends control signals]
I --> J[ALU / relevant component executes instruction]
J --> K[Result may be stored in ACC / memory]
```

#### Fetch Stage
1. The **PC** stores the address of the next instruction.
2. The address is copied from **PC to MAR**.
3. The **address bus** carries the address in the MAR to RAM. The processor signals a read on the **control bus**.
4. The **data bus** carries the instruction from RAM to the **MDR**.
5. The instruction is copied from **MDR to CIR**.
6. The **PC is incremented** to point to the next instruction.

#### Decode Stage
+ The **CU decodes** the instruction stored in the **CIR**.
+ The instruction is decoded using an **instruction set**.
+ The instruction may be separated into **opcode** and **operand**.

#### Execute Stage
+ The CU sends control signals to the relevant CPU component.
+ The **ALU** performs arithmetic / logic operations if required.
+ The **ACC** stores data or interim results.
+ The result may be written back to memory.

#### Core Exam Sentences
+ The instruction is retrieved from RAM and stored in the MDR.
+ The instruction is then sent to the CIR.
+ The CU decodes the instruction using the instruction set.
+ The instruction is separated into opcode and operand.
+ The ALU executes arithmetic or logical operations.
+ The ACC stores the result of interim calculations.

---

### 3.1.4 Decode + Execute Diagram Focus｜CIR / CU / ALU / ACC

Sources: [0478/12 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=8); [0478/11 · October/November 2024 · Q5(b), Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=9); [0478/13 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=6); [0478/13 · October/November 2025 · Q2(b)(i), Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=5).

```mermaid
flowchart LR
CIR[CIR stores instruction] --> CU[CU decodes instruction]
CU --> IS[Instruction set used]
IS --> OP[Instruction split into opcode and operand]
CU -->|control signal| ALU[ALU executes arithmetic / logic operation]
ACC[ACC stores data / interim results] --> ALU
ALU --> ACC2[ACC stores result]
```

#### What the diagram should show
+ **CIR is built into / associated with the CU**.
+ **CIR stores the instruction**.
+ **CU decodes the instruction**.
+ Instruction is decoded using an **instruction set**.
+ Instruction may be separated into **opcode and operand**.
+ CU sends a signal to the **ALU** to execute.
+ **ACC is built into / associated with the ALU**.
+ ACC stores any data / interim result needed by the instruction.
+ ALU executes the instruction / performs mathematical or logical operation.

---

### 3.1.5 Core, Cache and Clock｜CPU Performance

Sources: [0478/11 · May/June 2025 · Q5(a), Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=9); [0478/12 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=8); [0478/12 · October/November 2025 · Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=9); [0478/12 · February/March 2024 · Q2(b)(i), Q2(b)(ii), Q2(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=5); [0478/12 · February/March 2025 · Q3(c)(i), Q3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=7); [0478/13 · May/June 2024 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=10).

| Factor | Definition | How it affects performance |
| --- | --- | --- |
| **Core** | independent processing unit in the CPU that can perform FDE cycle | more cores can process more instructions simultaneously |
| **Cache** | very fast memory storing frequently used data/instructions | larger cache means more frequently used data can be accessed faster than RAM |
| **Clock speed** | number of clock pulses per second | a higher rate may reduce execution time on the same processor |


#### Core Exam Template
> **Explain how the performance of a CPU can be improved.**
>

Use paired points:

+ Increase the **number of cores** → more instructions can be processed **simultaneously**.
+ Increase the **clock speed** → more clock cycles per second. An instruction may take several cycles.
+ Increase the **cache size** → more frequently used data/instructions can be stored and accessed faster than RAM.

> **Common trap**：<span lang="zh-CN">不要只写</span> “more cores = faster”。<span lang="zh-CN">必须补充</span> **more instructions can be processed simultaneously**。
>

---

### 3.1.6 Instruction Set, Opcode and Operand

Sources: [0478/11 · May/June 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=9); [0478/13 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=6); [0478/11 · October/November 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=9); [0478/12 · February/March 2025 · Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=7); [0478/12 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=8).

| Term | Meaning |
| --- | --- |
| **Instruction set** | a list of all the machine code commands that can be processed by a CPU |
| **Opcode** | part of an instruction that tells the CPU what operation/action to perform |
| **Operand** | part of an instruction that tells the CPU what data / address to use |


#### Core Exam Sentences
+ An instruction set is a **list of machine code commands** that can be processed by a CPU.
+ The **opcode** identifies the operation.
+ The **operand** identifies the data or address used by the instruction.

---

### 3.1.7 Embedded Systems

Sources: [0478/12 · May/June 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=12); [0478/12 · October/November 2023 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=5); [0478/12 · October/November 2024 · Q4(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=7); [0478/12 · February/March 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=7); [0478/11 · October/November 2024 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=9).

An **embedded system** is a computer system built into a larger device to perform a **dedicated / limited / single function**.

#### Characteristics of Embedded Systems
| Scoring point | Exam-style phrasing |
| --- | --- |
| Function | has a single / limited / dedicated function |
| Hardware | has dedicated hardware |
| Processor | contains a microprocessor / microcontroller |
| Reprogramming | function is not easily changed / cannot be easily reprogrammed |
| Device relation | built into / part of a larger device |


#### Examples
+ Washing machine
+ Vending machine
+ Security system
+ Street lighting system
+ Smart speaker
+ ATM
+ Car engine / ABS system

#### Embedded System vs General Purpose Computer
| Embedded system | General purpose computer |
| --- | --- |
| performs one dedicated function | performs many different functions |
| often built into another device | usually a standalone device |
| uses dedicated hardware | hardware can be used for many tasks |
| software not easily changed | software can usually be installed / updated |
| often uses a microprocessor | has a CPU |


> **Common trap**：<span lang="zh-CN">不要写</span> “embedded system is small” <span lang="zh-CN">作为唯一答案</span>。<span lang="zh-CN">考试更看重</span> **dedicated function / dedicated hardware / microprocessor / not easily reprogrammed**。
>

---

## 3.2 Input and Output Devices
### 3.2.1 Input and Output Devices

Sources: [0478/13 · May/June 2023 · Q2(d), Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=5); [0478/13 · October/November 2023 · Q1(a), Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=4); [0478/11 · October/November 2024 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=5); [0478/11 · May/June 2024 · Q1(a), Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=4); [0478/12 · October/November 2024 · Q4(a), Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=5).

| Type | Meaning | Examples |
| --- | --- | --- |
| **Input device** | hardware used to enter data into a computer system | keyboard, microphone, camera, sensor, scanner, touchscreen |
| **Output device** | hardware used to output data from a computer system | screen, speaker, printer, actuator, projector, LED |


#### High-frequency device notes

Sources: [0478/12 · February/March 2022 · Q4(a)(i), Q4(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m22_ms_12.pdf#page=7); [0478/12 · October/November 2021 · Q7](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w21_ms_12.pdf#page=9); [0478/13 · May/June 2023 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=5); [0478/13 · October/November 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=4); [0478/11 · May/June 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=4); [0478/11 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=5); [0478/12 · October/November 2024 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=5).

| Device | Typical use / exam point |
| --- | --- |
| **Keyboard** | enter text / data |
| **Microphone** | input sound / voice commands |
| **Digital camera** | input images / video |
| **Optical mouse** | detect movement using reflected light and control a pointer |
| **Barcode scanner** | read barcode data for price / stock control |
| **QR code scanner** | read QR code to access website / data |
| **2D scanner** | convert hard-copy documents into digital images |
| **3D scanner** | captures shape / dimensions to create a digital model |
| **Touchscreen** | both input and output device |
| **Actuator** | output device that causes physical movement / action |

#### Touchscreen types

Sources: [0478/12 · May/June 2015 · Q2(i), Q2(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s15_ms_12.pdf#page=3); [0478/12 · October/November 2022 · Q1(c)(i), Q1(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w22_ms_12.pdf#page=4); [0478/12 · October/November 2022 · Q1(c)(iii), Q1(c)(iv)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w22_ms_12.pdf#page=5).


| Type | How the touch is detected | Suitable feature / context |
| --- | --- | --- |
| **Resistive** | pressure brings conductive layers together; the change in current identifies the touch position | works with a finger, glove or stylus |
| **Capacitive** | a conductive finger changes the capacitance at the touch position | supports multi-touch; ordinary gloves may prevent input |
| **Infra-red** | sensors locate a break in the grid of infra-red beams across the screen | works with a finger, glove or stylus; dirt may obstruct beams |


---

### 3.2.2 Sensors｜How to Choose the Correct Sensor

Sources: [0478/13 · May/June 2024 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=7); [0478/12 · February/March 2024 · Q6(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=10); [0478/12 · October/November 2023 · Q11(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=9); [0478/12 · February/March 2023 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=10); [0478/11 · May/June 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=9).

A **sensor** is an input device that measures physical properties from the environment.

| Sensor | Measures / detects | Common exam scenarios |
| --- | --- | --- |
| **Temperature** | temperature | greenhouse, central heating, fridge, engine monitoring |
| **Light** | light level / brightness | street lights, automatic headlights |
| **Acoustic** | sound level / sound energy | noise monitoring, security system |
| **Infra-red** | infra-red radiation / interruption of an infra-red beam | security alarm, automatic door |
| **Proximity** | presence / distance of a nearby object | parking sensor, welcome screen |
| **Pressure** | pressure / force | weighing, mats in games, gas pressure |
| **Moisture** | water content of soil | plant watering, greenhouse |
| **Humidity** | water vapour in air | greenhouse, factory air control |
| **Gas** | specific gas level | pollution monitoring, greenhouse gas levels |
| **pH** | acidity / alkalinity | soil acidity, chemical process |
| **Accelerometer** | acceleration / movement | phone rotation, car airbag |
| **Flow** | flow rate of liquid/gas | pipes, medical breathing devices |
| **Level** | liquid / powder level | tank, water bowl, production process |
| **Magnetic field** | strength / presence of a magnetic field | door position, wheel rotation, compass system |


#### Core Exam Sentence
+ A sensor **collects physical data** from the environment and sends it to the microprocessor.

---

### 3.2.3 Analogue Data, Digital Data, ADC and DAC

Sources: [0478/11 · October/November 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=7); [0478/13 · May/June 2025 · Q1(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=6). Sound-sampling evidence supports analogue/digital representation; DAC remains supplementary.

| Term | Meaning / use |
| --- | --- |
| **Analogue data** | continuously changing physical data, e.g. temperature or light level |
| **Digital data** | discrete binary data that a computer can process |
| **ADC** | analogue-to-digital converter; converts sensor readings into digital data for the microprocessor |
| **DAC** | digital-to-analogue converter; produces an analogue output from digital data |


#### Core Exam Sentences
+ A sensor can measure a continuously varying quantity and supply either an **analogue** signal or a **digital** reading.
+ The microprocessor can only process **digital data**.
+ An **ADC** converts an analogue signal into digital data. A sensor with a digital output needs no further conversion at the microprocessor input.
+ **Supplementary explanation:** a DAC produces an analogue voltage or current from a digital value; this is relevant where an output device needs an analogue signal. [Technical definition](https://www.analog.com/en/resources/glossary/d_a_converter.html).

---

### 3.2.4 Monitoring Systems vs Control Systems

Sources: [0478/12 · October/November 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=6); [0478/12 · February/March 2024 · Q6(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=9); [0478/12 · February/March 2023 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=10); [0478/11 · May/June 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=9); [0478/11 · October/November 2023 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=5).

| System type | Meaning | Key difference |
| --- | --- | --- |
| **Monitoring system** | measures / records data and may output warning | does **not** change the physical condition directly |
| **Control system** | measures data and sends signals to actuators | **changes** the physical condition |


```mermaid
flowchart TD
A[Sensor takes reading] --> B[Convert analogue input to digital if needed]
B --> C[Microprocessor receives data]
C --> D[Compares data with stored / preset value]
D --> E{Data outside range?}
E -->|No| F[Continue monitoring]
E -->|Yes - monitoring| G[Output warning / alarm / message]
E -->|Yes - control| H[Send signal to actuator]
H --> I[Actuator changes physical condition]
I --> A
F --> A
G --> A
```

#### Monitoring System Template
Use this for **hospital patient**, **pollution**, **car engine**, **burglar alarm**.

1. The sensor constantly measures the physical property.
2. If the reading is analogue, an **ADC** converts it to digital.
3. The microprocessor receives the digital reading.
4. The microprocessor compares the data with a **stored / preset value**.
5. If the value is outside the acceptable range, a warning / alarm / message is output.
6. If the value is within range, the system continues monitoring.
7. The process repeats continuously.

#### Control System Template
Use this for **greenhouse**, **street light**, **air conditioning**, **water bowl**, **automatic door**.

1. The sensor constantly measures the physical property.
2. If the reading is analogue, an **ADC** converts it to digital.
3. The microprocessor receives the digital reading.
4. The microprocessor compares the data with a **stored / preset value**.
5. If the value is outside the required range, the microprocessor sends a signal to an **actuator**.
6. The actuator changes the physical condition, e.g. opens a window / turns on a motor / switches on a light.
7. The process repeats continuously.

---

### 3.2.5 Scenario Templates
#### A. Proximity / Infra-red Sensor Welcome Screen
+ An infra-red proximity sensor detects light reflected by a person near the screen.
+ The sensor continually sends data to the microprocessor.
+ The microprocessor uses the sensor data to calculate distance.
+ The microprocessor compares the data with the stored value, e.g. 1 metre.
+ If the person is within range, the microprocessor sends a signal to display the welcome message.

#### B. Street Lighting System
+ A light sensor measures the light level.
+ The analogue reading is converted to digital using an ADC.
+ The microprocessor compares the light level with the preset value.
+ If the light level is below the preset value, a signal is sent to switch the lamp on.
+ If the light level is above or equal to the preset value, a signal is sent to switch the lamp off.
+ The process repeats continuously.

#### C. Greenhouse Temperature Control
+ A temperature sensor measures the temperature.
+ If the sensor supplies an analogue signal, an ADC converts it to digital.
+ The microprocessor compares the data with the stored range.
+ If the temperature is above the upper limit, the microprocessor sends a signal to open the window / turn off heater.
+ If the temperature is below the lower limit, the microprocessor sends a signal to close the window / turn on heater.
+ Actuators operate the window / heater.
+ The process repeats continuously.

#### D. Animal Water Bowl / Tank Level Control
+ A level sensor measures the height of the water. Alternatively, a pressure sensor at the bottom of an open tank can measure water pressure so the system can estimate the depth.
+ If the sensor output is analogue, an ADC converts it to digital.
+ The microprocessor receives the digital reading.
+ The microprocessor compares the data with the stored value.
+ If the value is below the stored value, a signal is sent to an actuator / valve to release water.
+ The bowl is filled for a set time or to a set level.
+ The process repeats until turned off.

---

### 3.2.6 Output Devices｜Printers, Screens and Actuators

Sources: [0478/13 · October/November 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=4); [0478/12 · May/June 2023 · Q1](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=4); [0478/13 · May/June 2023 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=5); [0478/11 · October/November 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=5); [0478/12 · October/November 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=5).

#### Actuator
An **actuator** is an output device that receives a signal and causes a physical action.

Examples:

+ motor
+ valve
+ heater
+ buzzer
+ light
+ pump

#### Inkjet vs Laser Printer

Sources: [0478/11 · October/November 2015 · Q5(a)(i), Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w15_ms_11.pdf#page=6).

Choose by the required volume and type of output; price comparisons depend on the stated devices.

| Feature | Inkjet printer | Laser printer |
| --- | --- | --- |
| Best use | small number of high-quality colour prints / photos | high-volume document printing |
| Ink/toner | liquid ink | dry toner / powder |
| Speed | slower than laser for large jobs | faster, especially for many pages |
| Printing process | a moving print head ejects ink droplets using thermal bubbles or piezoelectric elements | a laser forms an image on a charged drum; toner transfers to paper and is fused by heat; a discharge lamp removes the drum's remaining charge |

#### Other required output devices

Sources: [0478/13 · October/November 2018 · Q1](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w18_ms_13.pdf#page=4); [0478/12 · February/March 2021 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m21_ms_12.pdf#page=5); [0478/13 · October/November 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=4); [0478/12 · May/June 2023 · Q1](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=4); [0478/13 · May/June 2023 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=5); [0478/11 · October/November 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=5); [0478/12 · October/November 2024 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=5).


| Device | Output / operation | Suitable use |
| --- | --- | --- |
| **DLP projector** | reflects light using many microscopic mirrors to project an image | large bright presentation image |
| **LCD projector** | passes light through liquid-crystal panels to project an image | classroom or meeting-room display |
| **LCD screen** | liquid crystals control how much light passes through each pixel | a monitor, which may use LEDs for its backlight |
| **LED screen** | on a direct-view LED screen, the light-emitting diodes form the visible pixels | a large outdoor scoreboard |
| **Speaker** | converts an electrical signal into sound waves | music, speech, alarms |
| **3D printer** | produces a physical object by adding material layer by layer | prototype, model or customised component |

#### Device selection drill

1. A desktop pointer must detect movement without a rolling ball: choose an **optical mouse** because it measures reflected light from the surface.
2. A public kiosk must detect a gloved user's selection: choose a **resistive touchscreen** because pressure can be applied through the glove.
3. A phone needs responsive multi-touch gestures: choose a **capacitive touchscreen** because a conductive finger changes capacitance.
4. A large information display must detect touches without pressure: choose an **infra-red touchscreen** because a touch interrupts the beam grid.
5. A cinema needs a bright projected image: choose a **DLP projector** because microscopic mirrors can produce a bright large image.
6. A classroom needs a conventional projected computer image: choose an **LCD projector** because liquid-crystal panels form the projected image.
7. A portable monitor needs a low-power flat panel: choose an **LCD screen**; a bright, efficient sign can use an **LED screen**.
8. A warehouse needs a physical prototype from a digital model: choose a **3D printer** because it builds the object layer by layer.
9. A factory must detect whether a magnetic safety guard is closed: choose a **magnetic-field sensor**.
10. A library must measure noise without storing intelligible speech: choose an **acoustic sensor** to measure sound level rather than a microphone to capture sound data.


#### Core Exam Sentences
+ A laser printer is suitable for high-volume printing because it prints quickly and one toner cartridge can print many pages.
+ An inkjet printer is suitable for one-off colour photographs because it can produce high quality colour prints.

---

## 3.3 Data Storage
### 3.3.1 Primary Storage vs Secondary Storage

Sources: [0478/13 · October/November 2023 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=8); [0478/13 · October/November 2024 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=4); [0478/11 · May/June 2024 · Q6(a), Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=8); [0478/12 · February/March 2023 · Q3(b), Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=7); [0478/11 · October/November 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=9).

| Storage type | Meaning | Examples |
| --- | --- | --- |
| **Primary storage** | directly accessible by the CPU | RAM, ROM, cache, registers |
| **Secondary storage** | not directly accessible by the CPU; usually non-volatile | HDD, SSD, optical disc, SD card, USB flash drive |


#### RAM vs ROM
| RAM | ROM |
| --- | --- |
| volatile | non-volatile |
| temporary storage | permanent storage |
| stores data/instructions/software currently in use | stores BIOS / bootloader / firmware / start-up instructions |
| can be read from and written to | usually read-only |
| directly accessed by CPU | directly accessed during start-up / stores permanent instructions |


#### RAM Purpose｜Core Exam Sentences
+ RAM stores data and instructions that are **currently in use**.
+ RAM stores software / programs that are **currently running**.
+ RAM is **volatile** and stores data temporarily.
+ RAM allows data to be accessed directly by the CPU.

#### ROM Purpose｜Core Exam Sentences
+ ROM stores the **BIOS**.
+ ROM stores the **bootloader / bootstrap**.
+ ROM stores **start-up instructions**.
+ ROM stores **firmware**.
+ ROM is **non-volatile**.

> **Common trap**：RAM is not secondary storage. RAM is primary storage and is directly accessed by the CPU.
>

---

### 3.3.2 Magnetic, Optical and Solid-state Storage

Required examples are **HDD** for magnetic storage; **CD, DVD and Blu-ray** for optical storage; and **SSD, SD card and USB flash drive** for solid-state storage. An SD card and a USB flash drive use the same flash-memory principles described below; their removable form makes them suitable for transferring or carrying data.
#### Magnetic Storage｜HDD

Sources: [0478/11 · October/November 2023 · Q8(a), Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=9); [0478/13 · May/June 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=7); [0478/13 · May/June 2024 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=6); [0478/13 · October/November 2023 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=8); [0478/13 · October/November 2025 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=6).

How it works:

+ **Platters rotate** while a read/write head on an arm accesses their surfaces.
+ Each platter is organised into **tracks and sectors**.
+ The head uses an **electromagnet** when writing, changing the magnetisation of tiny areas.
+ These **magnetised areas** represent binary data; the head reads their magnetic states.
+ The data remains stored without power (**non-volatile**).

#### Optical Storage｜CD / DVD / Blu-ray

Sources: [0478/12 · May/June 2024 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=10); [0478/12 · October/November 2025 · Q1(e)(iv)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=6); [0478/13 · May/June 2024 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=6); [0478/13 · October/November 2023 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=8); [0478/11 · May/June 2023 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=5).

How data is read/written:

+ The disk is spun.
+ A laser is shone onto the disk.
+ Data is represented by **pits and lands**.
+ Pits and lands reflect light differently.
+ The optical drive detects the reflected light and determines binary values.
+ For the optical-writing model used in the cited question, the laser burns pits along a **spiral track**; pits and lands represent binary data.

#### Solid-state Storage｜SSD / flash memory

Sources: [0478/11 · October/November 2024 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=6); [0478/12 · May/June 2024 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=10); [0478/12 · February/March 2023 · Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=7); [0478/11 · May/June 2025 · Q7(d)(i), Q7(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=11); [0478/11 · October/November 2023 · Q8(b), Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=9).

How it works:

+ Solid-state storage has **no moving parts**.
+ It uses **semiconductor chips**.
+ It can use **NAND / NOR / flash memory** technology.
+ It uses cells and transistors laid out in a grid.
+ It uses **control gates and floating gates**.
+ Data is stored as electrical charges / by controlling the flow of electrons.

---

### 3.3.3 HDD vs SSD｜Choosing Suitable Storage

Sources: [0478/12 · February/March 2022 · Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m22_ms_12.pdf#page=8); [0478/11 · October/November 2024 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=6).

| HDD | SSD |
| --- | --- |
| magnetic storage | flash / solid-state storage |
| has moving parts | no moving parts |
| slower access speed | faster access speed |
| produces more heat/noise | cooler and quieter |
| higher power consumption | lower power consumption |
| cheaper per unit of storage | more expensive per unit of storage |
| can have very high capacity | high capacity, but often more costly |
| the cited storage-selection answers accept repeated use as a benefit | flash cells have a finite write endurance |


#### Choose SSD when...
+ device needs to be portable / light
+ low power consumption is important
+ fast access speed is needed
+ reliability is important because there are no moving parts
+ less heat/noise is desired

#### Choose HDD when...
+ very large capacity is needed at lower cost
+ the device is not portable, e.g. server / desktop storage
+ repeated use is a stated requirement; justify it alongside capacity and cost
+ cost per unit of storage matters more than speed

> **Common trap**：Do not always say SSD is best. In a server needing huge cheap storage and many read/write cycles, HDD can still be justified.
>

---

### 3.3.4 Virtual Memory

Sources: [0478/13 · May/June 2023 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=10); [0478/13 · October/November 2025 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=6); [0478/11 · May/June 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=11); [0478/11 · October/November 2024 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=6); [0478/12 · May/June 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=10).

When RAM is full, the operating system can use space reserved on **secondary storage** to hold pages that are not currently needed in RAM. This use of virtual memory lets programs run even when their pages do not all fit in RAM at once.

```mermaid
flowchart LR
A[Reserve space on secondary storage] --> B[RAM becomes full]
B --> C[Move inactive pages to the reserved space]
C --> D[Bring pages back into RAM when needed]
```

#### Core Exam Template
> **Describe how virtual memory is created and used.**
>

+ The operating system reserves space on secondary storage, for example in a file or a dedicated partition.
+ Virtual memory acts as an extension to RAM.
+ When RAM is full, pages of data not currently required are moved from RAM to virtual memory.
+ When the data is needed again, the pages are transferred back to RAM.
+ It allows programs to run even when there is not enough physical RAM.

#### Why virtual memory is needed
+ To extend the capacity of RAM.
+ To allow large programs to run.
+ To reduce problems caused by insufficient RAM, by moving inactive pages to secondary storage.
+ To allow the computer to process large amounts of data.

> **Common trap**：Virtual memory is not extra physical RAM. It is part of secondary storage used as if it were RAM.
>

---

### 3.3.5 Cloud Storage

Sources: [0478/12 · October/November 2024 · Q4(d)(i), Q4(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=6); [0478/13 · October/November 2023 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=6); [0478/12 · October/November 2025 · Q7(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=13); [0478/12 · May/June 2023 · Q4(b)(ii), Q4(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=6).

Local storage holds files on a device's own drive or a directly attached drive. Cloud storage holds them on a provider's physical **remote servers**, accessed over a network, usually the internet.

#### Benefits
+ Files can be accessed from any device with internet access.
+ No need to carry an external storage device.
+ Data can be backed up remotely.
+ Data can still be recovered if the local device is lost or damaged.
+ Storage capacity can be increased easily.
+ The user may not need to maintain storage hardware.

#### Drawbacks
+ Internet connection is required.
+ Slow / unstable internet can make access difficult.
+ Large storage capacity may cost money.
+ Data security depends on the cloud provider.
+ If the cloud provider fails, data may become unavailable.

#### Core Exam Sentence
+ Cloud storage uses remote servers that are usually accessed through the internet.

---

## 3.4 Network Hardware
### 3.4.1 Network Interface Card｜NIC / WNIC

Sources: [0478/12 · February/March 2025 · Q5(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=8); [0478/13 · May/June 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=6); [0478/11 · May/June 2023 · Q6(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=6).

A **network interface card / controller (NIC)** allows a device to connect to a network.

#### Core Exam Sentences
+ A NIC allows a device to send data to and receive data from a network.
+ It allows a physical / wireless connection to a network.
+ It converts data from the computer into a form suitable for transmission over the network.
+ It converts network data into a form the computer can understand.
+ A NIC contains / is assigned a **MAC address**.

---

### 3.4.2 MAC Address

Sources: [0478/12 · February/March 2025 · Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=8); [0478/13 · May/June 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=6); [0478/13 · May/June 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=7); [0478/11 · May/June 2023 · Q6(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=6).

A **MAC address** is a unique hardware address assigned to a network interface card at manufacture.

#### Characteristics
+ It is usually represented in **hexadecimal**.
+ It is normally **48 bits** / 12 hexadecimal digits.
+ It is often written in **six groups** of two hexadecimal digits.
+ Groups are separated by **hyphens** or **colons**.
+ It contains a **manufacturer ID** and a **unique device serial number**.
+ It is usually static / does not normally change.

#### Example format
```latex
00-1C-B3-4F-25-FE
00:1C:B3:4F:25:FE
```

---

### 3.4.3 IP Address

Sources: [0478/13 · May/June 2023 · Q9(a), Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=9); [0478/12 · May/June 2024 · Q7(a), Q7(b)(i), Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=8); [0478/12 · May/June 2023 · Q8(a), Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=9); [0478/11 · October/November 2025 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=7); [0478/11 · May/June 2023 · Q6(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=6).

An **IP address** identifies where a device is connected on a network / internet.

An office laptop might use a **private** address such as `192.168.1.25` internally. Another office can reuse that address on its own network. A **public** address on the router's internet connection is globally routable. Public or private describes where the address can be routed. Static or dynamic describes whether its assignment can change.

#### IPv4 vs IPv6
| IPv4 | IPv6 |
| --- | --- |
| 32-bit address | 128-bit address |
| four groups of denary values | eight groups of hexadecimal values |
| groups separated by full stops | groups separated by colons |
| each value usually 0–255 | consecutive groups of 0s can be replaced by `::` once |


#### Static vs Dynamic IP Address
| Static IP address | Dynamic IP address |
| --- | --- |
| does not change | can change each time device connects |
| useful for servers | useful for reusing addresses as devices join and leave |
| set manually or reserved for a device | commonly leased from a DHCP pool |
| consistent location | temporary address |


#### MAC vs IP Address
| MAC address | IP address |
| --- | --- |
| identifies the physical network interface | identifies the location of a device on a network |
| assigned by manufacturer | assigned by network / ISP / DHCP |
| normally does not change | can be static or dynamic |
| hexadecimal, often 48-bit | IPv4 32-bit or IPv6 128-bit |
| used for local network delivery | used for routing over networks / internet |


> **Common trap**：MAC address identifies the **device/NIC**. IP address identifies the **network location**.
>

---

### 3.4.4 Router

Sources: [0478/13 · October/November 2023 · Q8](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=7); [0478/11 · May/June 2023 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=5); [0478/12 · February/March 2025 · Q2(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=6); [0478/13 · May/June 2023 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=6); [0478/11 · May/June 2023 · Q6(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=6).

A **router** sends data packets between different networks and directs packets to their destination using IP addresses.

#### Core Exam Sentences
+ A router connects a local network to another network / the internet.
+ A router sends data packets towards their destination.
+ It checks the destination IP address against the destination networks in its routing table.
+ The matching route specifies an outgoing interface and, if needed, the next router (next hop). A default route can be used if no more specific route matches.
+ A home router may also provide a DHCP service to assign local IP addresses.

```mermaid
flowchart LR
A[Device on LAN] --> B[Switch / local network]
B --> C[Router]
C --> D[Internet / WAN]
D --> E[Destination network]
```

---

## Exam-Style Answer Templates
### Template 1｜Describe the FDE cycle
+ The PC stores the address of the next instruction.
+ The address is copied to the MAR.
+ The instruction is fetched from RAM and stored in the MDR.
+ The instruction is copied to the CIR.
+ The PC is incremented.
+ The CU decodes the instruction using the instruction set.
+ The instruction is split into opcode and operand.
+ The relevant component / ALU executes the instruction.

### Template 2｜Explain how CPU performance can be improved
+ Increase the number of cores so more instructions can be processed simultaneously.
+ Increase the clock speed so the same number of clock cycles takes less time.
+ Increase the cache size so more frequently used data/instructions can be accessed faster than RAM.

### Template 3｜Describe how sensors are used in a control system
+ Sensor takes readings from the environment.
+ Analogue readings are converted to digital using an ADC.
+ The microprocessor compares the readings with stored / preset values.
+ If the reading is outside the required range, the microprocessor sends a signal to an actuator.
+ The actuator changes the physical condition.
+ The process repeats continuously.

### Template 4｜Describe how virtual memory is used
+ The operating system sets aside space on secondary storage for pages moved out of RAM.
+ Virtual memory acts as an extension to RAM.
+ When RAM is full, pages not currently needed are transferred from RAM to virtual memory.
+ When needed again, pages are transferred back to RAM.

### Template 5｜Describe how an SSD stores data
+ It has no moving parts.
+ It uses semiconductor chips / flash memory.
+ It uses NAND/NOR technology.
+ It uses cells and transistors in a grid.
+ It uses control gates and floating gates.
+ Data is stored as electrical charges / by controlling the flow of electrons.

### Template 6｜Describe the role of a NIC
+ It allows a device to connect to a network.
+ It sends data to and receives data from the network.
+ It converts computer data into a format suitable for network transmission.
+ It converts network data into a format the computer can understand.
+ It contains / is assigned a MAC address.

---

## Topic-Specific Common Confusions
| Question type | Weak answer | Why it is weak | Better answer |
| --- | --- | --- | --- |
| CPU role | “CPU runs the computer” | too vague | CPU processes instructions and data and performs the FDE cycle |
| MAR vs MDR | “MAR stores data” | wrong register | MAR stores address; MDR stores data/instruction |
| PC | “PC stores current instruction” | confused with CIR | PC stores address of next instruction |
| CIR | “CIR stores data” | too vague | CIR stores current instruction being decoded/executed |
| CU | “CU controls computer” | vague | CU sends control signals and manages data flow through CPU |
| ALU | “ALU calculates” | partly correct but incomplete | ALU performs arithmetic and logic operations |
| FDE | “fetch, decode, execute” only | no process detail | mention PC, MAR, RAM, MDR, CIR, CU, instruction set |
| Core/cache/clock | “more = faster” | no expansion | explain simultaneous instructions / per second / faster than RAM |
| Instruction set | “set of instructions” | incomplete | list of machine code commands processed by CPU |
| Embedded system | “small computer” | not the key point | built into a larger device to perform a dedicated function |
| Sensor system | “sensor sends data and actuator works” | omits the comparison and feedback | sensor → ADC if the signal is analogue → microprocessor compares with preset value → actuator → measure again |
| Monitoring vs control | “monitoring controls the system” | wrong | monitoring records / warns; control changes physical condition |
| ADC/DAC | “ADC changes data” | too vague | ADC converts analogue sensor data into digital data |
| RAM | “stores data” | too generic | stores data/instructions/software currently in use; volatile; directly accessed by CPU |
| ROM | “stores data permanently” | too generic | stores BIOS / bootloader / firmware / start-up instructions; non-volatile |
| Virtual memory | “extra RAM” | inaccurate | part of secondary storage used as extension to RAM |
| SSD | “faster storage” | not enough | no moving parts; flash memory; transistors; NAND/NOR; control/floating gates |
| Optical storage | “uses laser” | incomplete | laser reads pits and lands that represent binary values |
| Cloud storage | “stored online” | too vague | stored on remote servers and accessed through a network / internet |
| MAC vs IP | “both identify device” | not precise | MAC identifies NIC/device; IP identifies network location |
| Router | “connects devices” | closer to switch | router forwards packets between networks using IP addresses |


---

## Targeted Syllabus Drill

1. State the role of the CPU and define a microprocessor. **[2]**
2. Explain how a higher clock speed can improve CPU performance and state one reason why it does not guarantee that every program completes proportionally faster. **[2]**
3. Define an instruction set and explain how the control unit uses it during decoding. **[2]**
4. Select a suitable output device for each task and explain how it works. A cinema needs a projector that uses microscopic mirrors. A designer needs a physical prototype from a digital model. A greenhouse controller must open a vent automatically. **[6]**
5. A research team needs to measure how loud a pump is, check whether a water sample is acidic and detect sudden changes in the speed of a moving platform. Choose a sensor for each task and state what it measures. **[6]**
6. Explain why RAM and ROM are primary storage and why a computer needs both. **[4]**
7. Describe how an HDD, an optical disc and solid-state flash memory store or read data. **[6]**
8. Explain the purpose and structure of a MAC address, including when it is assigned. **[3]**
9. Explain the purpose of an IP address, distinguish static from dynamic allocation, and give one structural difference between IPv4 and IPv6. **[4]**
10. In a simple CPU, `PC = 40` and `ACC = 7`. Location 40 contains `ADD 90`, which adds the value at address 90 to the accumulator. Location 90 contains `5`. Trace fetch, decode and execution, naming the registers, units and three buses used. Give the final PC and ACC. Each instruction occupies one location. **[8]**
11. A museum needs to scan flat letters and capture the shape of sculptures for replica models. Select a type of scanner for each task and explain what it captures. **[4]**
12. Select a sensor to decide when dry soil needs watering and another to detect a tank nearing overflow. State the quantity each measures. **[4]**
13. A photographer saves one copy of a photograph locally and another in cloud storage. Distinguish where the copies are stored and how each is accessed. **[2]**
14. A visitor centre needs nine input devices. Choose a suitable device for each task and explain what it captures or how it detects the input. For (g)–(i), specify the touchscreen technology. **[18]**
    - (a) Read the parallel black bars and spaces on a souvenir label.
    - (b) Decode a square pattern with three large corner markers on a visitor pass.
    - (c) Take a colour photograph of a group outdoors.
    - (d) Record a spoken commentary for playback.
    - (e) Type an email address using physical keys.
    - (f) Move a pointer by sliding a handheld device across a desk. It tracks the surface using light.
    - (g) Register a signature when a plastic stylus presses on a flexible screen film.
    - (h) Detect a two-finger zoom on a glass screen that relies on conductive fingertips.
    - (i) Detect a finger just above a display using emitters and receivers in its frame.
15. Choose a sensor for each monitoring task and state the physical quantity or change detected. **[18]**
    - (a) Check how many litres of coolant pass a point each minute.
    - (b) Warn when the carbon dioxide concentration in a room becomes too high.
    - (c) Check how damp the air is inside a drying cabinet.
    - (d) Count boxes that break a beam from an infra-red emitter.
    - (e) Adjust a display as the room gets brighter or darker.
    - (f) Detect a magnet on a rotating wheel each time it passes a fixed point.
    - (g) Warn when a vehicle tyre is underinflated.
    - (h) Stop a robot as it approaches an obstacle without touching it.
    - (i) Check whether a vaccine refrigerator is within the range 2°C to 8°C.
16. For each installation, choose the output device that meets the requirement and explain how it produces the output. **[12]**
    - (a) A classroom needs a projector that uses panels rather than moving mirrors.
    - (b) A photographer wants a few colour prints from a printer with liquid ink cartridges.
    - (c) A school needs hundreds of worksheets from a printer with a toner cartridge.
    - (d) A shop needs a flat monitor with a backlight behind the image-forming layer.
    - (e) A stadium needs a scoreboard whose individual points of light form the image directly.
    - (f) A station needs passengers to hear recorded announcements.

### Targeted Syllabus Drill Answers

1. The CPU processes instructions and data so results can be produced **[1]**; a microprocessor is a CPU implemented on a single integrated-circuit chip **[1]**. **[2]**
2. At a higher clock speed the same number of clock cycles takes less time **[1]**; performance also depends on factors such as the task, number of cores, cache, memory and architecture **[1]**. **[2]**
3. An instruction set is the list of machine-code commands the CPU can process **[1]**; the control unit matches/decodes the current instruction using that set **[1]**. **[2]**
4. A DLP projector directs light with microscopic mirrors. A 3D printer builds the model layer by layer. An actuator such as a motor converts the control signal into movement of the vent. Give one mark per device and one for each linked explanation. **[6]**
5. An acoustic sensor measures sound level. A pH sensor measures acidity or alkalinity. An accelerometer measures acceleration. For each task, give one mark for the sensor and one for its measured quantity. **[6]**
6. Both are directly accessed by the CPU **[1]**; RAM provides volatile working storage for current programs/data **[1]**; ROM provides non-volatile start-up instructions/firmware **[1]**; both working data and retained start-up instructions are required **[1]**. **[4]**
7. HDD: magnetic fields on platter tracks/sectors, read/written by a head **[2]**; optical: laser distinguishes pits and lands **[2]**; flash: charge is stored using transistor cells with control/floating gates using NAND or NOR technology **[2]**. **[6]**
8. A MAC address identifies the network interface **[1]**; it is assigned at manufacture and normally written in hexadecimal **[1]**; it contains a manufacturer code and serial/unique device code **[1]**. **[3]**
9. An IP address identifies a network location and is used for routing **[1]**; static remains fixed while dynamic can change/is assigned automatically **[1]**; IPv4 is 32-bit/four denary groups whereas IPv6 is 128-bit/eight hexadecimal groups **[2]**. **[4]**
10. The PC supplies `40` to the MAR **[1]**. The address bus carries 40 and the control bus carries a read signal **[1]**. The instruction travels back on the data bus to the MDR and on to the CIR **[1]**. The PC advances to `41` **[1]**. The CU decodes ADD and identifies the operand address 90 **[1]**. The MAR takes 90 and a second memory read returns 5 to the MDR **[1]**. The ALU adds 5 to the old ACC value 7 **[1]**. The ACC now holds `12` **[1]**. **[8]**
11. A 2D scanner **[1]** captures the text and layout of each page as an image **[1]**. A 3D scanner **[1]** captures surface coordinates to reconstruct the sculpture's shape **[1]**. **[4]**
12. A soil moisture sensor **[1]** measures water content in the soil **[1]**. A level sensor **[1]** measures the height of the water in the tank **[1]**. **[4]**
13. The local copy is on the photographer's own drive and can be opened directly **[1]**. The cloud copy is on remote servers and is retrieved over a network **[1]**. **[2]**
14. For each task, give one mark for the device or touchscreen type and one for the linked explanation. **[18]**
    - (a) A barcode scanner decodes the bars and spaces to obtain the product code.
    - (b) A QR code scanner decodes the two-dimensional pattern to read the pass data.
    - (c) A digital camera captures the scene as an image made of pixels.
    - (d) A microphone converts the sound waves of speech into an electrical signal.
    - (e) A keyboard sends key codes as the address is typed.
    - (f) An optical mouse uses changes in reflected light to track movement across the desk.
    - (g) A resistive touchscreen uses pressure to make conducting layers meet at the touch position.
    - (h) A capacitive touchscreen detects changes in capacitance at both finger positions.
    - (i) An infra-red touchscreen locates the touch from the beams interrupted across the screen.
15. For each task, give one mark for a suitable sensor and one for the matching measurement. Accept equivalent technologies with a valid explanation. **[18]**
    - (a) Flow sensor — volume of coolant passing per unit time.
    - (b) Gas sensor — concentration of carbon dioxide in the air.
    - (c) Humidity sensor — water vapour in the air, for example relative humidity.
    - (d) Infra-red sensor — interruption of the infra-red beam.
    - (e) Light sensor — ambient light level.
    - (f) Magnetic field sensor — change in field strength as the magnet passes.
    - (g) Pressure sensor — air pressure inside the tyre.
    - (h) Proximity sensor — presence or distance of a nearby object.
    - (i) Temperature sensor — air temperature inside the refrigerator.
16. Give one mark for each device and one for the linked explanation. **[12]**
    - (a) An LCD projector passes light through liquid-crystal panels to project the image.
    - (b) An inkjet printer sprays small droplets of ink onto the paper.
    - (c) A laser printer forms an image on a drum, transfers toner to the paper and fuses it with heat.
    - (d) An LCD screen uses liquid crystals to control how much light passes through each pixel.
    - (e) A direct-view LED screen uses light-emitting diodes as the pixels of the scoreboard.
    - (f) A speaker converts the electrical signal into sound waves.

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
1. State the purpose of the **program counter**. `[1]`
2. State the purpose of the **memory data register**. `[1]`
3. State one difference between RAM and ROM. `[1]`
4. Give two characteristics of an embedded system. `[2]`
5. State how an optical disc stores data and how the data is read. `[1]`
6. Give one difference between RAM and secondary storage. `[1]`
7. Give one feature of an SSD. `[1]`
8. State the purpose of a NIC. `[1]`
9. State one characteristic of an IPv6 address. `[1]`

## Quick Check Answers
1. Stores the address of the next instruction to be fetched.
2. Stores data immediately before it is written to RAM or immediately after it is read from RAM.
3. RAM is volatile and stores current programs/data; ROM is non-volatile and stores firmware/start-up instructions.
4. Any two: dedicated/single function; dedicated hardware; contains a microprocessor; not easily reprogrammed; built into larger device.
5. Data is represented by pits and lands / changes in reflectivity and is read using a laser.
6. RAM is directly accessed by the CPU / volatile; secondary storage is not directly accessed by CPU / non-volatile.
7. Any one: no moving parts; uses flash memory; uses semiconductor chips; uses NAND/NOR; uses transistors.
8. Allows a device to connect to a network / send and receive network data.
9. Any one: 128 bits; hexadecimal; separated by colons; eight groups; `::` can represent groups of zeros once.

---

## 20-Mark Exam Practice

**Total: 20 marks**
### Question 1｜CPU and FDE `[5]`
A CPU uses a Von Neumann architecture. Describe how the CPU fetches and decodes an instruction.

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points
+ To **fetch** an instruction, the CPU copies its address from the PC to the MAR. `[1]`
+ The CPU reads the instruction at that address in RAM into the MDR. `[1]`
+ The instruction is copied from the MDR to the CIR. `[1]`
+ During the fetch, the PC advances to the address of the next instruction. `[1]`
+ To **decode** the instruction, the control unit interprets the opcode in the CIR to determine which operation to perform. `[1]`

---

### Question 2｜CPU Performance `[4]`
Explain how increasing the number of cores and increasing the cache size can improve CPU performance.

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points
+ **More cores** can execute independent parts of a task at the same time `[1]`, so a task that can be split between cores may finish sooner `[1]`.
+ **A larger cache** can hold more frequently used data and instructions `[1]`, so the CPU may spend less time waiting for slower RAM accesses `[1]`.

---

### Question 3｜Control System `[4]`
A greenhouse uses a temperature sensor and a microprocessor to maintain a temperature of 20°C to 28°C inclusive. Describe the feedback loop, including how the system responds above and below this range.

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points
+ After any necessary analogue-to-digital conversion, the microprocessor compares the sensor reading with the stored limits of 20°C and 28°C. `[1]`
+ Above 28°C, the microprocessor signals an actuator to cool the greenhouse, for example by opening a vent. `[1]`
+ Below 20°C, it signals an actuator to warm the greenhouse, for example by switching on a heater. `[1]`
+ The sensor takes new readings so the microprocessor can stop heating or cooling when the temperature returns to the target range. `[1]`

---

### Question 4｜Virtual Memory `[3]`
Explain why virtual memory may be needed and describe how it is created and used.

<span id="question-4-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 4 Indicative Marking Points
+ The operating system reserves space on secondary storage, for example in a file or a dedicated partition. `[1]`
+ When the programs' pages cannot all fit in RAM, the operating system moves pages that are less in demand to that space to free RAM for current work. Give the need and the action for this mark. `[1]`
+ It transfers the pages back into RAM when they are needed again. `[1]`

---

### Question 5｜Network Hardware `[4]`
(a) Describe two features of a MAC address. `[2]`

(b) Explain how a router uses an IP address and a routing table to forward a packet. `[2]`

<span id="question-5-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 5 Indicative Marking Points
**(a)** Any two from:

+ It is represented in hexadecimal.
+ It is usually 48 bits / 12 hexadecimal digits.
+ It is written in six groups.
+ Groups are separated by colons / hyphens.
+ It contains manufacturer ID and unique device number.
+ It is static / cannot normally be changed.

**(b)** The router reads the destination IP address `[1]` and uses a matching routing-table entry to choose the next hop / outgoing interface `[1]`.

---

## Topic Review Checklist
### CPU
+ CPU processes instructions and data.
+ CU sends control signals and manages data flow.
+ ALU performs arithmetic and logic operations.
+ PC → address of next instruction.
+ MAR → memory address.
+ MDR → data/instruction from/to memory.
+ CIR → current instruction being decoded/executed.
+ ACC → interim results.

### FDE
PC → MAR → RAM → MDR → CIR → PC+1 → CU decodes → relevant component executes. For example, an addition uses the ALU and can store its result in the ACC.

### CPU Performance
+ More cores → more instructions simultaneously.
+ Higher clock speed → more clock pulses per second.
+ Larger cache → more frequently used data accessed faster than RAM.

### Sensors
Sensor → ADC only for analogue input → microprocessor compares with stored value → warn or signal an actuator if needed → repeat.

+ Acoustic sensor → measures sound level; microphone → captures sound data.
+ Magnetic-field sensor → detects the presence or strength of a magnetic field.
+ Touchscreens may be resistive, capacitive or infra-red.

### Required input and output devices
+ Optical mouse → reflected light detects movement.
+ Resistive / capacitive / infra-red touchscreen → pressure contact / capacitance change / interrupted beam grid.
+ DLP / LCD projector → microscopic mirrors / liquid-crystal panels form a large projected image.
+ LCD / LED screen → liquid crystals control light / light-emitting diodes provide the display light.
+ 3D printer → adds material layer by layer to create a physical object.

### Storage
+ RAM: volatile, current data/instructions/software, directly accessed by CPU.
+ ROM: non-volatile, BIOS/bootloader/firmware/start-up instructions.
+ SSD: no moving parts, flash memory, transistors, NAND/NOR, control/floating gates.
+ Optical: laser reads pits and lands.
+ Virtual memory: secondary storage used as extension to RAM.

### Network Hardware
+ NIC connects device to network.
+ MAC identifies NIC/device; usually 48-bit hexadecimal.
+ IP identifies network location; IPv4 = 32-bit, IPv6 = 128-bit.
+ Router forwards packets between networks using IP addresses.

---

## Final Revision Checklist

- [ ] I can trace FDE using the correct registers and buses.
- [ ] I can choose input/output devices, touchscreen types and sensors.
- [ ] I can explain magnetic, optical and solid-state operation.
- [ ] I can compare storage and identify NIC, MAC/IP and router roles.
- [ ] I can complete and self-mark both chapter practices.
