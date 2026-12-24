# IGCSE 0478 Chapter 6: Automated and Emerging Technologies

<div class="chapter-meta"><strong>IGCSE 0478 · Paper 1</strong><span>0478 · 2026–2028 · Version 6</span></div>

## Official Syllabus Checklist

Revise: automated systems; robotics; artificial intelligence, expert systems and machine learning.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


## 6.1 Automated Systems
### 6.1.1 Core Definition

Sources: [0478/13 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=7); [0478/11 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=9).

An **automated system** is a system that can perform actions **without human intervention**, usually by using:

**1. Sensor**
Collects data from the environment.

**2. Microprocessor**
Processes sensor data and makes decisions.

**3. Actuator / Output**
Carries out the action or gives an alert.

---

### 6.1.2 The Golden Answer Template

Sources: [0478/12 · October/November 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=6); [0478/12 · February/March 2024 · Q6(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=9); [0478/12 · February/March 2023 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=10); [0478/11 · May/June 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=9); [0478/11 · October/November 2023 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=5).

> **Describe how sensors, microprocessors and actuators are used in an automated system.**
>

Select the steps required by the question, and name its sensor, measured value, comparison and output:

1. The **sensor** detects / measures data from the environment.
2. The sensor data is sent to the **microprocessor**.
3. The microprocessor compares the data with the relevant **stored value / preset value / acceptable range** (or stored records where the scenario requires a lookup).
4. If the condition is met, the microprocessor sends a **signal**.
5. The signal triggers the stated **actuator** or output. Describe the opposite condition too when it changes the action, such as stopping or switching off.
6. The process repeats continuously.

```mermaid
flowchart LR
A[Sensor collects data] --> B[Data sent to microprocessor]
B --> C[Compare with stored/preset value]
C --> D{Condition met?}
D -- Yes --> E[Send signal]
E --> F[Actuator/output performs action]
D -- No --> G[No action / continue monitoring]
F --> A
G --> A
```

---

### 6.1.3 Exam-style sentences
#### Example A: Automatic weather alert system
> **Describe how the system uses a sensor and microprocessor to trigger an alert.**
>

Exam-style answer:

+ A sensor, such as a **temperature / humidity / light / level sensor**, collects environmental data.
+ The data is sent to the **microprocessor**.
+ The microprocessor compares the data with a **preset value**, for example 40.
+ If the value is greater than 40, the microprocessor sends a signal to **trigger the alert**.

#### Example B: Automatic welcome message on an ATM
+ An **infra-red / proximity sensor** detects that a person is nearby.
+ The sensor sends data continuously to the microprocessor.
+ The microprocessor calculates / checks the distance.
+ If the person is within the preset distance, the microprocessor sends a signal to display a welcome message.

---

### 6.1.4 Advantages and Disadvantages of Automated Systems

Sources: [0478/11 · May/June 2024 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=9); [0478/11 · May/June 2024 · Q8(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=10); [0478/12 · October/November 2023 · Q11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=9); [0478/13 · October/November 2024 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=7); [0478/13 · May/June 2025 · Q6(d), Q6(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=14); [0478/13 · May/June 2024 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=7).

#### General Advantages
| Advantage | Exam-style explanation |
| --- | --- |
| Faster response | The system can react more quickly than a human. |
| Works continuously | It can work 24/7 without breaks. |
| Safer for humans | Humans do not need to enter dangerous environments. |
| More consistent | It performs repetitive tasks in the same way each time. |
| More accurate | It reduces human error in measurement or control. |
| Long-term cost saving | Fewer workers may be needed after setup. |


#### General Disadvantages
| Disadvantage | Exam-style explanation |
| --- | --- |
| Expensive setup | Sensors, microprocessors, actuators and software cost money. |
| Maintenance cost | The system needs checking, repairs and updates. |
| Job loss / deskilling | Human workers may be replaced or lose practical skills. |
| Cybersecurity risk | The system could be hacked or controlled maliciously. |
| Malfunction risk | Hardware or software errors may cause wrong actions. |
| Unexpected cases | The system may fail when a situation was not considered during design. |


---

### 6.1.5 Scenario Transfer Table
| Scenario | Possible sensor | Action / actuator | Strong answer idea |
| --- | --- | --- | --- |
| **Agriculture irrigation** | moisture sensor | valve / water pump | If soil moisture is below preset value, pump turns on. |
| **Weather alert** | temperature / humidity / light / level sensor | alarm / screen alert | If reading passes threshold, alert is triggered. |
| **Lighting system** | light sensor / infra-red sensor | lamp switched on/off | If light level is low or movement detected, lights switch on. |
| **Factory production** | pressure / temperature / proximity sensor | robotic arm / motor | If object is detected, actuator moves the part. |
| **Transport** | proximity / speed sensor | brake / steering actuator | If obstacle detected, system sends signal to slow or stop. |
| **Gaming** | controller / motion sensor | in-game output | Sensor input changes game actions automatically. |
| **Science lab** | pH / temperature sensor | heater / warning output | If value outside safe range, system adjusts equipment or warns user. |


---

## 6.2 Robotics
### 6.2.1 Definition

Sources: [0478/12 · February/March 2023 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=9).

**Robotics** is a branch of computer science that includes the **design, construction and operation of robots**.

---

### 6.2.2 What Makes Something a Robot?

Sources: [0478/12 · October/November 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=12); [0478/11 · October/November 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=11); [0478/11 · May/June 2024 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=9); [0478/11 · May/June 2023 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=8); [0478/11 · May/June 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=12).

A robot should usually have several of these features:

| Robot characteristic | How to write it in exam |
| --- | --- |
| Mechanical structure / framework | It has a physical body or structure. |
| Electrical components | It contains sensors, microprocessors and/or actuators. |
| Programmable | It can be programmed to perform tasks. |
| Ability to move | It can move itself or move part of itself. |
| Can sense surroundings | It uses sensors to detect data from the environment. |


> **Important exam trap**
>
> A smart speaker can recognise speech and vibrate a cone to produce sound. That alone does not give it a mechanism for moving around or manipulating objects. A fixed factory arm can move its joints to position a tool.

---

### 6.2.3 Common Robot Roles

Sources: [0478/11 · May/June 2024 · Q8(c), Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=9); [0478/11 · May/June 2025 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=12); [0478/12 · February/March 2023 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=10); [0478/11 · October/November 2025 · Q5(b), Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=12); [0478/12 · February/March 2024 · Q6(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=9).

| Area | Example | What the robot does |
| --- | --- | --- |
| Industry | factory robot arm | lifts, welds, assembles or moves parts |
| Transport | autonomous vehicle / delivery robot | navigates routes and avoids obstacles |
| Agriculture | self-driving tractor | ploughs, plants seeds, avoids obstacles |
| Medicine | remote surgery robot | allows precise surgery using robotic tools |
| Domestic settings | robot vacuum cleaner | cleans floors automatically |
| Entertainment | game / toy robot | moves or interacts with users |


---

### 6.2.4 Robot Advantages by Scenario

Sources: [0478/12 · May/June 2025 · Q5(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=13); [0478/11 · May/June 2024 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=9); [0478/11 · May/June 2025 · Q8(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=12); [0478/13 · October/November 2024 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=7); [0478/11 · October/November 2025 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=12).

#### Industry / Factory
| Benefit | Expansion |
| --- | --- |
| Safer for workers | Workers do not need to lift heavy machinery or work in dangerous areas. |
| More consistent | Robots can repeat the same action accurately. |
| Works continuously | Robots can work overnight or 24/7. |
| Maintenance jobs created | Some workers may be trained to repair and maintain the robots. |


#### Remote Surgery Robot
| Benefit | Expansion |
| --- | --- |
| Specialist can operate remotely | A doctor does not need to travel to the hospital. |
| Shorter waiting time | Surgery can happen sooner without waiting for travel. |
| Higher precision | Robotic tools can make smaller and more accurate movements. |
| Smaller incision | Smaller tools can enter the body, which may reduce recovery time. |
| Safer / more hygienic | The doctor may not need to be near an infectious patient. |


#### Delivery Robot for Elderly Customers
| Benefit | Expansion |
| --- | --- |
| Supermarket gains more customers | Elderly people who cannot visit the store can still shop. |
| More efficient delivery | Multiple orders can be delivered without one worker for each customer. |
| Supports independence | Customers can receive goods without travelling. |


---

### 6.2.5 Robot Disadvantages by Scenario

Sources: [0478/11 · May/June 2024 · Q8(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_11.pdf#page=10); [0478/12 · May/June 2025 · Q5(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=13); [0478/12 · February/March 2024 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=10); [0478/11 · October/November 2025 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=12); [0478/11 · May/June 2023 · Q9(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=9).

| Drawback | Expansion |
| --- | --- |
| Expensive to buy and maintain | The cost may be too high for smaller organisations. |
| Hardware may malfunction | The robot may stop working or perform a wrong action. |
| Internet connection may fail | Remote robots may stop receiving commands. |
| Hacking risk | A malicious user could control or disrupt the robot. |
| Data corruption | Transmitted instructions could be changed or lost. |
| Job replacement | Human workers may lose jobs or become deskilled. |
| Difficult non-standard tasks | Robots may struggle with unusual situations. |


---

### 6.2.6 Exam Templates for Robotics
#### Q1. Give one reason why a self-driving tractor is a robot.
Good answers:

+ It has **electrical components**, such as sensors and actuators.
+ It is **programmable**.
+ It can **move**.
+ It can sense its surroundings.

#### Q2. Explain why a smart speaker may not be a robot.
Good answer:

+ A typical speaker responds to commands, but its output is sound. It has no powered arm, gripper or drive system for moving objects or changing its position.

#### Q3. Explain one benefit of using robots in a factory.
Good answer:

+ Workers do not need to lift heavy machinery, so they are less likely to injure themselves.
+ Robots can perform repetitive tasks, so workers can focus on higher-skilled jobs.

---

## 6.3 Artificial Intelligence
### 6.3.1 Definition

Sources: [0478/12 · February/March 2023 · Q6(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=10); [0478/13 · October/November 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=10); [0478/12 · October/November 2023 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=8); [0478/12 · May/June 2024 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=11); [0478/12 · February/March 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=8).

**Artificial intelligence (AI)** is the simulation of intelligent behaviour by computers.

In IGCSE 0478, AI is mainly limited to:

**Expert systems**
Use expert knowledge, rules and inference to suggest decisions.

**Machine learning**
Allows a program to automatically adapt its own processes and/or data.

---

### 6.3.2 Main Characteristics of AI

Sources: [0478/12 · February/March 2023 · Q6(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=10); [0478/13 · October/November 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=10); [0478/12 · October/November 2023 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=8); [0478/12 · May/June 2024 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=11); [0478/12 · February/March 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=8).

A strong answer should include any of these:

| Characteristic | Exam wording |
| --- | --- |
| Collection of data | AI uses stored data. |
| Rules for using data | AI uses rules to process and apply the data. |
| Ability to reason | AI can make decisions based on data and rules. |
| Ability to learn | AI can improve from feedback or previous examples. |
| Ability to adapt | AI can change its own processes or data. |
| Analyse patterns | AI can identify patterns and make predictions. |


#### AI definition summary
> AI is the simulation of intelligent behaviour by computers.
It uses a collection of data and rules for using that data.
It can reason or make decisions, and may learn/adapt from previous results.
>

---

### 6.3.3 Expert Systems

Sources: [0478/12 · May/June 2024 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=11); [0478/12 · October/November 2023 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=8); [0478/12 · May/June 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=12); [0478/13 · May/June 2023 · Q7(a), Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=8); [0478/12 · May/June 2023 · Q9(a), Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=10).

#### Core idea
An **expert system** is a form of AI that mimics the knowledge and decision-making of a human expert in a specific area.

Common scenarios:

+ medical diagnosis
+ car fault diagnosis
+ plant disease diagnosis
+ financial advice
+ technical support

---

#### Expert System Components
| Component | Role |
| --- | --- |
| **User interface / interface** | Allows the user to enter data and receive output. |
| **Knowledge base** | Stores expert facts and knowledge about the topic. |
| **Rule base** | Stores rules / logic that link facts to conclusions. |
| **Inference engine** | Applies the rule base to the knowledge base and user input to reach a conclusion. |


> **Core components:** interface, knowledge base, rule base and inference engine. The May/June 2024 Q10 mark scheme also accepts an explanation of the diagnosis. Include that only where it helps answer the question; do not replace the core reasoning steps with it.
>

---

#### Expert System Operation Flow
```mermaid
flowchart TD
A[User enters symptoms / data] --> B[Interface]
B --> C[Inference engine decides next question]
C --> D[Uses previous user input]
D --> E[Compares facts with knowledge base]
E --> F[Applies rules from rule base]
F --> G[Diagnosis / recommendation]
G --> H[Output shown on interface]
```

##### Exam-style answer: Doctor diagnosis
> The doctor enters data about the patient’s symptoms into the **interface**.
The **inference engine** decides which questions to ask based on the previous answers.
It compares the symptoms with facts in the **knowledge base**.
It applies the **rule base** to decide a diagnosis.
The diagnosis is output through the **interface**.
>

---

### 6.3.4 Machine Learning

Sources: [0478/12 · October/November 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=12); [0478/13 · October/November 2023 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=9); [0478/13 · May/June 2025 · Q6(f)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=14); [0478/13 · October/November 2024 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=7); [0478/13 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=10).

#### Definition
**Machine learning** is when a program can automatically adapt its own processes and/or data.

A simple exam-friendly explanation:

> The system learns from previous data or feedback, identifies patterns, and changes its rules, data or processes to improve future decisions.
>

---

#### Machine Learning Process

This is one feedback-based pattern from the questions, not a compulsory sequence for every machine-learning system. Use the data, patterns and adaptation described in the scenario.

```mermaid
flowchart LR
A[Collect data] --> B[Store data]
B --> C[Analyse patterns / trends]
C --> D[Compare success and failure]
D --> E[Receive feedback / results]
E --> F[Adapt rules, data or processes]
F --> G[Make better prediction / decision]
```

---

#### Machine Learning Answer Bank
##### 1. Weather prediction AI
Use these points:

+ It collects weather data over time.
+ It analyses the data for **patterns / trends**.
+ It predicts future weather based on these patterns.
+ Feedback is given on whether the prediction was correct.
+ It changes future predictions based on this feedback.
+ It can learn what weather occurs at certain times of year.

##### 2. Game enemy / gaming AI
Use these points:

+ It collects data about the player’s actions.
+ It analyses patterns in the player’s movements.
+ It learns how the player moves.
+ It predicts the player’s next movement.
+ It adapts its own movements / processes to match the player.
+ It stores successful and unsuccessful moves.
+ It learns the most efficient / optimal movement against the player.

##### 3. Smart speaker voice recognition
Use these points:

+ It gathers data from many different voices.
+ It analyses patterns in a user’s voice.
+ It learns different pronunciations or accents.
+ It stores successful and unsuccessful voice commands.
+ It learns different ways of making the same request.
+ It learns to ignore background noise.

##### 4. Delivery robot / farming robot
Use these points:

+ It collects route / field / obstacle data.
+ It identifies patterns in the route or field.
+ It remembers successful routes.
+ It remembers obstacles to avoid.
+ It adapts its route to become more efficient.
+ It makes fewer mistakes in future.

---

### 6.3.5 Expert System vs Machine Learning

Sources: [0478/13 · October/November 2023 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=8); [0478/13 · October/November 2023 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=9); [0478/12 · October/November 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=12); [0478/12 · May/June 2024 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=11); [0478/11 · October/November 2024 · Q9(a), Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=13).

| Feature | Expert system | Machine learning |
| --- | --- | --- |
| Main basis | Human expert knowledge | Data, previous examples and feedback |
| Uses rules? | Yes, rule base is central | May create/adapt rules from data |
| Learns automatically? | Usually no, unless ML is added | Yes |
| Best for | Clear decision problems with expert rules | Pattern recognition and prediction |
| Example | Medical diagnosis expert system | Weather prediction AI / smart speaker voice recognition |


---

## High-Frequency Exam Command Words
| Command word | What students should do | Example |
| --- | --- | --- |
| **State / Give / Identify** | Give the precise term or clear point(s) requested | “Microprocessor.” |
| **Describe** | Give features or steps | “The sensor sends data to the microprocessor.” |
| **Explain** | Point + reason / effect | “The robot can work 24/7, so production can continue overnight.” |
| **Suggest** | Apply knowledge to the given scenario | “A humidity sensor could be used because it measures water vapour in the air.” |
| **Compare** | Similarity/difference on both sides | “Expert systems use fixed rules, whereas machine learning can adapt its own processes.” |


---

## Worked Scenario Question Bank
### Q1. Automated weather alert system [3]
A weather station sends an alert when a sensor value is greater than 40.
Describe how the sensor and microprocessor are used.

Answer

A sensor measures the environmental value and sends it to the microprocessor [1]. The microprocessor compares the reading with 40 [1]. It triggers the alert only if the reading exceeds 40 [1].

---

### Q2. Robot judgement [3]
Explain why a smart speaker is not normally considered a robot.

Answer

The speaker can recognise a voice command and select a response [1]. The cone vibrates to produce sound, but that motion does not move the speaker around its surroundings [1]. The speaker has no controlled mechanism for manipulating external objects, so following a voice command alone does not make it a robot [1].

---

### Q3. Medical expert system [4]
Describe how an expert system can help a doctor diagnose an illness.

Answer

The doctor enters symptoms through the interface [1]. The inference engine checks them against facts in the knowledge base [1] and applies rules from the rule base [1]. It reports a possible diagnosis to the doctor [1].

---

### Q4. Machine learning in gaming [3]
Explain how machine learning can improve the movement of a game enemy.

Answer

The game records where the player moves after each attack [1]. From past moves it learns a pattern and predicts a likely escape route [1]. The enemy moves to block that route [1].

---

### Q5. Remote surgery robot [4]
Explain two benefits of using a robot for remote surgery.

Answer

Give a distinct benefit and a linked effect for each pair.

- A specialist can operate without travelling [1], so a distant patient may receive treatment sooner [1].
- The robot can scale down the surgeon's hand movements [1], allowing finer adjustments near delicate tissue [1].

---

<span id="_9-final-one-page-revision-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to trace automated control, classify robots, explain AI and evaluate impacts.

### Trace an automated system

<span lang="zh-CN">按输入、处理、输出和反馈的顺序描述系统。</span>

- A sensor measures a physical property and sends data to a microprocessor.
- The microprocessor compares the input with stored rules or a preset value.
- An output device or actuator changes the system and new sensor data provides feedback.

**Exam cue:** Apply every stage to the named scenario rather than giving a generic list.

### Classify robots

<span lang="zh-CN">机器人必须同时体现结构、控制和运动能力。</span>

- A robot has a mechanical structure, electrical components and programmable control.
- Robots perform dangerous, repetitive or precise tasks in industry, medicine and other fields.
- A device is not a robot merely because it contains sensors or artificial intelligence.

**Exam cue:** Link each claimed benefit to the task the robot performs.

### Explain AI

<span lang="zh-CN">说明系统怎样使用数据和规则进行推理或学习。</span>

- AI systems use data and rules to reason, learn, adapt or make predictions.
- An expert system combines a user interface, knowledge base, rule base and inference engine.
- Machine learning uses previous data and feedback to adapt its processes and/or data.

**Exam cue:** Describe the mechanism, not just the phrase “the computer learns”.

### Evaluate impacts

<span lang="zh-CN">优点和缺点都要与具体使用场景产生联系。</span>

- Automation can improve speed, consistency, availability and safety.
- Costs, maintenance, malfunction and hacking can reduce reliability or increase risk.
- Robotics and AI can change employment while also enabling work humans cannot do safely.

**Exam cue:** Develop each point with a consequence for the organisation, worker or user.

---

## Revision Readiness Checklist
Before the exam, students should be able to answer:

- [ ] Can I describe the sensor → microprocessor → actuator cycle?
- [ ] Can I explain why a system is automated?
- [ ] Can I give scenario-specific advantages and disadvantages?
- [ ] Can I list robot characteristics without calling every smart device a robot?
- [ ] Can I explain why a smart speaker is not usually a robot?
- [ ] Can I explain remote surgery robot benefits and risks?
- [ ] Can I define AI using data, rules, reason, learn and adapt?
- [ ] Can I explain expert system components?
- [ ] Can I describe how an expert system diagnoses a problem?
- [ ] Can I explain machine learning using collect data → analyse patterns → adapt?
- [ ] Can I apply machine learning to weather, gaming, voice recognition and robot navigation?

---

## Targeted Syllabus Drill

1. Define robotics, then name the three syllabus characteristics of a robot. **[4]**
2. A factory arm sorts parcels by destination. Give three features that make it a robot and link each to the sorting task. **[3]**

### Targeted Syllabus Drill Answers

1. Robotics is the branch of computer science concerned with the design, construction and operation of robots **[1]**; a robot has a mechanical structure/framework **[1]**, electrical components such as sensors, a processor and actuators **[1]**, and is programmable **[1]**. **[4]**
2. Its jointed frame supports a gripper that holds a parcel **[1]**. Electric motors turn the joints to reach the bins **[1]**. Its program can be changed to route a destination to a different bin **[1]**. Require each feature to be applied to sorting. **[3]**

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

1. State the three main stages of an automated control system in order. **[2]**
2. Describe how an automated greenhouse responds when its temperature rises above a stored maximum. **[3]**
3. A delivery robot has powered wheels and a gripper. A fixed doorbell sounds when its sensor detects a visitor. Compare the two devices in terms of movement and handling objects. **[2]**
4. A printer expert system receives code E2. For this model E2 means the paper tray is empty. A rule says to reload an empty tray. Explain how the knowledge base, rule base and inference engine lead to the advice shown. **[3]**

## Quick Check Answers

1. Sensor (input) → microprocessor (processing) → actuator (output). Give one mark for naming at least two different stages and a second mark only for all three in the correct order. **[2]**
2. A sensor measures temperature and sends the reading to the microprocessor **[1]**; the reading is compared with the stored maximum **[1]**; the processor signals an actuator such as a fan or vent to reduce the temperature **[1]**. **[3]**
3. The wheels let the robot travel while the doorbell stays in place **[1]**. The gripper lets the robot pick up a parcel while the doorbell can only sound an alert **[1]**. Each mark needs a difference between the two devices. Sensing or following instructions alone earns no credit. **[2]**
4. The knowledge base stores the fact that E2 means an empty tray for this printer **[1]**. The rule base stores the condition and action `IF tray empty THEN advise reload` **[1]**. The inference engine uses E2 to establish that the condition is true, fires the rule and recommends loading paper **[1]**. **[3]**

## 20-Mark Exam Practice

**Total: 20 marks**

### Question 1 — Automated Warehouse [6]

A warehouse uses a light sensor, a microprocessor and dimmable lamps to maintain a minimum light level.

(a) The light level falls below the minimum. Describe how the system responds and uses feedback to check the effect of its action. **[4]**

(b) Explain one benefit and one limitation of using this automated system rather than relying on a worker to control every lamp. **[2]**

### Question 2 — Agricultural Robot [6]

Evaluate the use of a robot to inspect crops and remove weeds. Give two benefits, two limitations and a justified conclusion. **[6]**

### Question 3 — Machine-Learning Prediction [8]

A water company wants an artificial-intelligence system to predict pipe failures.

(a) Define artificial intelligence. **[1]**

(b) Explain how the program could use data and results to adapt its own processes and/or data when predicting pipe failures. **[5]**

(c) Explain one benefit and one risk of using this machine-learning system. **[2]**

## Practice Indicative Marking Points

<span id="question-1-mark-scheme-6" class="legacy-anchor" aria-hidden="true"></span>

### Question 1 Indicative Marking Points [6]

**(a)** The sensor measures the light level and sends the reading to the microprocessor **[1]**. The microprocessor compares it with the stored minimum **[1]**. If the reading is too low, the microprocessor signals the lamps to brighten **[1]**. The sensor measures the light again and the microprocessor uses the new reading to decide whether to increase the brightness further **[1]**. **[4]**

**(b)** One contextual benefit, such as consistent continuous control or reduced routine labour **[1]**; one contextual limitation, such as sensor failure, setup cost or the need for maintenance/manual override **[1]**. **[2]**

<span id="question-2-mark-scheme-6" class="legacy-anchor" aria-hidden="true"></span>

### Question 2 Indicative Marking Points [6]

Benefits: any two contextual points, such as continuous operation, consistent detection, reduced chemical use, less repetitive labour or access to large fields **[2]**. Limitations: any two contextual points, such as purchase/maintenance cost, crop-recognition errors, damage from malfunction, weather/terrain limits or cyber attack **[2]**. Conclusion compares the evidence and proposes a justified condition, such as supervised trials and a manual stop before full deployment **[2]**. **[6]**

<span id="question-3-mark-scheme-8" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 Indicative Marking Points [8]

**(a)** AI is the use of a computer system to perform tasks that normally require human intelligence, such as learning, reasoning or decision-making. **[1]**

**(b)** Collect previous pipe-condition and sensor data together with the later result, such as whether a failure occurred **[1]**; analyse the data for patterns linking readings to failures **[1]**; use those patterns to predict a future failure **[1]**; compare the prediction with the actual result or other feedback **[1]**; automatically adapt the program's processes and/or stored data so later predictions use what was learned **[1]**. **[5]**

**(c)** One contextual benefit, such as warning engineers earlier so maintenance can happen before a burst **[1]**; one relevant risk, such as incomplete data causing false alarms or missed failures, or insecure sensor data being altered **[1]**. **[2]**

## Final Revision Checklist

- I can describe a sensor–processor–actuator feedback loop in order.
- I can distinguish an automated system, a robot, an expert system and machine learning.
- I can apply benefits and limitations to a named scenario.
- I can explain how data and feedback allow a machine-learning program to adapt its processes and/or data.
- I can complete and self-mark both assessment sections.
