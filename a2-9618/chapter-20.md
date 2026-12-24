# A2 9618 Chapter 20: Further Programming

<div class="chapter-meta"><strong>A2 9618 · Papers 3–4</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: programming paradigms; low-level programming and five addressing modes; declarative facts, rules, variables and goals; OOP, containment, inheritance and polymorphism; file organisation/processing; exception handling; practical implementation and testing.

> **Paper 3 focus:** Section 20 theory, including low-level and declarative programming.
>
> **Paper 4 focus:** practical Sections 19–20, but **Paper 4 excludes low-level and declarative programming**. This project uses **Java console mode**. Pseudocode is still required for planning, tracing and language-neutral algorithm answers.

## Core Knowledge

## Chapter at a Glance

### Separate the four paradigms

<span lang="zh-CN">先判断程序由什么规则驱动。</span>

- Imperative code changes state through ordered statements.
- Object-Oriented code organises state and behaviour into objects.
- Declarative code states facts, rules and goals.
- Low-level code uses processor instructions and explicit addressing modes.

**Exam cue:** identify the defining feature, not merely a language name.

### Reason about low-level code

<span lang="zh-CN">操作数可能是值、地址或偏移量。</span>

- Trace ACC, IX, memory and comparison result after every instruction.
- Distinguish immediate, direct, indirect, indexed and relative addressing.

**Exam cue:** calculate the effective address before changing a register.

### Design Java objects

<span lang="zh-CN">封装数据，通过公共方法维护有效状态。</span>

- Constructors establish valid objects.
- Containment models has-a; inheritance models is-a.
- Overridden methods enable polymorphism through a common superclass type.

**Exam cue:** show where validation occurs and why dynamic dispatch is used.

### Process files safely

<span lang="zh-CN">文件组织方式、访问方式和异常处理必须匹配。</span>

- Serial, sequential and random files support different access patterns.
- Handle expected exceptions specifically and preserve valid records.
- Tests must state input, expected result and actual result.

**Exam cue:** do not use an empty catch block.

---

## Syllabus Map

| Requirement | Evidence |
|---|---|
| Four paradigms | Programming Paradigms |
| Five addressing modes and example instructions | Low-Level Programming for Paper 3 |
| Facts, rules, variables and goals | Declarative Programming for Paper 3 |
| OOP, containment, inheritance and polymorphism | Java OOP for Paper 4 |
| Serial, sequential and random files | File Organisation and Processing |
| Hashing and exceptions | Worked Examples 3 and 4 |

## Programming Paradigms

Sources: [9618/31 · May/June 2021 · Q9(a)–(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s21_ms_31.pdf#page=9). Older definition question used for imperative/declarative distinctions; recent papers assess applications.

| Paradigm | Main idea | Typical evidence |
|---|---|---|
| imperative/procedural | statements update state in a defined order | assignment, selection, iteration, procedures |
| Object-Oriented | objects combine private state and public behaviour | classes, objects, methods, inheritance |
| declarative | facts/rules describe relationships and a goal asks what follows | knowledge base and inference |
| low-level | instructions map closely to processor operations | accumulator, memory addresses, jumps |

## Low-Level Programming for Paper 3

### Five addressing modes

Sources: [9618/33 · October/November 2025 · Q13](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=15); [9618/32 · October/November 2025 · Q11](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=16); [9618/31 · October/November 2025 · Q11(a), 11(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=15). These questions apply immediate, direct and indirect instructions. Indexed and relative modes remain syllabus-based explanation.

| Mode | Operand means | Example | Effect |
|---|---|---|---|
| immediate | literal value | `LDM #8` | `ACC ← 8` |
| direct | memory address | `LDD 20` | `ACC ← Memory[20]` |
| indirect | address holding another address | `LDI 20` | `ACC ← Memory[Memory[20]]` |
| indexed | base address plus IX | `LDX 20` | `ACC ← Memory[20 + IX]` |
| relative | signed offset from a specified PC value | question-supplied relative-branch notation | effective address = specified PC + signed offset |

### Current example instruction set

| Instruction | Meaning |
|---|---|
| `LDM #n` | load immediate value into ACC |
| `LDD address` | load direct from memory |
| `LDI address` | load indirect from memory |
| `LDX address` | load from address plus IX |
| `LDR #n` | load immediate value into IX |
| `MOV IX` | copy ACC into IX |
| `STO address` | store ACC in memory |
| `ADD address` / `ADD #n` | add memory value or immediate value |
| `SUB address` / `SUB #n` | subtract memory value or immediate value |
| `CMP address` / `CMP #n` | compare ACC with operand |
| `CMI address` | compare ACC indirectly |
| `JMP address` | unconditional jump |
| `JPE address` | jump when previous comparison is true/equal |
| `JPN address` | jump when previous comparison is false/not equal |

### Worked low-level writing example

Load immediate `6`, add the value stored at address `30`, and store the result at address `31`:

```text
LDM #6
ADD 30
STO 31
```

For conditional flow, `CMP #10` records whether ACC equals 10. `JPE FULL` jumps to `FULL` on equality. `JPN OTHER` jumps to `OTHER` on inequality. Both depend on the preceding comparison.

### Addressing Transfer Drill

The standard example instruction set above uses an address or label with `JMP`. For this exercise only, an additional instruction `JREL Offset` is supplied: after fetching it, the processor adds the signed offset to the already-incremented PC. Do not assume this notation or PC convention unless a question supplies it.

1. Write instructions to load literal 9 into ACC, then load from address 24 directly, indirectly through address 24, and using address 24 plus IX. **[4]**
2. A `JREL` instruction is at address 200. Instructions occupy one address each, and PC is 201 after fetch. Write the instruction that branches to address 196 and show the address calculation. **[3]**

**Total: 7 marks**

#### Addressing Transfer Drill Answers

1. `LDM #9`, `LDD 24`, `LDI 24`, `LDX 24`, in order; one mark each.
2. Offset −5 **[1]**; `JREL -5` **[1]**; `201 + (-5) = 196` **[1]**. A direct `JMP 196` names the target instead of storing a PC-relative displacement.

## Worked Example 1 — Addressing and Memory Trace

Given `Memory[12] = 20`, `Memory[20] = 7`, `Memory[14] = 9` and `IX = 2`:

| Instruction | Mode | Result |
|---|---|---|
| `LDM #12` | immediate | `ACC = 12` |
| `LDD 12` | direct | `ACC = 20` |
| `LDI 12` | indirect | `ACC = Memory[20] = 7` |
| `LDX 12` | indexed | `ACC = Memory[14] = 9` |

The same numeric operand can lead to four different values because its interpretation changes.

## Declarative Programming for Paper 3

Sources: [9618/32 · May/June 2024 · Q10(a), 10(b), 10(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=13); [9618/31 · May/June 2024 · Q8(a), 8(b), 8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=11); [9618/31 · October/November 2023 · Q11(a), 11(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=8); [9618/31 · October/November 2023 · Q11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=9); [9618/32 · October/November 2023 · Q11(a), 11(b), 11(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=8). The labelled example notation is supplementary; it is not a universal required exam syntax.

The past papers express facts as clauses, combine conditions in rules and evaluate goals by matching facts/rules. Preserve the given predicate names, argument order and logical operators. The example below uses labelled teaching notation; `FACT`, `RULE` and `GOAL` are labels for explanation, not mandatory tokens to add to a paper’s supplied notation.

This chapter uses the following self-contained notation:

- `FACT relation(item)` states a known relationship.
- `RULE result(X) IF condition(X)` states an implication.
- A capital letter such as `X` is a **variable**.
- `GOAL relation(item)` asks whether the knowledge base can satisfy a relationship.
- Predicates can take two arguments. In `FACT reads(lee,atlas)` the order matters. Repeated occurrences of the same variable in a rule must match the same value across its conditions.

Example:

```text
FACT refrigerated(vaccine)
FACT urgent(vaccine)
FACT refrigerated(juice)

RULE priority(X) IF refrigerated(X) AND urgent(X)

GOAL priority(vaccine)
```

The goal succeeds because both conditions can be matched with `X = vaccine`. `GOAL priority(juice)` fails because no `urgent(juice)` fact is supplied.

## Worked Example 2 — Natural Language to Rule and Goal

Statement: “Every member with an overdue loan is blocked. Mina has an overdue loan.”

```text
FACT overdue(mina)
RULE blocked(X) IF overdue(X)
GOAL blocked(mina)
```

The goal succeeds by applying the rule to the matching fact. The variable makes the rule general; `mina` is a specific value.

## Java OOP for Paper 4

### Encapsulation, containment and polymorphism

Sources: [9618/42 · May/June 2025 · Q3(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=33); [9618/42 · May/June 2025 · Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=37); [9618/42 · May/June 2025 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=39); [9618/42 · May/June 2025 · Q3(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=40); [9618/42 · May/June 2025 · Q3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=42); [9618/42 · May/June 2025 · Q3(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_42.pdf#page=43); [9618/41 · October/November 2024 · Q2(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=12); [9618/41 · October/November 2024 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=13); [9618/41 · October/November 2024 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=14); [9618/41 · October/November 2024 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=15); [9618/41 · October/November 2024 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_41.pdf#page=17); [9618/41 · May/June 2023 · Q2(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=12); [9618/41 · May/June 2023 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=14); [9618/41 · May/June 2023 · Q2(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=16); [9618/41 · May/June 2023 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=18); [9618/41 · May/June 2023 · Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=20); [9618/41 · May/June 2023 · Q2(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_41.pdf#page=24); [9618/41 · October/November 2025 · Q2(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=15); [9618/41 · October/November 2025 · Q2(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=16); [9618/41 · October/November 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=17); [9618/41 · October/November 2025 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=18); [9618/41 · October/November 2025 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=20); [9618/41 · October/November 2025 · Q2(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=21); [9618/41 · October/November 2025 · Q2(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_41.pdf#page=22); [9618/43 · October/November 2025 · Q1(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=7); [9618/43 · October/November 2025 · Q1(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=8); [9618/43 · October/November 2025 · Q1(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=9); [9618/43 · October/November 2025 · Q1(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=10); [9618/43 · October/November 2025 · Q1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=11); [9618/43 · October/November 2025 · Q1(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=12); [9618/43 · October/November 2025 · Q1(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_43.pdf#page=15); [9618/32 · October/November 2024 · Q10(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=11); [9618/32 · October/November 2024 · Q10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=12); [9618/32 · May/June 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=6). Practical references support class construction, inheritance, overriding and contained objects; the theory references supply the direct concept distinctions.

| Term | Precise meaning in this chapter |
|---|---|
| class | a definition/template that specifies fields and methods for its objects |
| object | a value with identity, state and behaviour created from a class |
| instance | one particular object created from a class; `booking` is an instance of `Booking` |
| property / attribute | named state belonging to an object; in Java it is normally represented by an instance field |
| method | behaviour defined by a class and invoked on an object or class |
| constructor | special operation that creates and initialises a valid object |
| getter / accessor | method that returns a private attribute without exposing direct mutation |
| setter / mutator | method that validates and changes a private attribute |
| encapsulation | keeping state and implementation details behind a controlled public interface |
| inheritance | an is-a relationship in which a subclass receives and specialises superclass behaviour |
| polymorphism | the same method call can run different overridden implementations according to the object's runtime type |
| containment / aggregation | a has-a relationship in which one object stores or groups other objects |
| composition (an ownership form of containment) | the whole owns its parts and their lifetimes depend on it |

For example, a club aggregates members who can still exist after the club closes. A game position can be modelled as owning its saved moves, which are discarded with that position. Both are has-a relationships. A chess position that specialises a general game position illustrates inheritance (is-a).

- Private fields prevent uncontrolled direct changes.
- A constructor establishes a valid initial state.
- A `Booking` containing activities is a has-a relationship.
- `TimedActivity extends Activity` is an is-a relationship.
- Calling an overridden `fee()` through an `Activity` reference is polymorphism.

Timed activities add a flat charge of 5 for sessions over 30 minutes. A booking's `highestFee()` method returns the highest single fee, or zero if it is empty.

```java
import java.util.ArrayList;
import java.util.List;

class Ch20OopDemo {
    static class Activity {
        private final String name;
        private double baseFee;
        Activity(String name, double baseFee) {
            this.name = name;
            setBaseFee(baseFee);
        }
        String getName() { return name; }
        double getBaseFee() { return baseFee; }
        void setBaseFee(double value) {
            if (!Double.isFinite(value) || value < 0) throw new IllegalArgumentException("invalid fee");
            baseFee = value;
        }
        double fee() { return baseFee; }
    }

    static class TimedActivity extends Activity {
        private final int minutes;
        TimedActivity(String name, double baseFee, int minutes) {
            super(name, baseFee);
            if (minutes <= 0) throw new IllegalArgumentException("invalid minutes");
            this.minutes = minutes;
        }
        @Override double fee() { return getBaseFee() + (minutes > 30 ? 5 : 0); }
    }

    static class Booking {
        private final String customer;
        private final List<Activity> activities = new ArrayList<>();
        Booking(String customer) { this.customer = customer; }
        void addActivity(Activity activity) { activities.add(activity); }
        double highestFee() {
            double highest = 0;
            for (Activity activity : activities) highest = Math.max(highest, activity.fee());
            return highest;
        }
    }

    public static void main(String[] args) {
        Booking booking = new Booking("Learner");
        if (booking.highestFee() != 0) throw new AssertionError();
        booking.addActivity(new Activity("Basic", 10));
        booking.addActivity(new TimedActivity("Short", 8, 30));
        if (booking.highestFee() != 10) throw new AssertionError();
        Activity longer = new TimedActivity("Long", 8, 31);
        booking.addActivity(longer);
        try {
            longer.setBaseFee(Double.NaN);
            throw new AssertionError();
        } catch (IllegalArgumentException expected) {
            if (booking.highestFee() != 13) throw new AssertionError();
        }
    }
}
```

The loop calls `fee()` without testing the type. Dynamic dispatch selects the implementation for each activity. The three fees are 10, 8 and 13, so `booking.highestFee()` returns 13.

## File Organisation and Processing

Sources: [9618/42 · May/June 2023 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_42.pdf#page=30); [9618/42 · May/June 2023 · Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_42.pdf#page=34); [9618/32 · May/June 2024 · Q7(a), 7(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=8); [9618/32 · May/June 2024 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=9); [9618/31 · October/November 2023 · Q4(a), 4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=4); [9618/31 · May/June 2024 · Q4(a), 4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=7); [9618/41 · May/June 2025 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=18); [9618/41 · May/June 2025 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_41.pdf#page=26).

| Organisation | Arrangement | Access | Suitable use |
|---|---|---|---|
| serial | records in arrival order, no key order | read through until found | append-only logs |
| sequential | records in key order | efficient ordered batch processing | payroll/report runs |
| random/direct | calculated address or key lookup | jump to likely record location | frequent individual lookup/update |

Java text processing normally uses `BufferedReader`/`BufferedWriter`. For true random access, `RandomAccessFile` supports `seek()` to a byte position. File formats must define field order, delimiter and validation rules.

### Worked file modes — write, append and read

- **write** creates a new file or replaces an existing file when a complete new dataset is produced
- **append** adds records after existing content without rewriting earlier records, which suits serial logs
- **read** retrieves records and must detect end-of-file, split fields and validate conversions

```java
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.List;

class Ch20TextFileModesDemo {
    static void writeRecords(Path path, List<String> records) throws Exception {
        Files.write(path, records); // create or replace
    }
    static void appendRecord(Path path, String record) throws Exception {
        Files.writeString(path, record + System.lineSeparator(),
                StandardOpenOption.CREATE, StandardOpenOption.APPEND);
    }
    static List<String> readRecords(Path path) throws Exception {
        return Files.readAllLines(path);
    }
    public static void main(String[] args) throws Exception {
        Path path = Files.createTempFile("ch20-records-", ".txt");
        try {
            writeRecords(path, List.of("S01,18.5", "S02,21.0"));
            appendRecord(path, "S03,19.5");
            List<String> records = readRecords(path);
            if (records.size() != 3 || !records.get(2).startsWith("S03,")) {
                throw new AssertionError();
            }
        } finally {
            Files.deleteIfExists(path);
        }
    }
}
```

This example demonstrates file modes only. It returns raw lines. The practice solution below validates each `sensorID,reading` line before creating an object.

### Worked random-file record update

A random file needs fixed-size records or an index that maps each key to a byte position. This example uses 44-byte records: an integer ID, a space-padded name occupying 16 UTF-16 code units (two bytes each) and a double reading. A supplementary character uses two units. Reject malformed names or names longer than 16 units before writing any part of a record. `seek(recordNumber * RECORD_SIZE)` jumps directly to a record; updating only the reading seeks to its field offset.

```java
import java.io.RandomAccessFile;
import java.nio.file.Files;
import java.nio.file.Path;

class Ch20RandomFileDemo {
    static final int NAME_LENGTH = 16;
    static final int RECORD_SIZE = 4 + NAME_LENGTH * 2 + 8;

    static void writeRecord(RandomAccessFile file, int recordNumber,
                            int id, String name, double reading) throws Exception {
        if (name == null || name.length() > NAME_LENGTH
                || !java.nio.charset.StandardCharsets.UTF_16BE.newEncoder().canEncode(name))
            throw new IllegalArgumentException("invalid name or too long");
        file.seek((long) recordNumber * RECORD_SIZE);
        file.writeInt(id);
        String padded = String.format("%-" + NAME_LENGTH + "s", name);
        for (int index = 0; index < NAME_LENGTH; index++) file.writeChar(padded.charAt(index));
        file.writeDouble(reading);
    }

    static void updateReading(RandomAccessFile file, int recordNumber,
                              double reading) throws Exception {
        if (recordNumber < 0 || recordNumber >= file.length() / RECORD_SIZE)
            throw new IllegalArgumentException("record does not exist");
        long readingOffset = (long) recordNumber * RECORD_SIZE + 4 + NAME_LENGTH * 2;
        file.seek(readingOffset);
        file.writeDouble(reading);
    }

    static double readReading(RandomAccessFile file, int recordNumber) throws Exception {
        long readingOffset = (long) recordNumber * RECORD_SIZE + 4 + NAME_LENGTH * 2;
        file.seek(readingOffset);
        return file.readDouble();
    }

    public static void main(String[] args) throws Exception {
        Path path = Files.createTempFile("ch20-random-", ".dat");
        try (RandomAccessFile file = new RandomAccessFile(path.toFile(), "rw")) {
            writeRecord(file, 0, 101, "North", 18.5);
            writeRecord(file, 1, 102, "South", 20.0);
            updateReading(file, 1, 22.25);
            if (readReading(file, 1) != 22.25) throw new AssertionError();
            String pair = "\uD83D\uDE00"; // one character, two UTF-16 units
            writeRecord(file, 2, 103, "12345678901234" + pair, 7);
            long end = file.length();
            try {
                writeRecord(file, 3, 104, "123456789012345" + pair, 9);
                throw new AssertionError("overlong name accepted");
            } catch (IllegalArgumentException expected) {
                if (file.length() != end) throw new AssertionError("partial record");
            }
        } finally {
            Files.deleteIfExists(path);
        }
    }
}
```

Random access is appropriate for frequent individual lookup or update. It is not automatically best for a complete ordered batch, where a sequential file can be simpler and more efficient.

## Worked Example 3 — HashTable with Linear Probing

For size 7, keys 10 and 17 both hash to index 3. Key 10 occupies index 3; key 17 probes index 4. Searches must repeat the identical probe sequence and stop after at most seven attempts.

This table implements dictionary insertion and lookup. It requires positive capacity and reserves `null` for a missing key, so insertion rejects null values before changing any slot.

```java
class Ch20HashTableDemo {
    static class HashTable {
        private final Integer[] keys;
        private final String[] values;
        HashTable(int size) {
            if (size <= 0) throw new IllegalArgumentException("capacity");
            keys = new Integer[size];
            values = new String[size];
        }
        boolean insert(int key, String value) {
            if (value == null) return false;
            int index = Math.floorMod(key, keys.length);
            for (int count = 0; count < keys.length; count++) {
                if (keys[index] == null || keys[index] == key) {
                    keys[index] = key; values[index] = value; return true;
                }
                index = (index + 1) % keys.length;
            }
            return false;
        }
        String find(int key) {
            int index = Math.floorMod(key, keys.length);
            for (int count = 0; count < keys.length; count++) {
                if (keys[index] == null) return null;
                if (keys[index] == key) return values[index];
                index = (index + 1) % keys.length;
            }
            return null;
        }
    }
    public static void main(String[] args) {
        HashTable table = new HashTable(7);
        if (!table.insert(10, "A") || !table.insert(17, "B")) throw new AssertionError();
        if (table.insert(10, null) || table.insert(24, null)) throw new AssertionError();
        if (!"A".equals(table.find(10)) || !"B".equals(table.find(17))) throw new AssertionError();
    }
}
```

## Exception Handling

Sources: [9618/33 · October/November 2025 · Q12(a), 12(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=14); [9618/32 · October/November 2023 · Q12(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=9); [9618/32 · October/November 2025 · Q10(a), 10(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=15); [9618/31 · October/November 2025 · Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=14); [9618/31 · October/November 2023 · Q8(b), 8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=6). Theory answers define the event and response; practical criteria additionally require opening/reading/closing and appropriate catch/output.

An **exception** is an unexpected event during execution that disrupts the normal instruction flow and may terminate the program. **Exception handling** responds to the event so that the program can report or recover from it instead of halting unexpectedly. Causes include invalid input, missing files, coding errors and hardware/device failures. In Java, put the operation in `try` and handle the appropriate exception in `catch`, with a meaningful error message. Examples include `FileNotFoundException`, `IOException` and `NumberFormatException`. A `finally` block or try-with-resources can ensure files are closed.

Use exception handling when an operation can fail outside the normal return-value path and the program can recover, report or clean up meaningfully: a missing/unreadable file, malformed numeric input, an invalid object value or an unavailable record. Catch the **most specific** suitable exception at the smallest useful boundary. Do not use exceptions as a substitute for ordinary range tests or loop decisions, and do not catch `Exception` merely to hide a programming fault.

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

class Ch20FileDemo {
    static java.util.OptionalDouble average(Path path) {
        double total = 0;
        int count = 0;
        try (BufferedReader reader = Files.newBufferedReader(path)) {
            String line;
            while ((line = reader.readLine()) != null) {
                try {
                    double value = Double.parseDouble(line.trim());
                    if (!Double.isFinite(value)) throw new NumberFormatException("non-finite");
                    total += value;
                    count++;
                } catch (NumberFormatException error) {
                    System.out.println("Invalid number skipped: " + line);
                }
            }
        } catch (IOException error) {
            System.out.println("File could not be read: " + error.getMessage());
            return java.util.OptionalDouble.empty();
        }
        return count == 0 ? java.util.OptionalDouble.empty() : java.util.OptionalDouble.of(total / count);
    }
    public static void main(String[] args) {
        if (average(Path.of("file-that-does-not-exist.txt")).isPresent()) throw new AssertionError();
    }
}
```

## Worked Example 4 — Select the Exception Boundary

Assume the running total fits in a `double`. A file containing −5 and 5 has a valid mean of zero. An empty result signals that no mean is available, with a diagnostic for an I/O failure.

Place the outer `IOException` handler around opening and reading the file. Place the inner `NumberFormatException` handler around one record conversion. A malformed row is then reported and skipped without discarding later valid rows. Catching every exception around the entire method would hide programming faults and stop useful recovery.

## Class Design and Exceptions Drill

A nature centre lends binoculars for up to 7 days and cameras for up to 2 days. Every item has a unique tag and a condition score from 0 to 5. A loan groups items that can be lent again after return. Staff import the scores from a text file.

1. Design suitable classes. Give each a responsibility and show how a loan can obtain the correct time limit for each item. Justify your relationships. **[4]**
2. Use your design to illustrate a class and object instance, an attribute and method, encapsulation using a getter and validated setter, inheritance, polymorphism and aggregation. If your design omits a feature, extend it or use a separate example to illustrate that feature. **[6]**
3. Define an exception and explain why handling it matters. Decide where to handle a non-numeric score and where to handle an unreadable file. Explain each choice. **[4]**

### Class Design and Exceptions Drill Answers

1. One design stores the tag and score in `Item` **[1]**. `Camera` and `Binoculars` specialise the loan limit **[1]**. `Loan` groups independently existing items **[1]** and calls each item's `limitDays()` to obtain 2 or 7 without duplicating rules **[1]**. Other coherent designs can earn full credit, including a separate policy object for the time limit.
2. `Camera` is a class and camera C4 is an object or instance **[1]**. Its score is an attribute and `limitDays()` a method **[1]**. Encapsulation keeps the score private, with a getter to read it and a setter rejecting values outside 0–5 **[1]**. The camera inherits shared state from `Item` **[1]**. Polymorphism selects the appropriate override when the same method is called through an `Item` reference **[1]**. A loan aggregates items that continue to exist after the loan ends **[1]**. Mark parts 1 and 2 independently. For a policy-based design, `CameraPolicy` can inherit from `LoanPolicy` and override `limitDays()`. Calling this method through a `LoanPolicy` reference demonstrates polymorphism.
3. An exception interrupts normal execution **[1]**. Handling it permits reporting or recovery instead of an uncontrolled stop **[1]**. Catch `NumberFormatException` inside the loop to report one bad score and continue **[1]**. Catch `IOException` around file access to report a failed import because the remaining rows may be inaccessible **[1]**.

## File Organisation Transfer Drill

For each task write Java code. Assume valid input records and distinct source and destination files. Use UTF-8 and one record per line in the text files. **[9]**

1. A serial log stores `account,amount` in arrival order. Append `A,7`, then output every transaction for account A in that order. The existing file ends with a newline or is empty.
2. A sequential file contains `integerID,name` in ascending numeric ID order. Insert `7,Lee` into a new version in one pass. ID 7 is absent and the input may be empty.
3. A random file stores one four-byte Java integer per record. Overwrite the existing record at zero-based index 2 with 50.

### File Organisation Transfer Drill Answers

1. Append and close **[1]**. Reopen and scan the whole log, selecting the exact account **[1]**. Output matching lines in order and close the reader **[1]**.
2. Read the old file and create a separate output **[1]**. Compare numeric IDs and insert once before the first larger key or at EOF **[1]**. Copy every old line once and close both files **[1]**.
3. Open for read/write **[1]**, seek to byte 8 **[1]**, write one integer and close **[1]**.

```java
import java.io.*;
import java.nio.file.*;
import java.util.List;

class FileTransfer {
    static void appendAndScan(Path log) throws IOException {
        Files.write(log, List.of("A,7"), StandardOpenOption.APPEND);
        try (BufferedReader input = Files.newBufferedReader(log)) {
            String line;
            while ((line = input.readLine()) != null)
                if (line.startsWith("A,")) System.out.println(line);
        }
    }
    static void insert(Path source, Path target) throws IOException {
        try (BufferedReader in = Files.newBufferedReader(source);
             BufferedWriter out = Files.newBufferedWriter(target)) {
            boolean done = false;
            String line;
            while ((line = in.readLine()) != null) {
                int id = Integer.parseInt(line.split(",", 2)[0]);
                if (!done && id > 7) {
                    out.write("7,Lee");
                    out.newLine();
                    done = true;
                }
                out.write(line);
                out.newLine();
            }
            if (!done) {
                out.write("7,Lee");
                out.newLine();
            }
        }
    }
    static void update(Path path) throws IOException {
        try (RandomAccessFile file = new RandomAccessFile(path.toFile(), "rw")) {
            file.seek(2L * Integer.BYTES);
            file.writeInt(50);
        }
    }
    public static void main(String[] args) throws IOException {
        Path source = Files.createTempFile("source", ".txt");
        Path target = Files.createTempFile("target", ".txt");
        try {
            Files.write(source, List.of("A,3", "AA,4"));
            appendAndScan(source); // A,3 then A,7
            Files.write(source, List.of("2,Ali", "10,Jo"));
            insert(source, target);
            if (!Files.readAllLines(target).equals(List.of("2,Ali", "7,Lee", "10,Jo")))
                throw new AssertionError();
            Files.write(target, new byte[12]);
            update(target);
            try (DataInputStream in = new DataInputStream(Files.newInputStream(target))) {
                if (in.readInt() != 0 || in.readInt() != 0 || in.readInt() != 50)
                    throw new AssertionError();
            }
        } finally {
            Files.deleteIfExists(source);
            Files.deleteIfExists(target);
        }
    }
}
```

## Required Ideas and Exam Language

- Identify the paradigm from its defining control model.
- For low-level code, state the addressing mode and effective address.
- For declarative code, distinguish a known fact from a general rule and a tested goal.
- Explain containment as has-a and inheritance as is-a.
- Explain polymorphism as the same method call selecting an overridden implementation.
- Match file organisation to the access pattern and catch specific Java exceptions.

## Common Confusions

- [ ] I do not include low-level or declarative tasks in Paper 4 practice.
- [ ] I distinguish direct from indirect addressing.
- [ ] I base `JPE`/`JPN` on the preceding comparison.
- [ ] I do not treat a failed declarative goal as a false fact unless the question defines that meaning.
- [ ] I keep fields private and validate through constructors/setters.
- [ ] I distinguish serial arrival order from sequential key order.
- [ ] I never leave a Java catch block empty.
- [ ] I plan in pseudocode and implement executable Paper 4 solutions in Java.

## Worked Examples

The four examples cover Paper 3 low-level/declarative reasoning and Paper 4 Java data structures, files and exceptions.

## 10-Mark Quick Check

1. Define a programming paradigm. **[1]**
2. State one characteristic of low-level programming. **[1]**
3. State one characteristic of imperative programming. **[1]**
4. Use a weather station's rain gauge to illustrate the difference between a class, an object instance and a property/attribute. **[3]**
5. State one characteristic of declarative programming. **[1]**
6. Identify the addressing modes in `LDM #5`, `LDI 20` and `LDX 20`. **[3]**

**Total: 10 marks**

## Quick Check Answers

1. A recognised approach/style for expressing and structuring programs. **[1]**
2. It uses instructions close to machine operations / exposes registers, memory or addressing modes / is machine dependent. **[1]**
3. It changes program state through an ordered sequence of commands, using variables and control structures. **[1]**
4. A class such as `RainGauge` defines a type **[1]**. The station's rooftop gauge is one instance of that class **[1]**. Its `rainfallMM` attribute stores the amount measured by that particular gauge **[1]**. **[3]**
5. It states facts/rules/goals describing what must be true rather than an ordered procedure for how to achieve it. **[1]**
6. Immediate, indirect, indexed. **[3]**

## 20-Mark Exam Practice

Write a Java class `SensorReading` and a loader.

1. Create private sensor ID and reading fields, a constructor, getters and a setter accepting readings from `-50.0` to `150.0` inclusive. Use a non-blank string ID. Reject non-finite or out-of-range readings with `IllegalArgumentException`. **[8]**
2. File processing:
   - **(a)** Write `loadReadings(Path path)` to read UTF-8 `sensorID,reading` records into an `ArrayList<SensorReading>`. Require exactly two fields per line. Report and skip malformed records, including invalid IDs and readings. On any I/O failure, including a decoding error after earlier valid rows, report the failure and return an empty list. **[5]**
   - **(b)** A fixed-length random file stores each record in 24 bytes: a 16-byte ID followed by an 8-byte `double`. Write `updateReading(RandomAccessFile file, long recordIndex, double newReading)` to update an existing record by zero-based index. Apply the reading checks from part 1. Reject missing records before writing, using `IllegalArgumentException` or `EOFException`. Leave the file open for the caller. **[3]**
3. Record inputs, expected results and actual results for four test groups. Test both boundaries separately, then a rejected update. In the file group, check that a non-numeric reading, an extra-field row and a blank ID are skipped before valid data. Test an invalid UTF-8 byte after many valid rows. Attempt to update a missing record and show the file is unchanged. **[4]**

**Total: 20 marks**

<span id="20-marks-practice-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

### 20 Marks Practice Indicative Marking Points

1. Class and private fields **[2]**; constructor rejects blank IDs **[1]** and validates the initial reading **[1]**; getters **[1]**; inclusive boundary test **[1]**; valid update **[1]**; throws `IllegalArgumentException` for invalid input **[1]**. **[8]**
2. **(a)** Correct return collection and guaranteed closure **[1]**. Read and split each row, rejecting any field count other than two, including extra empty fields **[1]**. Convert and add valid objects **[1]**. Report invalid rows and continue **[1]**. Report an `IOException` and return no records even after earlier successful reads **[1]**. **[5]**

   **(b)** Validates the reading and existing index before writing **[1]**. Seeks to `recordIndex * 24L + 16L` **[1]**. Writes the double at that position and leaves the file open for the caller on both success and rejection **[1]**. Accept either stated exception for a missing record. **[3]**
3. One mark per complete group with input, expected result and actual evidence. For the file mark, show recovery from all three bad row types, an empty result after a read failure and rejection of a missing record without a write. **[4]**

Run the reference class to check all four groups and verify that changing record 1 in the separate 24-byte layout preserves record 0. The long text input makes the reader process valid rows before it encounters the invalid byte.

```java
import java.io.*;
import java.nio.file.*;
import java.util.ArrayList;

class SensorReading {
    private final String sensorID;
    private double reading;

    SensorReading(String id, double value) {
        if (id == null || id.isBlank()) throw new IllegalArgumentException("missing ID");
        sensorID = id;
        setReading(value);
    }
    String getSensorID() { return sensorID; }
    double getReading() { return reading; }
    static void validate(double value) {
        if (!Double.isFinite(value) || value < -50 || value > 150)
            throw new IllegalArgumentException("invalid reading");
    }
    void setReading(double value) {
        validate(value);
        reading = value;
    }
    static ArrayList<SensorReading> loadReadings(Path path) {
        ArrayList<SensorReading> rows = new ArrayList<>();
        try (BufferedReader input = Files.newBufferedReader(path)) {
            String line;
            while ((line = input.readLine()) != null) {
                try {
                    String[] fields = line.split(",", -1);
                    if (fields.length != 2) throw new IllegalArgumentException("field count");
                    rows.add(new SensorReading(fields[0], Double.parseDouble(fields[1])));
                } catch (IllegalArgumentException error) {
                    System.out.println("Skipped " + line);
                }
            }
        } catch (IOException error) {
            System.out.println("Input failed: " + error.getMessage());
            rows.clear();
        }
        return rows;
    }
    static void updateReading(RandomAccessFile file, long recordIndex, double newReading)
            throws IOException {
        validate(newReading);
        if (recordIndex < 0 || recordIndex >= file.length() / 24)
            throw new IllegalArgumentException("record does not exist");
        file.seek(recordIndex * 24L + 16);
        file.writeDouble(newReading);
    }
    static void check(String input, Object expected, Object actual) {
        boolean pass = java.util.Objects.equals(expected, actual);
        System.out.printf("%s | expected %s | actual %s | %s%n",
                input, expected, actual, pass ? "PASS" : "FAIL");
        if (!pass) throw new AssertionError(input);
    }

    public static void main(String[] args) throws IOException {
        SensorReading item = new SensorReading("A", -50);
        check("lower bound -50", -50.0, item.getReading());
        item.setReading(150);
        check("upper bound 150", 150.0, item.getReading());
        boolean rejected = false;
        try { item.setReading(150.1); }
        catch (IllegalArgumentException expected) { rejected = true; }
        check("reject 150.1, retain 150", true, rejected && item.getReading() == 150);
        Path path = Files.createTempFile("sensor", ".tmp");
        try {
            Files.writeString(path, "A,bad\nB,2.0,\n ,1\nC,3.5\n");
            ArrayList<SensorReading> rows = loadReadings(path);
            check("A,bad / B,2.0, / blank ID,1 / C,3.5", "1:C:3.5", rows.size() + ":"
                    + rows.get(0).getSensorID() + ":" + rows.get(0).getReading());
            Files.writeString(path, "A,1\n".repeat(9000));
            Files.write(path, new byte[]{(byte) 0xFF}, StandardOpenOption.APPEND);
            check("9000 valid rows then invalid UTF-8", 0, loadReadings(path).size());
            try (RandomAccessFile file = new RandomAccessFile(path.toFile(), "rw")) {
                file.setLength(0);
                file.write(new byte[16]); file.writeDouble(1);
                byte[] before = Files.readAllBytes(path);
                for (double invalid : new double[]{Double.NaN, Double.POSITIVE_INFINITY, -51, 151}) {
                    try { updateReading(file, 0, invalid); throw new AssertionError("invalid update"); }
                    catch (IllegalArgumentException expected) { }
                    if (!java.util.Arrays.equals(before, Files.readAllBytes(path)))
                        throw new AssertionError("rejected update changed the file");
                }
                boolean missing = false;
                try { updateReading(file, 1, 2); }
                catch (IllegalArgumentException | EOFException expected) { missing = true; }
                check("index 1 in a one-record file: rejected and unchanged",
                        true, missing && java.util.Arrays.equals(before, Files.readAllBytes(path)));
                // Set up the next record independently of the rejected call's file position.
                file.seek(file.length());
                file.write(new byte[16]); file.writeDouble(2);
                updateReading(file, 1, 3.5);
                file.seek(16);
                if (file.readDouble() != 1) throw new AssertionError();
                file.seek(40);
                if (file.readDouble() != 3.5 || file.length() != 48) throw new AssertionError();
            }
        } finally {
            Files.deleteIfExists(path);
        }
    }
}
```

## Final Revision Checklist

- [ ] I can distinguish imperative, Object-Oriented, declarative and low-level paradigms.
- [ ] I can trace all five addressing modes and conditional jumps.
- [ ] I can write and evaluate facts, rules, variables and goals.
- [ ] I can explain encapsulation, containment, inheritance and polymorphism.
- [ ] I can select serial, sequential or random file organisation.
- [ ] I can implement Java file handling and specific exception recovery.
- [ ] I can plan with pseudocode and produce tested Java console programs.
