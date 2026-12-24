# AS 9618 Chapter 3: Hardware

<div class="chapter-meta"><strong>AS 9618 · Paper 1</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: computer components; memory and storage; logic gates and logic circuits.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


<span id="_3-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to classify hardware, compare storage, trace control and solve logic tasks.

### Classify hardware

<span lang="zh-CN">先判断设备是输入、输出、存储还是嵌入式系统的一部分。</span>

- An embedded system is built into a larger device for a specific task.
- Input devices capture data, while output devices present information or perform an action.
- Choose magnetic, optical or solid-state storage from capacity, speed, durability and cost.

**Exam cue:** Name the hardware and link its feature to the stated use.

### Compare memory and storage

<span lang="zh-CN">用易失性、速度、成本和用途建立比较。</span>

- RAM is volatile working memory, while ROM stores non-volatile instructions such as firmware.
- SRAM is faster and more expensive, while DRAM is denser and requires refreshing.
- PROM, EPROM and EEPROM differ in how stored instructions can be written or erased.

**Exam cue:** Give one paired difference and its consequence for use.

### Trace monitoring and control

<span lang="zh-CN">按传感器、处理器、输出和反馈描述完整控制循环。</span>

- A sensor measures a physical property and sends data to a processor.
- The processor compares the data with stored values and sends an output signal.
- An actuator changes the system, allowing later sensor readings to provide feedback.

**Exam cue:** Apply each stage to the named system and measurement.

### Build logic answers

<span lang="zh-CN">在逻辑表达式、真值表和电路之间逐步转换。</span>

- Recognise NOT, AND, OR, NAND, NOR and XOR gates from symbols or behaviour.
- Evaluate each input combination systematically to complete a truth table.
- Translate between a logic expression, gate circuit and required output condition.

**Exam cue:** Show intermediate outputs so a single error does not corrupt the whole answer.

---

## Syllabus Map

| Syllabus area | What to know | Revision priority |
| --- | --- | --- |
| 3.1 Computers and their components | Input/output/storage devices, embedded systems, main memory, secondary/removable storage, buffers, monitoring/control | Very high |
| 3.2 Logic Gates and Logic Circuits | Logic gate symbols, truth tables, logic expressions, logic circuits | Very high |

---

## 3.1 Computers and Their Components

### Embedded systems

Sources: [9618/12 · October/November 2023 · Q1(c)(i), Q1(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=3); [9618/11 · October/November 2023 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=10); [9618/12 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=3); [9618/11 · May/June 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=3).

#### Definition

> An embedded system is a computer system built into a larger device, designed to perform a specific / dedicated task.

<span lang="zh-CN">中文理解</span>：
<span lang="zh-CN">嵌入式系统不是一台</span>“<span lang="zh-CN">通用电脑</span>”，<span lang="zh-CN">而是放在某个设备里面</span>，<span lang="zh-CN">只负责几个固定任务</span>。<span lang="zh-CN">比如</span> smart doorbell、washing machine、car braking system、microwave controller。

#### Key exam terms

+ **built into a larger device**
+ **specific task**
+ **dedicated hardware**
+ **dedicated software / firmware**
+ **limited processing requirements**
+ **limited functionality**

#### Good answer structure

> The device is an embedded system because the processor, memory and software are built into the device and are dedicated to a specific task, such as detecting motion / recording video / controlling the device.

#### Benefits of embedded systems

| Benefit | Why it follows from the design |
| --- | --- |
| efficient and responsive | hardware and firmware are optimised for a small set of known tasks |
| compact | only the processing, memory and interfaces needed by the device are included |
| low power | limited, specialised hardware can consume less energy than a general-purpose computer |
| reliable | fewer unrelated programs and user changes reduce possible failure paths |
| lower unit cost | mass-produced devices need only sufficient processing and memory for the dedicated task |

Do not claim that every embedded system is cheap, small or low-power. Link the benefit to the named device and its dedicated workload.

#### Drawbacks of embedded systems

| Drawback | Exam-style explanation |
| --- | --- |
| difficult to update | firmware cannot be easily changed by the user |
| difficult to repair | troubleshooting may need a specialist |
| limited functionality | designed for one task, not easily adapted |
| may become e-waste | faulty/outdated devices are often thrown away |
| security issue | if not updated, vulnerabilities may remain |

#### Common weak answer

> It is small and cheap.

This may be true in some cases, but it does not prove “embedded”. Use **specific task / built-in / dedicated**.

---

### Input, output and storage devices

A complete computer system needs devices for **input**, **output** and **storage**. It also needs **primary storage** for data and instructions currently in use and **secondary storage** for non-volatile, long-term retention. Removable secondary storage, such as an optical disc or USB flash drive, can transfer data physically between systems or provide offline backup; an internal HDD or SSD is normally fixed inside the computer.

#### Input devices

| Device | Data captured |
| --- | --- |
| Keyboard | key presses / text |
| Mouse / touchpad | pointer movement / selection |
| Camera | image / video |
| Microphone | sound |
| Scanner | image of a document |
| Sensor | physical measurement from environment |

#### Output devices

| Device | Output |
| --- | --- |
| Monitor / screen | visual output |
| Speaker | sound |
| Printer | hard copy |
| Actuator | physical movement / action |
| Light / LED | visual signal |

#### Principal operations of required input and output devices

##### Laser printer

Sources: [9608/13 · May/June 2020 · Q2(a) (published, not sat)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9608_s20_ms_13.pdf#page=3).

Supplementary detail: [HP: toner transfer and fusing](https://www.hp.com/in-en/tech-takes/printers/explainer/how-laser-jet-printers-work-science-mechanics.html).

1. A **laser beam** is directed by a **rotating mirror** across a photosensitive drum, changing its **electrostatic charge** to form the image.
2. **Toner** adheres to the image and transfers to the paper.
3. Heated rollers apply pressure to fuse the toner to the paper.

##### 3D printer

Sources: [9618/11 · October/November 2025 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=15); [9618/11 · October/November 2023 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=9).

1. Software uses a **CAD / 3D model** to define successive layers.
2. The printer builds the object **additively, layer by layer**, starting at the base; the head/platform moves to position each layer.
3. Describe the specified process: **FDM** extrudes heated material through a nozzle; **SLA** cures liquid resin with UV light; **SLS** uses a laser to fuse powder. Do not combine these into one printer mechanism.

##### Microphone

Sources: [9618/12 · October/November 2021 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w21_ms_12.pdf#page=4).

1. Incoming sound makes a **diaphragm** vibrate.
2. In a dynamic microphone, this moves a coil relative to a magnet, inducing a changing electrical signal. A condenser microphone instead changes capacitance.
3. The microphone output is analogue. An **ADC** is a separate conversion stage when digital recording is required.

##### Speaker

Sources: [9608/12 · October/November 2019 · Q6(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9608_w19_ms_12.pdf#page=8).

1. A changing electrical current in a coil produces a changing magnetic field.
2. The coil interacts with a permanent magnet; attraction and repulsion move the attached diaphragm.
3. The vibrating diaphragm moves the surrounding air, producing sound. A **DAC** is a separate stage when the source is digital.

##### Touchscreen

Sources: [9618/12 · October/November 2025 · Q8(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=10); [9618/13 · May/June 2023 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=5); [9618/13 · May/June 2024 · Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=8).

- **Resistive:** pressure brings two conducting layers into contact, completing a circuit.
- **Capacitive:** a finger changes the capacitance / measured electrical signal of the sensing layer.
- **Infrared:** the touch interrupts beams crossing the screen.

The controller calculates the touch **coordinates**, sends them to the processor, and identifies the selected screen item. Use the mechanism named in the question.

##### Virtual reality headset

Sources: [9618/12 · May/June 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=4).

Related application sources: [9618/13 · October/November 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=7); [9618/13 · October/November 2023 · Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=8). These questions use a VR headset as the context for EEPROM and connection ports; they do not assess how the headset works. In the reviewed 2023–2025 AS papers, Q2(a) above is the only direct headset-operation question located.

1. One or two displays and lenses present the images; speakers provide sound.
2. A **gyroscope** detects orientation and an **accelerometer** detects movement / acceleration. Cameras may track the eyes.
3. The computer uses this input to update the displayed viewpoint as the user moves.

#### Principal-operation drill

- A printer leaves loose toner on a page: the missing final operation is **heating and pressure in the fuser**.
- A recorded waveform contains only analogue voltages: the microphone signal still needs **analogue-to-digital conversion**.
- A VR image does not follow a head turn: the system must read its **orientation sensors** and render a new viewpoint.

#### Storage devices

| Device type | Examples | Main idea |
| --- | --- | --- |
| Magnetic | HDD | uses magnetised areas on platters |
| Optical | CD / DVD / Blu-ray | uses laser and reflective surface |
| Solid-state | SSD / flash drive | uses electronic circuits, no moving parts |

---

### Sensors

Sources: [9618/13 · May/June 2024 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=8); [9618/11 · May/June 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=7); [9618/11 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=8); [9618/11 · October/November 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=9); [9618/12 · October/November 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=10).

#### Common sensors and uses

| Scenario | Suitable sensor | Why |
| --- | --- | --- |
| Door is open / closed | contact / magnetic sensor | detects whether contact is broken |
| Light level is low | light sensor | measures brightness / light intensity |
| Person detected nearby | infrared / motion / proximity sensor | detects movement or distance |
| Item removed from shelf | pressure sensor | detects change in weight / pressure |
| Beam broken by object | infrared sensor | detects interruption of beam |
| Temperature changes | temperature sensor | measures heat / temperature |
| Sound level too high | sound sensor / microphone | detects sound amplitude |

#### Exam answer pattern

> A **pressure sensor** can be used because when the item is removed, the pressure / weight on the shelf decreases. The system can use this change to identify that an item has been taken.

---

### Monitoring systems vs control systems

Sources: [9618/11 · May/June 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=3); [9618/11 · October/November 2025 · Q9](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=14); [9618/12 · October/November 2025 · Q11](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=11); [9618/11 · October/November 2024 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=8); [9618/12 · October/November 2024 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=10).

#### Monitoring system

> A monitoring system collects data from sensors and may store, display or transmit the data, but it does not automatically change the environment being measured.

#### Control system

> A control system processes sensor input and automatically drives an actuator to change the system. In a feedback system, that change affects later sensor readings, which are used to adjust the output.

#### Key difference

| Type | What happens |
| --- | --- |
| Monitoring | sensor data is observed, stored or reported; a warning alone need not change the measured condition |
| Control | the processed input changes the system automatically; feedback affects subsequent input |

#### Exam-style wording

> Identify what the output changes and whether it affects subsequent sensor input. An alarm or warning light can be part of **monitoring**: the output alone does not prove control. A controller that applies brakes and then measures the changed distance uses **feedback**.

Some questions accept either classification when justified by the stated behaviour: the video-doorbell question in May/June 2024 is one example. Explain the mechanism instead of classifying solely by the device name.

#### Common mistake

| Student writes | Why weak |
| --- | --- |
| “It has sensors, so it is monitoring.” | Control systems also use sensors. |
| “It has output, so it is control.” | A warning is still output. Explain the automatic action and, where relevant, feedback. |
| “It analyses data.” | Both monitoring and control may process data. |

---

### Actuators

Sources: [9618/12 · October/November 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=3); [9618/11 · October/November 2025 · Q9](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=14); [9618/12 · October/November 2025 · Q11](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=11).

#### Definition

> An actuator is an output device that converts a control signal into physical movement or action.

#### Examples

| Actuator / output | Action |
| --- | --- |
| motor | opens door / turns fan |
| heater | increases temperature |
| valve | controls water/gas flow |

A speaker or indicator can report a warning in a monitoring system. Its presence does not establish feedback control.

---

### Buffers

Sources: [9618/11 · October/November 2024 · Q3(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=6); [9618/12 · May/June 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=4); [9618/13 · October/November 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=3); [9618/11 · May/June 2025 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=5); [9618/13 · October/November 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=7).

#### Definition

> A buffer is an area of memory used to temporarily store data while it is being transferred between devices or processes.

#### Why buffers are used

For a printer, the processor places data in the buffer and can continue other work while the slower printer uses it. When more data is needed, the printer can raise an **interrupt** so the buffer is refilled.

Buffers are used when:

+ devices work at different speeds
+ data arrives faster than it can be processed
+ data must be written in blocks
+ streaming needs temporary data before playback

#### Exam-style answer

> The buffer temporarily stores data because the sending device and receiving device work at different speeds. Data can be stored in the buffer until the receiving device is ready to process / write / display it.

#### Examples

| Scenario | Buffer use |
| --- | --- |
| Writing to optical disc | stores data until the disc writer is ready |
| Video streaming | stores received video data before it is displayed |
| Sensor system | stores readings until processor can process them |
| Printer | stores print data while printer prints slowly |

#### Common mistake

> A buffer stores data permanently.

Wrong. A buffer is **temporary storage**.

---

## Memory

### RAM and ROM

Sources: [9618/11 · October/November 2025 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=10); [9618/11 · May/June 2023 · Q4(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=7); [9618/13 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=3); [9618/11 · May/June 2024 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=3).

| Feature | RAM | ROM |
| --- | --- | --- |
| Full name | Random Access Memory | Read Only Memory |
| Volatile? | volatile | non-volatile |
| Stores | current data, instructions, running programs | firmware, bootstrap/start-up instructions |
| Can be changed? | read/write | normally read-only / difficult to change |
| Used for | active processing | start-up and fixed instructions |

#### RAM Exam-style phrasing

+ **currently running data and instructions**
+ **programs in use**
+ **volatile**
+ **faster access than secondary storage**
+ **more RAM reduces need for virtual memory**

#### ROM Exam-style phrasing

+ **firmware**
+ **bootstrap program**
+ **start-up instructions**
+ **non-volatile**
+ **retains contents without power**

---

### Effect of RAM on performance

Sources: [9618/11 · May/June 2025 · Q6(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=10); [9618/12 · May/June 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=7); [9618/11 · October/November 2023 · Q5(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=8).

#### Good answer

> More RAM allows more currently running data and instructions to be stored in main memory. This reduces the need to use virtual memory or fetch data from slower secondary storage, so there is less delay / latency.

#### Weak answer

> More RAM makes the computer faster.

This is too vague. Say **why**.

---

### SRAM vs DRAM

Sources: [9618/11 · October/November 2025 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=10); [9618/13 · October/November 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=3); [9618/13 · October/November 2023 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=7); [9618/12 · October/November 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=4); [9618/11 · October/November 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=9).

| Feature | SRAM | DRAM |
| --- | --- | --- |
| Full name | Static RAM | Dynamic RAM |
| Storage mechanism | flip-flop / transistor circuit | charge in a capacitor controlled by a transistor |
| Refresh needed? | no refresh while powered | charge leaks, so periodic refresh is needed |
| Speed | faster | slower |
| Cost | more expensive | cheaper |
| Density | lower density | higher density |
| Common use | cache memory | main memory |

#### DRAM advantages

+ cheaper to manufacture
+ higher density per chip
+ can store more data per chip

#### DRAM disadvantages

+ needs refreshing
+ slower than SRAM
+ more power may be used due to refreshing

#### SRAM advantages

+ faster access
+ no refresh needed
+ suitable for cache

#### SRAM disadvantages

+ expensive
+ lower storage density

---

### PROM, EPROM and EEPROM

Sources: [9618/12 · May/June 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=4); [9618/13 · October/November 2025 · Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=7); [9618/12 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=4); [9618/13 · October/November 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=7).

| Memory type | Meaning | Key point |
| --- | --- | --- |
| PROM | Programmable ROM | programmed once only |
| EPROM | Erasable Programmable ROM | erased using ultraviolet light |
| EEPROM | Electrically Erasable Programmable ROM | erased/written using electrical signals |

#### EPROM vs EEPROM

| EPROM | EEPROM |
| --- | --- |
| erased using ultraviolet light | erased using electrical signal |
| often must be removed from circuit | can usually remain in circuit |
| usually erases all data | can erase selected parts |
| less convenient | more convenient |

---

## Secondary Storage

### Magnetic hard disk

Sources: [9618/11 · May/June 2025 · Q6(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=10); [9618/13 · October/November 2025 · Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=12); [9618/11 · May/June 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=7).

#### Principal operation

- Magnetisable **platters** rotate on a **spindle**.
- An arm positions the **read/write head** over the required surface area.
- Binary data is represented by magnetic states; reading detects the changing **magnetic field** as an electrical signal.

The 2025 source question assesses **four missing terms for four marks**.

#### Key exam terms

+ **platters**
+ **spindle**
+ **read/write head**
+ **magnetic field**
+ **magnetised surface**
+ **rotates at high speed**

#### Advantages

+ large capacity
+ low cost per GB
+ low cost for large video files; repeated continuous recording can favour an HDD over flash storage

#### Disadvantages

+ moving parts
+ slower than SSD
+ can be damaged by shock
+ more power/noise/heat

---

### Optical storage

Sources: [9618/11 · October/November 2024 · Q3(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=6).

#### Principal operation

1. The disc spins while an optical head directs a **laser** along a spiral track.
2. **Pits and lands / areas of different reflectivity** affect the returning light.
3. A detector reads these differences and the drive interprets them as binary data.
4. Writing uses a laser to alter a writable recording layer; describe the disc type given in the question.

#### Key exam terms

+ **laser**
+ **reflected light**
+ **pits and lands**
+ **sensor detects reflection**
+ **binary data**

#### Buffer with optical disc

> A buffer stores data temporarily before it is written to the optical disc because the computer may send data faster than the disc can write it.

---

### Solid-state storage / flash memory

Sources: [9618/11 · May/June 2024 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=4); [9618/13 · October/November 2025 · Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=12); [9618/11 · May/June 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=7).

#### Principal operation

1. Each memory cell contains a control gate and an electrically isolated floating gate.
2. An applied voltage adds or removes electrons from the floating gate.
3. The stored charge changes whether current can pass through the transistor.
4. The controller interprets the resulting electrical state as stored binary data.
5. The trapped charge remains when power is removed, so the storage is non-volatile.

#### Key features

+ no moving parts
+ faster access than magnetic storage
+ more durable
+ silent
+ lower power use
+ more expensive per GB

#### Flash memory gate terms

| Term | Meaning |
| --- | --- |
| NAND / NOR gates | used to create solid-state memory devices |
| floating gate | retains electrons without power |
| control gate | allows or stops current from passing |
| cell | stores a bit / value |

#### Exam-style wording

> Flash memory is non-volatile because the floating gate can retain electrons even when power is removed.

---

## Chapter 4 Cross-Reference

USB, HDMI, VGA and processor-performance factors belong to syllabus section 4.1. Revise their operation and comparisons in [Chapter 4 — Processor Fundamentals](chapter-4.md#peripheral-ports). This chapter uses them only when a device scenario needs a connection; it does not duplicate the Chapter 4 teaching.

---

## 3.2 Logic Gates and Logic Circuits

Sources: [9618/12 · May/June 2024 · Q1(a), Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=3); [9618/13 · October/November 2024 · Q1(a), Q1(b), Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=3); [9618/12 · October/November 2023 · Q4(a), Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=5); [9618/11 · October/November 2025 · Q3(a), Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=7); [9618/11 · May/June 2025 · Q1(a), Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=4).

### Basic gates

The standard logic-gate symbols must be recognised and drawn accurately, including the inversion circle used by NOT, NAND and NOR.

![Standard symbols for NOT, AND, OR, NAND, NOR and XOR gates](../assets/logic-gates.svg)

| Gate | Meaning | Output is 1 when... |
| --- | --- | --- |
| NOT | inversion | input is 0 |
| AND | both conditions | both inputs are 1 |
| OR | at least one | one or both inputs are 1 |
| NAND | NOT AND | not both inputs are 1 |
| NOR | NOT OR | both inputs are 0 |
| XOR | exclusive OR | inputs are different |

---

### Truth tables

#### NOT

| A | X |
| --- | --- |
| 0 | 1 |
| 1 | 0 |

#### AND

| A | B | X |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

#### OR

| A | B | X |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

#### NAND

| A | B | X |
| --- | --- | --- |
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

#### NOR

| A | B | X |
| --- | --- | --- |
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

#### XOR

| A | B | X |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

---

### Writing logic expressions from a circuit

Trace each path to the output. Write down the signal at each gate before substituting it into the expression for the next gate.

### Official Conversion Matrix

Practise deriving circuits, expressions and truth tables from the other representations. Turning a circuit, expression or truth table back into a problem statement is useful extension work.

| Starting representation | Required output | Reliable method |
| --- | --- | --- |
| problem statement | logic circuit | identify each condition, write its gate operation, then connect gates in dependency order |
| problem statement | logic expression | translate words such as both, either and not into bracketed Boolean operations |
| problem statement | truth table | list every input combination, then apply the stated output condition |
| logic circuit | logic expression | label intermediate outputs and combine them from inputs to output |
| logic circuit | truth table | evaluate every gate in a separate working column for every input row |
| logic expression | logic circuit | draw one gate for each operation, respecting brackets and NOT first |
| logic expression | truth table | add working columns for each sub-expression |
| truth table | logic expression | write one AND term for each output-1 row, negate zero inputs, then OR the terms |
| truth table | logic circuit | derive the expression, then implement each term and the final OR with gates |

**Extension practice** — turn a representation into a problem statement.

| Starting representation | Prompt |
| --- | --- |
| logic circuit | Explain when the intermediate outputs make the final gate output 1. |
| logic expression | Read the brackets from the inside out and describe the output condition in words. |
| truth table | Describe exactly the rows for which the output is 1. |

#### Worked conversion from a problem statement

A warning sounds when the system is armed (`A = 1`) and either a door is open (`D = 1`) or motion is detected (`M = 1`).

- expression: `W = A AND (D OR M)`
- circuit: feed `D` and `M` into OR, then feed that result and `A` into AND
- truth table: evaluate `D OR M` first; `W` is 1 only in rows `101`, `110` and `111` when inputs are ordered `A,D,M`

#### Worked conversion from a truth table

If a two-input truth table has output 1 only for `A,B = 0,1` and `1,0`, its problem statement is “the output is 1 when the inputs differ”. Its expression is `(NOT A AND B) OR (A AND NOT B)`, which is equivalent to `A XOR B`; the circuit can therefore use one XOR gate.

#### Method

1. Label each gate output.
2. Work from left to right.
3. Write the expression for each intermediate output.
4. Combine carefully using brackets.
5. Do not ignore NOT bubbles.

#### Example

Read this circuit from left to right.

```text
B ── NOT ──┐
           OR ──┐
C ─────────┘    AND ── X
A ──────────────┘
```

The first gate inverts `B`. The OR gate then gives `NOT B OR C`. Combine this with `A` at the final gate.

```text
X = A AND (NOT B OR C)
```

or in symbolic form:

```text
X = A . (B̅ + C)
```

#### Exam-style wording

Word-form Boolean expressions can be written as:

+ `A AND B`
+ `A OR NOT B`
+ `(A XOR B) NAND C`

---

### Completing truth tables for complex expressions

Example:

```text
X = (A OR B) XOR (B OR C)
```

Recommended working columns:

| A | B | C | A OR B | B OR C | X |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 | 0 |

#### Common method error

Students often calculate `XOR` as normal `OR`.
Remember:

```text
XOR = 1 only when inputs are different
```

---

### Drawing logic circuits from expressions

#### Method

For:

```text
X = (A AND B) OR (NOT C)
```

Draw:

1. A and B into AND gate.
2. C into NOT gate.
3. Outputs of AND and NOT into OR gate.
4. Output is X.

#### Exam warning

+ Use the correct gate symbol.
+ Connect all inputs.
+ Put NOT before the correct variable.
+ Use brackets to decide gate order.

---

## Key exam terms

### Embedded systems

+ built into a larger device
+ dedicated task
+ specific task
+ dedicated processor / memory / software
+ limited functionality
+ firmware difficult to update
+ specialist repair

### Sensors and control

+ sensor detects / measures
+ data is input to processor
+ processor compares with stored value
+ signal sent to output device / actuator
+ changes the environment / system
+ monitoring does not affect input/environment

### Memory

+ RAM stores current data and instructions
+ volatile
+ ROM stores firmware / bootstrap / start-up instructions
+ non-volatile
+ SRAM faster / more expensive / no refresh
+ DRAM cheaper / higher density / needs refresh

### Storage

+ magnetic platters
+ spindle
+ read/write head
+ magnetic field
+ laser
+ reflected light
+ pits and lands
+ floating gate
+ control gate
+ NAND / NOR

### Buffers

+ temporary storage
+ different speeds
+ stores data until device/process is ready
+ prevents data loss / reduces waiting

### Logic

+ AND / OR / NOT / NAND / NOR / XOR
+ NOT means invert
+ XOR means inputs are different
+ truth table
+ intermediate working columns
+ brackets show order

---

## Topic-Specific Common Confusions

| Mistake | Why it is weak | Correct version |
| --- | --- | --- |
| “Embedded system is a small computer.” | Too vague | built into a larger device and performs a specific task |
| “RAM stores files permanently.” | RAM is volatile | RAM stores current data/instructions while in use |
| “ROM is same as RAM but cannot be changed.” | Not enough | ROM is non-volatile and stores firmware/start-up instructions |
| “DRAM is better because it has dynamic.” | Meaningless | DRAM is cheaper/higher density but needs refresh and is slower |
| “Buffer speeds up the computer.” | Too vague | buffer stores data temporarily when devices work at different speeds |
| “Monitoring system controls sensors.” | Wrong | monitoring collects/stores/displays data; control changes environment |
| “XOR is same as OR.” | Wrong truth table | XOR outputs 1 only when inputs are different |
| Missing brackets in logic expression | Can change meaning | write brackets around each sub-expression |
| “SSD stores data magnetically.” | Wrong storage principle | SSD uses flash memory/electronic circuits |
| “Optical disc uses magnetism.” | Wrong | optical disc uses laser/reflected light |

---

## Scenario Answer Bank

### Embedded smart doorbell

> This is an embedded system because the processor, memory and software are built into the doorbell and are dedicated to specific tasks such as motion detection, video recording and sending notifications. It is not a general-purpose computer.

### Security light system

> This is a control system because sensor readings are processed and used to send a signal to turn on the floodlight. The output changes the environment by increasing the light level.

### Temperature monitoring system

> This is a monitoring system if it only records or displays the temperature readings. It becomes a control system if the processor uses the readings to switch on a fan/heater through an actuator.

### Buffer for optical writing

> The buffer temporarily stores data before it is written to the optical disc because the computer may send data faster than the disc writer can write it. The data remains in the buffer until the writer is ready.

### More RAM

> More RAM allows more currently running programs, data and instructions to be stored in main memory. This reduces the need to use virtual memory or access slower secondary storage, reducing delay.

### Sensor on shop shelf

> A pressure sensor can detect that the pressure/weight on the shelf has decreased when an item is removed. This data is sent to the system so it can identify the item taken.

### Logic expression answer

> Work from left to right. Give each gate an intermediate expression, then combine them with brackets. For example: `X = (A AND NOT B) OR C`.

---

## Process Diagram

```mermaid
flowchart TD
A[Physical change in environment] --> B[Sensor detects measurement]
B --> C[Analogue/digital data sent to processor]
C --> D{Does the system send a signal<br/>to an actuator?}
D -- No --> E[Store, display or transmit data<br/>monitoring system]
D -- Yes --> F[Actuator changes the environment<br/>control system]
F --> B
```

---

## Logic Circuit Working Process

```mermaid
flowchart LR
A[Read circuit / expression] --> B[Add intermediate labels]
B --> C[Apply NOT first]
C --> D[Apply AND / OR / NAND / NOR / XOR]
D --> E[Use brackets]
E --> F[Complete truth table rows]
F --> G[Check XOR and NOT carefully]
```

---

---

## Targeted Syllabus Drill

1. Explain why a computer system needs input devices, output devices, primary memory, secondary storage and removable storage. **[5]**
2. State the principal operation of each device: laser printer, 3D printer, microphone, speaker, hard disk drive, solid-state drive, optical disc reader/writer, touchscreen and virtual-reality headset. **[9]**
3. Compare RAM and ROM and give a use of each. Then select SRAM or DRAM for CPU cache and for main memory, justifying both choices. **[8]**
4. Distinguish monitoring from control. Design a control loop that uses one of temperature, pressure, infra-red or sound sensing; include input, comparison, feedback and an actuator. State a suitable monitoring-only use for a different sensor from the list. **[8]**
5. For NOT, AND, OR, NAND, NOR and XOR, describe when the output is 1, draw the symbol and construct the truth table. Use inputs `0, 1` for NOT and rows `00, 01, 10, 11` for the other gates. **[12]**
6. For `Q = (A AND NOT B) OR C`, draw the logic circuit. Complete its truth table for all eight input combinations, including columns for `NOT B` and `Y = A AND NOT B`. Explain when `Q` differs from `C`. **[10]**
7. Read the circuit below. Write expressions for `X` and `Q`, then construct the truth table for `A, B, C, X, Q` in binary input order. Explain when `Q` follows `C` and when it inverts `C`, using both gates in your reasoning. **[10]**

   ![Inputs A and B feed a curved gate with an output bubble at X. X and C feed a curved gate with an extra input curve, producing Q.](../assets/as-gate-trace.svg)

### Targeted Syllabus Drill Answers

1. Input devices capture data/instructions **[1]**; output devices present information or cause a physical effect **[1]**; primary memory holds instructions/data directly in use by the processor **[1]**; secondary storage retains programs/data without power **[1]**; removable storage allows data to be transported, transferred or kept separately for backup **[1]**. **[5]**
2. Laser printer: electrostatic drum attracts toner, which is transferred and fused to paper **[1]**. 3D printer: deposits/cures material in successive layers from a digital model **[1]**. Microphone: a transducer turns sound vibration into an electrical signal for digitisation **[1]**. Speaker: a varying electrical signal moves a cone/diaphragm to create sound waves **[1]**. HDD: a moving head magnetises/senses areas on rotating platters **[1]**. SSD: a controller stores and senses charge states in flash-memory cells **[1]**. Optical reader/writer: a laser senses reflection changes when reading and changes a recording layer when writing **[1]**. Touchscreen: a sensor grid detects a touch position and sends its coordinates/input **[1]**. VR headset: separate displays create a stereoscopic view and motion sensors update the rendered viewpoint **[1]**. **[9]**
3. RAM is volatile read/write working memory; ROM is non-volatile memory normally used for fixed start-up/firmware instructions **[4]**. SRAM uses flip-flop cells, is fast and does not require refresh, so it suits cache despite higher cost/lower density **[2]**. DRAM stores charge in capacitors and requires refresh, but is denser/cheaper, so it suits larger main memory **[2]**. **[8]**
4. Monitoring collects/records readings and may alert a user; control also changes the process automatically **[2]**. Example: a temperature sensor supplies a reading **[1]**; the controller compares it with a target **[1]**; it drives a heater/fan actuator **[1]**; a later sensor reading provides feedback so the output can be adjusted **[1]**. A different valid monitoring example, such as a microphone recording noise level, a pressure sensor logging pipe pressure or an infra-red sensor logging occupancy, earns **[2]**. **[8]**
5. Each gate earns one mark for its output rule and one for the correct symbol with its complete output column. Check your drawings against the six symbols under Basic gates. **[12]**

   | Gate | Output is 1 when… | Output column |
   | --- | --- | --- |
   | NOT | the input is 0 | `10` |
   | AND | both inputs are 1 | `0001` |
   | OR | at least one input is 1 | `0111` |
   | NAND | at least one input is 0 | `1110` |
   | NOR | both inputs are 0 | `1000` |
   | XOR | the inputs differ | `0110` |

6. Invert `B` and combine it with `A` using AND **[1]**. Connect that output and `C` to OR **[1]**. Each of the last three columns earns one mark for its first four entries and one for its last four **[6]**. The AND output is high only for `A = 1, B = 0` **[1]**. It changes the output compared with `C` only when `C = 0`, at input `100` **[1]**. **[10]**

   ![B passes through NOT into AND with A. Its output Y feeds OR with C to give Q.](../assets/as-gate-solution.svg)

   | A | B | C | NOT B | Y | Q |
   |---:|---:|---:|---:|---:|---:|
   | 0 | 0 | 0 | 1 | 0 | 0 |
   | 0 | 0 | 1 | 1 | 0 | 1 |
   | 0 | 1 | 0 | 0 | 0 | 0 |
   | 0 | 1 | 1 | 0 | 0 | 1 |
   | 1 | 0 | 0 | 1 | 1 | 1 |
   | 1 | 0 | 1 | 1 | 1 | 1 |
   | 1 | 1 | 0 | 0 | 0 | 0 |
   | 1 | 1 | 1 | 0 | 0 | 1 |

7. `X = A NOR B` **[1]** and `Q = X XOR C` **[1]**. For inputs `000` to `111` the columns are `X = 11000000` and `Q = 10010101`. Each column earns one mark for its first four entries and one for its last four **[4]**. With both inputs low, NOR gives 1 **[1]**, so XOR inverts `C` **[1]**. If either input is high, NOR gives 0 **[1]**, so XOR passes `C` unchanged **[1]**. **[10]**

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

1. State one defining characteristic of an embedded system. [1]
2. Give one benefit and one drawback of an embedded system. [2]
3. State what RAM stores while a program is running. [1]
4. Give one difference between SRAM and DRAM. [1]
5. State how a microphone first converts sound into an electrical signal. [1]
6. Identify a suitable sensor to detect whether a door is open. [1]
7. State one difference between RAM and ROM. [1]
8. State how PROM, EPROM and EEPROM differ in whether and how they can be rewritten. [1]
9. State why a VR headset must track the user's head movement. [1]

## Quick Check Answers

1. Built into a larger device or performs a specific/dedicated task. [1]
2. One valid benefit, such as efficient/responsive, compact/low-power or reliable for its dedicated workload **[1]**; one valid drawback, such as difficult to upgrade/repair, limited flexibility, dependence on the whole device, or constrained processing/storage **[1]**. **[2]**
3. Current data and instructions / currently running programs [1].
4. SRAM is faster / more expensive / no refresh; DRAM is cheaper / higher density / needs refresh [1].
5. Sound waves vibrate a diaphragm / transducer, producing a changing analogue electrical signal [1].
6. Contact sensor / magnetic sensor [1].
7. RAM is volatile/read-write working memory; ROM is non-volatile and normally stores fixed firmware/start-up instructions [1].
8. PROM is programmed once, EPROM is erased with ultraviolet light and EEPROM is erased and rewritten electrically. All three required [1].
9. The processor must update the displayed viewpoint so it follows the user's orientation/movement [1].

---

## 20-Mark Exam Practice

**Total: 20 marks**

### Question 1: Embedded system and sensors [5]

A smart security doorbell has a camera, a sensor, a speaker and a network connection. Its built-in processor detects movement and sends a video notification to a user’s phone. The user also runs a doorbell app on a general-purpose laptop.

(a) Explain why the doorbell contains an embedded system and why installing the app does not make the laptop a dedicated doorbell controller. [2]

(b) Identify a suitable sensor for detecting movement near the door. [1]

(c) Classify the notification task as monitoring or control. If the sensor instead triggers a motor to close a gate, how does the classification change? Give the reason for the change. [1]

(d) Explain one benefit of using an embedded system for this doorbell. [1]

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points

(a) The processor is built into the doorbell to perform dedicated tasks such as sending notifications [1]. The laptop still runs unrelated applications selected by the user, even when the doorbell app is installed [1].

(b) Passive infrared (PIR) sensor or another suitable movement detector [1].

(c) The notification is monitoring. The motor version is control because the system now operates an actuator to move the gate. Both classifications and the reason are needed [1].

(d) One benefit linked to its dedicated workload, for example low power because it contains only the components needed for sensing/recording/communication, or responsive because firmware is optimised for those tasks [1].

---

### Question 2: Memory and storage [5]

A computer has 2 GB RAM, ROM, a magnetic hard disk and a USB flash drive. Its active programs and operating system need 3 GB of working memory. The operating system moves pages between RAM and the hard disk.

(a) Explain why increasing RAM to 4 GB can speed up this workload and why increasing it again to 8 GB might give little further benefit. [2]

(b) Describe the principal operation of a magnetic hard disk. [3]

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points

(a) The 3 GB working set can fit in 4 GB of RAM, reducing slow disk transfers [1]. If the workload stays the same and paging has already stopped, the extra space up to 8 GB may sit unused [1].

(b) Suggested allocation: up to [3]:
+ platters are magnetised and rotate on a spindle [1]
+ read/write head moves across the surface [1]
+ changes in magnetic field are detected / used to read binary data [1]

---

### Question 3: Buffers and removable storage [4]

A computer receives sensor readings at 2 MB/s. Its optical disc writer pauses for 3 seconds. The computer also has an internal magnetic hard disk and a USB flash drive.

(a) Explain how a buffer prevents loss during the pause. Calculate the minimum free buffer space needed at the start of the pause. Ignore overheads. [2]

(b) Identify the removable solid-state storage device and explain one reason to select it instead of the internal hard disk. [2]

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points

(a) The buffer holds the arriving readings until the writer resumes [1]. It needs at least `2 × 3 = 6 MB` free [1].

(b) USB flash drive [1]; it can be physically removed to transfer data between systems or kept separately as an offline backup [1].

---

### Question 4: Logic gates and representation conversions [6]

A pump runs (`X = 1`) when the tank is low (`L = 1`) or the manual override is active (`M = 1`), provided there is no fault (`F = 0`).

(a) State when a two-input XOR gate outputs 1. [1]

(b) Write the logic expression for `X`. [1]

(c) Draw the corresponding logic circuit using standard gate symbols. [1]

(d) Complete the final output column for all eight rows in ascending binary order of `L,M,F`. [1]

(e) In another circuit, `P` and `Q` enter a `NAND` gate; its output and `NOT R` enter an `OR` gate. Write its expression and complete its final output column. [1]

(f) A two-input truth table for `U,V` gives `1, 0, 0, 0` in row order `00, 01, 10, 11`. Write the expression for `Z` and draw the single gate that implements it. [1]

<span id="question-4-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 4 Indicative Marking Points

(a) `XOR` is 1 when the two inputs differ [1].

(b) `X = (L OR M) AND (NOT F)` [1].

(c) Connect `L` and `M` to OR, invert `F`, and connect these two outputs to AND to produce `X`. Use recognisable standard symbols [1].

(d) `0, 0, 1, 0, 1, 0, 1, 0` [1]. Check the four rows with `F = 1` first. Each must give zero.

(e) `Y = (P NAND Q) OR (NOT R)`; in `000, 001, 010, 011, 100, 101, 110, 111` order: `1, 1, 1, 1, 1, 1, 1, 0`. Both required [1].

(f) `Z = U NOR V` or `NOT (U OR V)` and a NOR symbol with the output bubble [1].

---

## Final Revision Checklist

- [ ] I can explain required device and storage principal operations.
- [ ] I can distinguish monitoring from control and trace feedback.
- [ ] I can compare memory, storage and buffer roles.
- [ ] I can derive logic expressions, truth tables and circuits.
- [ ] I can complete and self-mark both chapter practices.
