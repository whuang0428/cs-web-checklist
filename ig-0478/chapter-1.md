# IGCSE 0478 Chapter 1: Data Representation

<div class="chapter-meta"><strong>IGCSE 0478 · Paper 1</strong><span>0478 · 2026–2028 · Version 6</span></div>

## Official Syllabus Checklist

Revise: binary and hexadecimal; text, sound and images; storage units, file-size calculations and compression.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


<span id="_3-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to convert, calculate, represent and justify.

### Convert values

<span lang="zh-CN">先确定数制和位数，再选择正确的转换方法。</span>

- Convert accurately between binary, denary and hexadecimal.
- Use one hexadecimal digit to represent exactly four binary bits.
- Check that an unsigned 8-bit value stays within the range 0 to 255.

**Exam cue:** Show working and preserve leading zeroes when the bit pattern matters.

### Calculate storage

<span lang="zh-CN">把题目给出的每个量和单位都写进计算过程。</span>

- Calculate image size from resolution and colour depth.
- Calculate sound size from sample rate, sample resolution and duration.
- Convert consistently between bits, bytes, KiB, MiB and GiB.

**Exam cue:** State the formula, substitute values, then give the final unit.

### Represent media

<span lang="zh-CN">说明数据如何被编码，而不只是列出术语。</span>

- Explain how ASCII or Unicode assigns binary codes to characters.
- Link sample rate and sample resolution to sound quality and file size.
- Link image resolution and colour depth to quality and storage requirements.

**Exam cue:** Describe both the representation method and its effect on quality or size.

### Choose compression

<span lang="zh-CN">根据文件用途判断是否可以丢失数据。</span>

- Choose lossless compression when the original data must be reconstructed exactly.
- Choose lossy compression when a smaller file is worth some permanent quality loss.
- Explain how run-length encoding replaces repeated data with a value and count.

**Exam cue:** Justify the method using the file content and the user's requirement.

---

## 1.1 Number Systems
### Why computers use binary

Sources: [0478/12 · May/June 2024 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=5); [0478/11 · October/November 2023 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=5); [0478/12 · February/March 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=4).

#### Exam-style answer
> Computers use logic gates and switches with two logical states, represented by **1 and 0**. Data is converted into binary so these circuits can process it and storage can hold it as bit patterns.
>

Inside the processor, **logic gates process these binary values** and **registers store the current data, instructions or intermediate results as bit patterns**. This is why the same two-state representation is used for both processing and temporary storage.

#### Required ideas / marking points
+ **transistors**
+ **logic circuits**
+ **two states**
+ **on/off**
+ **1 and 0**
+ **processed / stored**

#### Common weak answer
> Computers use binary because computers understand binary.
>

This is too vague. It does not explain **why**.

---

### Number system definitions

Sources: [0478/12 · October/November 2024 · Q3(a)(i), Q3(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=4); [0478/13 · October/November 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=4); [0478/12 · February/March 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=5); [0478/12 · May/June 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=5); [0478/11 · October/November 2025 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=6).

| Number system | Base | Digits used | Key point |
| --- | ---: | --- | --- |
| Denary | 10 | 0–9 | normal human number system |
| Binary | 2 | 0 and 1 | used by computers |
| Hexadecimal | 16 | 0–9 and A–F | shorter representation of binary |


#### Exam-style facts
+ 8-bit unsigned binary range: **0 to 255**
+ 1 hexadecimal digit = **4 bits**
+ A in hexadecimal = **10**
+ F in hexadecimal = **15**

For syllabus conversion questions, positive binary values may be up to **16 bits** long. Keep every bit given in the question and preserve leading zeros when a fixed width is required.

---

### Binary ↔ denary

Sources: [0478/12 · February/March 2023 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=9); [0478/12 · October/November 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=7); [0478/11 · October/November 2023 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=4); [0478/13 · October/November 2024 · Q1(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=4); [0478/13 · October/November 2025 · Q1(b)(i), Q1(b)(ii), Q1(b)(iii), Q1(b)(iv)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=5).

#### Binary to denary
Example:

```latex
Binary: 10110100

128 64 32 16 8 4 2 1
 1   0  1  1 0 1 0 0

= 128 + 32 + 16 + 4
= 180
```

#### Denary to binary
Example: convert 53 to 8-bit binary.

```latex
53 = 32 + 16 + 4 + 1

128 64 32 16 8 4 2 1
 0   0  1  1 0 1 0 1

Answer = 00110101
```

#### Common mistake
| Mistake | Correction |
| --- | --- |
| writing `110101` when question asks for 8-bit | write `00110101` |
| missing working | show place values or addition |
| treating binary as normal denary digits | binary place values are 128, 64, 32, 16... |


---

### Hexadecimal ↔ binary

Sources: [0478/12 · February/March 2023 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=9); [0478/13 · May/June 2024 · Q3(a)(i), Q3(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=4); [0478/11 · October/November 2023 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=5); [0478/12 · October/November 2025 · Q1(c), Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=6); [0478/13 · October/November 2024 · Q1(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=4).

#### Conversion table
| Binary | Hex | Denary | Binary | Hex | Denary |
| --- | --- | ---: | --- | --- | ---: |
| 0000 | 0 | 0 | 1000 | 8 | 8 |
| 0001 | 1 | 1 | 1001 | 9 | 9 |
| 0010 | 2 | 2 | 1010 | A | 10 |
| 0011 | 3 | 3 | 1011 | B | 11 |
| 0100 | 4 | 4 | 1100 | C | 12 |
| 0101 | 5 | 5 | 1101 | D | 13 |
| 0110 | 6 | 6 | 1110 | E | 14 |
| 0111 | 7 | 7 | 1111 | F | 15 |

**Direct conversion by division.** To convert a positive denary integer to hexadecimal, divide by 16, record the remainder as one hex digit, then divide the integer quotient again. Stop at quotient 0. For denary 431:

| Dividend | Quotient | Remainder | Hex digit |
|---:|---:|---:|---|
| 431 | 26 | 15 | F |
| 26 | 1 | 10 | A |
| 1 | 0 | 1 | 1 |

Read the remainders **from bottom to top** to get `1AF`. Check by place value: `1 × 256 + 10 × 16 + 15 = 431`. Denary zero is written as `0`.

#### Binary to hexadecimal
Example:

```latex
Binary: 100010100001

Split into nibbles:
1000 1010 0001

Convert each nibble:
1000 = 8
1010 = A
0001 = 1

Answer = 8A1
```

#### Hexadecimal to binary
Example:

```latex
Hex: 7B

7 = 0111
B = 1011

Answer = 01111011
```

#### Common mistake
| Mistake | Why it is weak |
| --- | --- |
| not grouping into 4 bits | hex conversion depends on nibbles |
| writing A as 11 | A = 10, B = 11 |
| dropping leading zeros in a required binary answer | one hex digit must become 4 bits |


---

### Hexadecimal uses

Sources: [0478/13 · May/June 2024 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=4); [0478/13 · May/June 2024 · Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=5); [0478/12 · February/March 2024 · Q8(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=12); [0478/12 · May/June 2023 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=4); [0478/11 · May/June 2025 · Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=6); [0478/11 · October/November 2024 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=10).

| Use | Why hexadecimal is suitable |
| --- | --- |
| HTML colour codes | 6 hex digits represent RGB values, e.g. `#FF0000` |
| MAC addresses | shorter way to display a long binary address |
| IPv6 addresses | shorter and easier than binary |
| Error codes | easier for programmers to read |
| Memory dumps | compact way to display memory contents |
| Assembly / machine code | shorter representation of binary instructions |


#### Exam-style answer
> Hexadecimal is used because it is a shorter representation of binary, easier for humans / programmers to read, and easier to convert to binary than denary.
>

---

## Binary Operations
### Binary addition

Sources: [0478/11 · May/June 2023 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=4); [0478/12 · October/November 2023 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=4); [0478/12 · May/June 2024 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=5); [0478/13 · October/November 2023 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=5); [0478/13 · October/November 2024 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=4).

#### Rules
| Addition | Result |
| --- | --- |
| 0 + 0 | 0 |
| 0 + 1 | 1 |
| 1 + 0 | 1 |
| 1 + 1 | 10, write 0 carry 1 |
| 1 + 1 + 1 | 11, write 1 carry 1 |


#### Example
```latex
   01100101
 + 01110000
 = 11010101
```

#### Assessment focus
A complete solution should show:

1. correct nibbles / final binary answer  
2. correct working / carries  
3. identifying overflow if result cannot fit in 8 bits

---

### Overflow

Sources: [0478/11 · May/June 2023 · Q1(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=4); [0478/12 · May/June 2025 · Q1(f)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=6); [0478/13 · May/June 2023 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_13.pdf#page=4); [0478/12 · October/November 2023 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=4); [0478/13 · October/November 2024 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=4).

#### Definition
> Overflow occurs when the result is too large to be stored in the number of bits available.
>

#### For 8-bit unsigned binary
+ Maximum value = **255**
+ If result is greater than 255, overflow occurs.
+ If a 9th bit is produced in an 8-bit register, overflow occurs.

#### Exam-style answer
> Overflow occurs because the result is greater than 255 / too large to be stored in 8 bits.
>

#### Common mistake
> Overflow happens when there is a carry.
>

Not always enough. A carry inside the calculation is normal. You need to say **the final result cannot be stored in the available number of bits**.

---

### Logical binary shift

Sources: [0478/12 · October/November 2024 · Q3(d)(i), Q3(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=5); [0478/12 · October/November 2025 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_12.pdf#page=7); [0478/12 · May/June 2023 · Q2(b)(i), Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=4); [0478/12 · October/November 2023 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=4); [0478/12 · February/March 2024 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=13).

#### Rules
| Shift | Effect on positive binary integer |
| --- | --- |
| left shift 1 place | ×2, if no significant bit is lost |
| left shift 2 places | ×4, if no significant bit is lost |
| right shift 1 place | ÷2 |
| right shift 2 places | ÷4 |


#### Important details
+ Bits shifted out of the register are **lost**.
+ Zeros are shifted in from the opposite side.
+ For right shifts, the result may be rounded down because lost bits are discarded.

#### Example
```latex
Original: 01111000

Right shift 2 places:
00011110

Denary:
16 + 8 + 4 + 2 = 30
```

#### Exam-style answer structure
1. Show the binary number after the shift.  
2. Convert to denary if asked.  
3. Explain ×2 / ÷2 effect if asked.

---

### Two's complement

Sources: [0478/12 · February/March 2024 · Q8(b)(i), Q8(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=13); [0478/11 · May/June 2023 · Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=4); [0478/12 · May/June 2024 · Q3(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=5); [0478/13 · May/June 2025 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=6); [0478/12 · October/November 2023 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=4).

### 8-bit two's complement range
| Bits | Range |
| --- | --- |
| 8-bit two's complement | -128 to +127 |


#### Positive numbers
Positive numbers look like normal binary, but the leftmost bit is `0`.

Example:

```latex
+45 = 00101101
```

#### Negative denary to 8-bit two's complement
Example: convert -38 to 8-bit two's complement.

Step 1: write +38 in binary.

```latex
+38 = 00100110
```

Step 2: flip all bits.

```latex
11011001
```

Step 3: add 1.

```latex
11011010
```

Answer:

```latex
-38 = 11011010
```

#### Two's complement binary to denary
Example:

```latex
11101010
```

Because the leftmost bit is 1, it is negative.

Use column values:

```latex
-128 64 32 16 8 4 2 1
  1   1  1  0 1 0 1 0

= -128 + 64 + 32 + 8 + 2
= -22
```

#### Common mistake
| Mistake | Correction |
| --- | --- |
| treating MSB as simply "negative sign" | MSB has value `-128` in 8-bit two's complement |
| forgetting to add 1 after flipping | negative conversion needs flip + add 1 |
| using unsigned range 0–255 for two's complement | two's complement 8-bit range is -128 to +127 |


---

## 1.2 Text, Sound and Images
### Text representation

Sources: [0478/12 · February/March 2024 · Q1(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=4); [0478/11 · October/November 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=9); [0478/12 · May/June 2023 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=5); [0478/13 · October/November 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=9); [0478/13 · October/November 2024 · Q2(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=5).

#### Character set
> A character set is a set of characters and the codes used to represent them.
>

#### How text is stored
> Each character is given a unique binary code. The codes are stored in sequence.
>

Example: the word `RED`

```latex
R code stored first
E code stored second
D code stored third
```

---

### ASCII vs Unicode

Sources: [0478/11 · October/November 2023 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=7); [0478/13 · October/November 2024 · Q2(d)(ii), Q2(d)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=5); [0478/11 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=7).

| Feature | ASCII | Unicode |
| --- | --- | --- |
| Character range | smaller | much larger |
| Languages | mainly English / limited characters | many languages |
| Symbols/emojis | limited | can represent symbols and emojis |
| Storage | 7-bit codes, commonly stored in one byte each | depends on the encoding and the text |


#### Exam-style answer
> Unicode covers more characters than ASCII. In UTF-8, each ASCII character takes one byte. For example, `RED` needs three bytes in both byte-stored ASCII and UTF-8. Other characters can take more space, such as `é` (U+00E9), which takes two bytes in UTF-8.
>

#### Common mistake
> Unicode is just another name for ASCII.
>

Wrong. Unicode has a much larger character set.

---

### Sound representation

Sources: [0478/11 · October/November 2023 · Q5(a), Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=7); [0478/12 · October/November 2023 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_12.pdf#page=5); [0478/13 · May/June 2025 · Q1(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_13.pdf#page=6); [0478/11 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=5); [0478/12 · February/March 2024 · Q1(c)(i), Q1(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m24_ms_12.pdf#page=4).

#### Key terms
| Term | Meaning |
| --- | --- |
| Sample rate | number of samples taken per second |
| Sample resolution / sample depth | number of bits used to store each sample |
| Duration | length of the sound in seconds |
| Channels | mono = 1, stereo = 2 |


#### How sound is sampled
Exam-style wording:

> The amplitude / height of the sound wave is measured at regular time intervals. Each sample is converted into a binary value. The sequence of binary values gives an approximation of the original sound wave.
>

#### Effect of sample rate and sample resolution
| Increase in... | Effect |
| --- | --- |
| sample rate | more samples per second, more accurate recording, larger file size |
| sample resolution | more bits per sample, more accurate amplitude, larger file size |


#### Common mistake
| Student writes | Why weak |
| --- | --- |
| "higher sample rate makes sound louder" | sample rate affects accuracy, not volume |
| "sample resolution is number of samples" | sample resolution is bits per sample |
| "sample rate and resolution reduce file size" | increasing them increases file size |


---

### Image representation

Sources: [0478/11 · May/June 2025 · Q3](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=7); [0478/13 · October/November 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=9); [0478/13 · October/November 2023 · Q7(a), Q7(b), Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=7); [0478/12 · May/June 2025 · Q2(c)(i), Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=7); [0478/12 · February/March 2025 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=5).

#### Key terms
| Term | Meaning |
| --- | --- |
| Pixel | smallest element / dot of an image |
| Image resolution | number of pixels in the image, often width × height |
| Colour depth | number of bits used to represent the colour of one pixel |


#### Effect of resolution and colour depth
| Increase in... | Effect |
| --- | --- |
| resolution | more pixels, better detail, larger file size |
| colour depth | more colours available, larger file size |


#### Exam-style wording
> The file size increases because more bits are needed to store the image.
>

---

## 1.3 Data Storage and File Size
### Units

Sources: [0478/12 · February/March 2023 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=7); [0478/11 · October/November 2025 · Q3(b)(i), Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_11.pdf#page=9); [0478/12 · May/June 2024 · Q1(a), Q1(b), Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=4); [0478/13 · October/November 2025 · Q5(b), Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w25_ms_13.pdf#page=9); [0478/13 · May/June 2024 · Q1(a), Q1(b), Q1(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_13.pdf#page=4).

#### Binary units
| Unit | Size |
| --- | ---: |
| bit | smallest unit, 0 or 1 |
| nibble | 4 bits |
| byte | 8 bits |
| KiB | 1024 bytes |
| MiB | 1024 KiB |
| GiB | 1024 MiB |
| TiB | 1024 GiB |
| PiB | 1024 TiB |
| EiB | 1024 PiB |


#### Exam warning
For IGCSE 0478, use **1024** when converting between successive storage units, as specified in the syllabus. Use **KiB / MiB / GiB** for these binary multiples; for example, 1 MiB = 1024 KiB = 1 048 576 bytes.

---

### Image file size

Sources: [0478/12 · May/June 2024 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s24_ms_12.pdf#page=4); [0478/12 · February/March 2023 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=7).


Calculate the **uncompressed pixel data** using this formula. Metadata is additional data; include it only when the question supplies its size.

#### Formula
```latex
Image file size in bits = width × height × colour depth
```

If answer needs bytes:

```latex
bytes = bits ÷ 8
```

If answer needs KiB:

```latex
KiB = bytes ÷ 1024
```

If answer needs MiB:

```latex
MiB = KiB ÷ 1024
```

#### Example
An image is 800 pixels wide and 600 pixels high. Colour depth is 16 bits.

```latex
File size = 800 × 600 × 16
          = 7 680 000 bits

Bytes = 7 680 000 ÷ 8
      = 960 000 bytes

KiB = 960 000 ÷ 1024
    = 937.5 KiB
```

---

### Sound file size

Sources: [0478/12 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_12.pdf#page=4).


Calculate the **uncompressed sample data**. Use the channel count given in the question; the formula does not include a file header or other metadata.

#### Formula
```latex
Sound file size in bits =
sample rate × sample resolution × duration × number of channels
```

#### Example
A 10-second sound uses:

+ sample rate = 22 016 Hz
+ sample resolution = 8 bits
+ mono = 1 channel

```latex
File size = 22016 × 8 × 10 × 1
          = 1 761 280 bits

Bytes = 1 761 280 ÷ 8
      = 220 160 bytes

KiB = 220 160 ÷ 1024
    = 215 KiB
```

#### Common mistake
| Mistake | Correction |
| --- | --- |
| forgetting to divide by 8 | bits must be converted to bytes |
| forgetting duration | sound size depends on length |
| forgetting stereo channels | stereo means ×2 |
| using 1000 instead of 1024 for KiB | KiB uses 1024 |


---

## Compression
### Why compression is needed

Sources: [0478/13 · October/November 2024 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=5); [0478/11 · October/November 2024 · Q1(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_11.pdf#page=5); [0478/11 · May/June 2025 · Q1(c)(i), Q1(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_11.pdf#page=6); [0478/13 · October/November 2023 · Q7(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_13.pdf#page=7); [0478/12 · February/March 2023 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m23_ms_12.pdf#page=7).

#### Exam-style answer
> Compression reduces file size, so less storage space is needed, less bandwidth is required, and the file can be transmitted / uploaded / downloaded faster.
>

#### Keywords
+ **reduces file size**
+ **less storage**
+ **less bandwidth**
+ **faster transmission**
+ **faster upload/download**

Use the same units for both sizes. The **percentage saved** is `(original − compressed) ÷ original × 100`. For the **compression ratio**, simplify `original : compressed`. The percentage remaining is different from the percentage saved.

---

### Lossy vs lossless compression

Sources: [0478/12 · February/March 2025 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=5); [0478/11 · October/November 2023 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=7); [0478/13 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=5); [0478/12 · May/June 2025 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=7); [0478/12 · May/June 2023 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=5).

| Feature | Lossless | Lossy |
| --- | --- | --- |
| Data removed? | No permanent data loss | Data permanently removed |
| Original can be restored? | Yes | No |
| File size reduction | usually smaller reduction | usually greater reduction |
| Suitable for | text, program code, important images | audio, video, photos where quality loss is acceptable |
| Example | RLE | JPEG / MP3 style compression |


#### Exam-style wording
**Lossless:**

> The file size is reduced without permanently removing any data.
>

**Lossy:**

> The file size is reduced by permanently removing data, so the original file cannot be fully reconstructed.
>

---

### Run-length encoding (RLE)

Sources: [0478/12 · May/June 2025 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s25_ms_12.pdf#page=7); [0478/12 · February/March 2025 · Q2(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=5); [0478/12 · May/June 2023 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=5).

#### What it does
> RLE identifies repeated adjacent data and stores the value with the number of times it is repeated.
>

#### Example
```latex
Original:
AAAAABBBCC

RLE:
5A 3B 2C
```

For images, this could mean:

```latex
5 red pixels, 3 blue pixels, 2 black pixels
```

#### Exam-style answer
> Repeating pixels / patterns are identified and grouped. The colour / value is stored with the number of times it is repeated.
>

---

### Choosing compression method

Sources: [0478/12 · February/March 2025 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_m25_ms_12.pdf#page=5); [0478/11 · October/November 2023 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w23_ms_11.pdf#page=7); [0478/13 · October/November 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_w24_ms_13.pdf#page=5); [0478/12 · May/June 2023 · Q3(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_12.pdf#page=5); [0478/11 · May/June 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0478_s23_ms_11.pdf#page=5).

| Scenario | Best choice | Why |
| --- | --- | --- |
| program code | lossless | code must be exactly restored or it may not run |
| text document | lossless | original text must not change |
| medical image | usually lossless | important details must not be lost |
| music streaming | lossy | smaller file, faster streaming, small quality loss acceptable |
| web photo | lossy | smaller file and faster download |
| artwork requiring exact detail | lossless | no part of the image should be lost |


```mermaid
flowchart TD
accTitle: Choosing a compression method
accDescr: Decide between lossless and lossy compression according to whether exact restoration and small quality loss are acceptable.
A[Need to compress a file] --> B{Must the original be restored exactly?}
B -->|Yes| C[Use lossless compression]
B -->|No| D{Is small quality loss acceptable?}
D -->|Yes| E[Use lossy compression]
D -->|No| C
C --> F[Examples: RLE, lossless image/text compression]
E --> G[Examples: reducing colour depth, resolution, sample rate]
```

---

## Exam-Style Answer Templates
### Why hexadecimal is used
> Hexadecimal is a shorter representation of binary. It is easier for humans / programmers to read and understand. It is also easy to convert between hexadecimal and binary because one hexadecimal digit represents four bits.
>

---

### Explain overflow
> Overflow occurs when the result of a calculation is too large to be stored in the available number of bits. For an 8-bit unsigned register, any result greater than 255 cannot be stored.
>

---

### Explain logical shift
> In a logical shift, bits are moved left or right. Bits shifted out of the register are lost and zeros are shifted in. A left shift multiplies a positive binary integer by 2 per place only if the result fits in the available bits. A right shift divides by 2 per place, discarding any remainder.
>

---

### Explain Unicode vs ASCII
> Unicode supports more languages and symbols than ASCII. To compare file sizes, use the character encoding and the text given in the question.
>

---

### Explain sampling sound
> The amplitude of the sound wave is measured at regular intervals. Each measurement is converted to a binary value. Increasing the sample rate or sample resolution improves the accuracy of the recording but increases the file size.
>

---

### Explain image file size change
> The image file size increases because there are more pixels / more bits used to store each pixel. Increasing resolution increases the number of pixels, while increasing colour depth increases the number of bits used for each colour.
>

---

### Explain lossless compression
> Lossless compression reduces the file size without permanently removing data. The original file can be restored after decompression. For example, RLE stores repeated data as a value and the number of repetitions.
>

---

## Topic-Specific Common Confusions
| Question type | Weak answer | Better answer |
| --- | --- | --- |
| Why binary? | "Computers understand binary" | "Transistors / logic circuits have two states, on/off or 1/0" |
| Hex benefit | "Hex is shorter" | "Shorter than binary, easier to read, one hex digit = four bits" |
| Overflow | "There is a carry" | "Result is greater than 255 / cannot be stored in 8 bits" |
| Logical shift | "Move bits" | "Bits shifted out are lost, zeros shifted in, left ×2 if it fits; right integer ÷2" |
| Two's complement | "First bit is negative sign" | "MSB has value -128 in 8-bit two's complement" |
| Unicode | "Unicode is 16-bit" | "Unicode has a larger character range. The encoding determines how many bytes store a given code point." |
| Sample rate | "number of bits per sample" | "number of samples taken per second" |
| Sample resolution | "number of samples per second" | "number of bits used for each sample" |
| Colour depth | "number of pixels" | "number of bits used to represent each colour" |
| Resolution | "quality of image" | "number of pixels in the image" |
| KiB | divide by 1000 | divide by 1024 |
| Lossless | "makes file smaller" | "reduces file size without permanently removing data" |
| RLE | "removes repeated data" | "stores repeated data as value + count" |


---

## Scenario Answer Bank
| Scenario | Answer direction |
| --- | --- |
| Artist wants image quality unchanged | use lossless; no data is permanently removed; original image can be restored |
| Website wants faster image loading | use lossy; smaller file; faster download; some quality loss acceptable |
| Program code compressed | use lossless; code must be exactly restored |
| Sound file too large for email | use compression; reduces file size; faster upload; may use lossy if quality loss acceptable |
| Image has many repeated colours | RLE suitable; repeated adjacent pixels can be grouped |
| A file must be transmitted quickly | compression reduces file size, uses less bandwidth, shorter transmission time |
| Increase colour depth | more colours available, more bits per pixel, larger file size |
| Increase sample rate | more samples per second, more accurate sound, larger file size |


---

## Targeted Syllabus Drill

These questions check syllabus details that the fixed 10-mark and 20-mark sets do not isolate.

1. State the base and permitted digits for denary, binary and hexadecimal. Explain why digital circuits use binary. **[4]**
2. Convert the 16-bit binary integer `1000000000000011` to denary, then convert denary `4097` to 16-bit binary. **[4]**
3. Convert hexadecimal `B6` to denary and denary `94` to hexadecimal. **[2]**
4. State two computer-science uses of hexadecimal and explain why hexadecimal is preferable to binary for a human reader. **[3]**
5. Starting separately with the positive 8-bit value `10110001` for each operation, perform a logical left shift by two places and a logical right shift by one place. For each result, state the lost bits, inserted zeros and arithmetic effect. **[6]**
6. Use 8-bit two's complement. Convert denary `+77` and `−42` to binary. Convert `01001011` and `11100110` to denary. **[4]**
7. Explain how a character set represents text, then give one difference between ASCII and Unicode. **[3]**
8. Describe how a sound wave is converted into binary samples, including sample rate and sample resolution. **[4]**
9. A diagram contains the pixel row `AAABBAAAA`. Encode it using run-length encoding (count then colour), then decode `2R 1B 3R`. Explain why this method is preferable to reducing the colour depth when every colour must be preserved. **[4]**
10. A file shrinks from 240 KiB to 60 KiB. Calculate the percentage saved and the compression ratio (original size to compressed size). Explain one benefit when uploading over a slow connection. **[3]**

### Targeted Syllabus Drill Answers

1. Denary uses base 10 with digits 0–9, binary base 2 with 0 and 1, and hexadecimal base 16 with 0–9 and A–F **[3]**. Circuits can reliably distinguish two voltage levels to represent 0 and 1 **[1]**. **[4]**
2. `1000000000000011 = 32771` **[2]**; `4097 = 0001000000000001` **[2]**. **[4]**
3. `B6 = 11 × 16 + 6 = 182` **[1]**; `94 = 5E` **[1]**. **[2]**
4. Any two suitable uses, such as memory addresses, colour codes, MAC addresses or error/debug values **[2]**; hexadecimal is shorter and easier for a human to read while each digit maps to four bits **[1]**. **[3]**
5. Left shift: `11000100`; the two leftmost bits `10` are lost and two zeros enter on the right. A two-place left shift corresponds to multiplication by four, but the fixed-width stored result is 196 because overflow bits are discarded **[3]**. Right shift: `01011000`; the rightmost bit `1` is lost, one zero enters on the left, and the value is integer-divided by two to 88 **[3]**. **[6]**
6. `+77` is 64 + 8 + 4 + 1, giving `01001101` **[1]**. For `−42`, 256 − 42 = 214 gives `11010110` **[1]**. The two supplied patterns give 64 + 8 + 2 + 1 = `+75` **[1]** and 230 − 256 = `−26` **[1]**. **[4]**
7. Each character is assigned a code and the encoded values are stored in sequence **[2]**. Unicode supports a wider range of characters than ASCII **[1]**. Accept an accurate storage comparison that specifies the encoding and character data. **[3]**
8. Measure the wave amplitude at regular intervals **[1]**; convert each measurement to a binary value **[1]**; sample rate is the number of samples per second **[1]**; sample resolution is the number of bits used for each sample **[1]**. **[4]**
9. `3A 2B 4A` **[1]** and `RRBRRR` **[1]**. RLE preserves each original run so the exact pixels can be reconstructed **[1]**. Reducing colour depth can merge distinct colours permanently **[1]**. **[4]**
10. `(240 − 60) ÷ 240 × 100 = 75%` saved **[1]**. The ratio is `240:60 = 4:1` **[1]**. Fewer bits need transmitting, so at the same transfer rate the upload takes less time **[1]**. **[3]**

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
1. Explain how logic gates and registers use binary while a computer processes data. [1]
2. State the largest denary value that can be stored in an unsigned 8-bit register. [1]  
3. Convert `10101110` to hexadecimal. [1]  
4. Convert `3F` to binary. [1]  
5. Explain why overflow occurs in 8-bit binary addition. [1]
6. For a positive unsigned 8-bit integer, state how shifting left twice or right once affects the stored value. Include what happens when significant bits are lost. [2]
7. State one advantage of Unicode over ASCII. [1]  
8. State what is meant by colour depth. [1]  
9. Give one reason why compression is used. [1]

## Quick Check Answers
1. Logic gates process binary values and registers store binary data/instructions/intermediate results. Both linked ideas are needed.
2. 255  
3. AE  
4. 00111111  
5. The result is too large / greater than 255 / cannot be stored in 8 bits.  
6. A two-place left shift multiplies by four if no 1s are lost. Otherwise only the low eight bits of the product remain [1]. A one-place right shift halves the value and discards any remainder [1].
7. It can represent more characters / languages / symbols / emojis.  
8. Number of bits used to represent the colour of one pixel.  
9. Reduces file size / reduces storage / faster transmission / less bandwidth.

---

## 20-Mark Exam Practice

**Total: 20 marks**
### Question 1: Number systems and operations [8]
(a) Convert the denary number 203 to unsigned 8-bit binary. [1]

(b) Convert `11100101` to hexadecimal. [1]

(c) Convert `9C` to binary. [1]  
(d) Add the two binary numbers. Show working. [2]

```latex
  11010101
+ 00101111
```

(e) State why overflow has occurred. [1]

(f) Explain one benefit of using hexadecimal rather than binary. [1]

(g) Write denary `-18` as an 8-bit two's-complement integer. [1]

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points
(a) `11001011` [1]

(b) `E5` [1]

(c) `10011100` [1]  
(d) Correct answer `1 00000100` / lower 8 bits `00000100` [1]; working/carries shown [1]

(e) The result needs more than 8 bits / is greater than 255 and cannot fit in the register [1]

(f) It is shorter/easier for a human to read, while each hexadecimal digit maps exactly to four binary bits [1]

(g) `11101110` [1]

---

### Question 2: Image and compression [6]
An image has a resolution of 1024 × 768 pixels and a colour depth of 16 bits.

(a) Calculate the file size in KiB. Show working. [3]  
(b) Explain the effect of increasing the colour depth. [2]  
(c) Name one lossless compression method. [1]

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points
(a)

```latex
1024 × 768 × 16 = 12 582 912 bits
12 582 912 ÷ 8 = 1 572 864 bytes
1 572 864 ÷ 1024 = 1536 KiB
```

[3]

(b) More colours can be represented [1], file size increases because more bits are used per pixel [1]  
(c) Run-length encoding / RLE [1]

---

### Question 3: Sound and character sets [6]
(a) A sound file has sample rate 44 100 Hz, sample resolution 16 bits, duration 20 seconds and stereo sound. Calculate the file size in bytes. [3]  
(b) Explain why increasing the sample rate improves the accuracy of the recording. [2]  
(c) Give one difference between ASCII and Unicode. [1]

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points
(a)

```latex
44100 × 16 × 20 × 2 = 28 224 000 bits
28 224 000 ÷ 8 = 3 528 000 bytes
```

Suggested allocation: up to [3] for correct formula, substitution and final bytes.

(b) More samples are taken each second [1], so the digital version is a closer approximation of the original sound wave [1].  
(c) Unicode represents more characters than ASCII [1]. Accept a valid comparison using a specified encoding and text. A claim that every Unicode character always takes more space is insufficient.

---

## Final Revision Checklist

- [ ] I can convert binary, denary and hexadecimal values with working.
- [ ] I can calculate image and sound sizes with correct units.
- [ ] I can explain how text, sound and images are represented.
- [ ] I can choose lossy or lossless compression from the file purpose.
- [ ] I can complete and self-mark both chapter practices.
