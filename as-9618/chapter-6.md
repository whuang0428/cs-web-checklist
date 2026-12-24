# AS 9618 Chapter 6: Security, Privacy and Data Integrity

<div class="chapter-meta"><strong>AS 9618 · Paper 1</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: security threats and controls; privacy; data integrity; validation and verification.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


## Syllabus Map

Chapter 6 contains two syllabus sections.

### 6.1 Data Security

Students must be able to:

- explain the difference between **security**, **privacy** and **integrity**
- understand the need for data security and computer system security
- describe protection methods:
  - **user accounts**
  - **passwords**
  - **authentication**
  - **digital signatures**
  - **biometrics**
  - **firewall**
  - **anti-virus**
  - **anti-spyware**
  - **encryption**
  - **access rights**
- understand threats:
  - **malware**
  - **virus**
  - **spyware**
  - **hackers**
  - **phishing**
  - **pharming**

### 6.2 Data Integrity

Students must be able to:

- describe how **validation** and **verification** help protect data integrity
- describe and use validation methods:
  - **range check**
  - **format check**
  - **length check**
  - **presence check**
  - **existence check**
  - **limit check**
  - **check digit**
- describe verification during data entry:
  - **visual check**
  - **double entry**
- describe verification during data transfer:
  - **parity check**
  - **byte parity**
  - **block parity**
  - **checksum**

---

<span id="_4-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to distinguish key terms, match controls, verify input and protect integrity.

### Distinguish core terms

<span lang="zh-CN">安全、隐私和完整性关注的问题不同，不能互换。</span>

- Security protects systems and data from unauthorised access, damage or misuse.
- Privacy covers who may collect, use or share personal data and for what purpose.
- Integrity means data remains accurate, complete and changed only when authorised.

**Exam cue:** Define the term named in the question before applying it.

### Match threats to controls

<span lang="zh-CN">防护措施必须针对攻击发生的具体途径。</span>

- Accounts, passwords, biometrics and access rights restrict system entry and permitted actions.
- Firewalls filter network traffic, while anti-virus and anti-spyware detect malicious software.
- Encryption protects data from being understood if it is intercepted.

**Exam cue:** Explain how the selected control interrupts the stated threat.

### Validate or verify

<span lang="zh-CN">验证合理性与核对录入准确性是两个不同目标。</span>

- Validation checks whether input is sensible and follows specified rules.
- Verification checks whether data has been copied or entered accurately.
- Choose range, format, length, presence, existence, limit or check-digit tests appropriately.

**Exam cue:** Name the check, give the rule and apply it to the field.

### Protect integrity

<span lang="zh-CN">数据传输检查要说明发送值、重新计算和比较过程。</span>

- Visual checking and double entry compare entered data with the source.
- Parity detects some changed bits by checking the expected parity pattern.
- A checksum is recalculated after transfer and compared with the transmitted value.

**Exam cue:** State what is calculated, compared and concluded.

---

## 6.1 Data Security

### Security vs Privacy vs Integrity

Sources: [9618/12 · October/November 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=5); [9618/12 · October/November 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=6); [9618/13 · October/November 2023 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=8).

| Term | Meaning | Simple student version |
| --- | --- | --- |
| **Security** | protecting data/system from unauthorised access, damage or misuse | <span lang="zh-CN">防止别人乱进</span>、<span lang="zh-CN">乱改</span>、<span lang="zh-CN">乱偷</span> |
| **Privacy** | appropriate collection, access, use and sharing of personal data | <span lang="zh-CN">个人资料能否用于这个目的</span> |
| **Integrity** | data remains accurate, complete and unchanged unless authorised | <span lang="zh-CN">数据是准确</span>、<span lang="zh-CN">完整</span>、<span lang="zh-CN">没有被乱改的</span> |

#### Exam-style phrasing

> **Security** protects data and computer systems from unauthorised access / damage / misuse.

> **Privacy** concerns how personal information is collected, used and shared. Permission to view an appointment to arrange care does not automatically permit using that information for advertising.

> **Integrity** means data is accurate, complete and has not been altered accidentally or maliciously.

#### Common weak answer

> Security means data is safe.

Too vague. You must say **safe from what**: unauthorised access, damage, alteration, misuse.

---

### Why data security is needed

Data security protects:

- personal data
- financial data
- passwords
- business documents
- exam records
- medical records
- system files
- network resources

#### High-value answer structure

When asked "why is data security needed?", write:

1. To prevent **unauthorised access**
2. To prevent **data being changed / deleted**
3. To protect **privacy / confidential data**
4. To prevent **financial loss / identity theft**
5. To maintain **trust / legal compliance**

---

### User accounts

Sources: [9618/13 · October/November 2025 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=9); [9618/12 · May/June 2025 · Q5(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=8); [9618/12 · October/November 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=4); [9618/11 · October/November 2025 · Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=8).

A **user account** identifies a user on a system.

It can store:

- username / user ID
- password hash
- user role
- access rights
- login history
- account status

#### Why user accounts help security

- each user can be identified
- different users can have different access rights
- actions can be logged / audited
- accounts can be disabled if suspicious activity happens

#### Exam-style answer

> User accounts identify individual users and allow the system to apply access rights, so users can only access the files or functions they are authorised to use.

---

### Passwords

Sources: [9618/12 · May/June 2025 · Q5(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=8); [9618/13 · October/November 2025 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=9); [9618/13 · October/November 2023 · Q3(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=4); [9618/11 · October/November 2024 · Q4(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=7).

A password is a secret value used to prove a user’s identity.

#### Strong password features

| Feature | Example |
| --- | --- |
| sufficient length | a longer unpredictable password is harder to guess; use any requirement stated in the question |
| mixture of upper/lowercase | `a` and `A` |
| numbers | `7`, `38` |
| symbols | `@`, `#`, `!` |
| not personal | not birthday / pet name |
| not dictionary word | not `password`, `football` |

#### Password security practices

- do not share passwords
- do not reuse passwords
- change password if compromised
- store passwords as hashes, not plain text
- use multi-factor authentication where possible

#### Common exam trap

If the question gives a weak password like `John2008`, explain:

- uses personal information
- easy to guess
- may be found from social media
- too predictable

---

### Authentication

Sources: [9618/13 · October/November 2025 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=9); [9618/11 · October/November 2025 · Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=8); [9618/12 · October/November 2025 · Q5(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=8).

Supplementary detail: [NIST: authentication factors and biometrics](https://pages.nist.gov/800-63-4/sp800-63b.html#aal2).

Authentication checks that a user is who they claim to be.

#### Common authentication methods

| Method | Explanation |
| --- | --- |
| password | user enters secret text |
| biometric | uses unique biological feature |
| token / OTP | code generated or sent to user |
| digital signature | verifies sender identity and message integrity |
| two-factor authentication | combines different factor types, such as a password and a possession-based code |

#### Biometric authentication

Examples:

- fingerprint
- facial recognition
- iris scan
- voice recognition

#### Advantages

- difficult to guess
- cannot easily be forgotten
- linked to a unique physical feature

#### Disadvantages

- false acceptance / false rejection
- biometric data is sensitive
- expensive hardware may be needed
- if biometric data is stolen, it cannot be changed like a password

#### Exam-style phrasing

> Biometric authentication compares a captured biological feature with a stored template to verify the identity of the user.

---

### Digital signatures

Sources: [9618/11 · May/June 2025 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=11); [9618/13 · May/June 2023 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=8); [9618/12 · October/November 2025 · Q10(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=11).

A digital signature can be used to:

- verify the sender
- show that data has not been altered
- provide non-repudiation

#### Creating and checking a signature

1. The sender applies a **hash function** to the message to produce a **digest**.
2. The sender signs the digest using their **private key** and sends the signature with the message.
3. The receiver uses the sender’s **public key** to check the signature and obtain/check the signed digest.
4. The receiver hashes the received message using the same hash function and **compares the digests**. A match supports sender authentication and message integrity.

Signing the digest does not itself make the message confidential.

#### Student-friendly explanation

Digital signature <span lang="zh-CN">不等于手写签名图片</span>。<span lang="zh-CN">它是用加密相关方法生成的一段数据</span>，<span lang="zh-CN">用来证明</span>：

1. message really came from the claimed sender  
2. message has not been changed after signing  

#### Exam-style phrasing

> A digital signature verifies the identity of the sender and can show whether the data has been altered after signing.

---

### Firewall

Sources: [9618/13 · May/June 2023 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=9); [9618/12 · October/November 2025 · Q5(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=8); [9618/11 · May/June 2024 · Q5(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=6); [9618/12 · May/June 2024 · Q3(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=5); [9618/13 · October/November 2023 · Q3(a)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=4).

A firewall controls traffic between a private network and external networks.

#### What a firewall can do

- monitor incoming and outgoing traffic
- apply rules to allow or block traffic
- block unauthorised access
- filter by IP address / port / protocol
- stop suspicious packets
- log network activity

#### What a firewall cannot do

- it cannot guarantee all malware is removed
- it cannot stop users giving passwords away
- it cannot decrypt every encrypted threat
- it cannot replace good authentication

#### Exam-style answer for bank/customer data scenario

> A firewall monitors traffic entering and leaving the network. It applies rules to allow or block packets based on source, destination, port or protocol. This helps prevent unauthorised access to the bank network and protects customer data from external attackers.

---

### Anti-virus and anti-spyware

Sources: [9618/13 · May/June 2023 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=9); [9618/13 · October/November 2023 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=9); [9618/12 · October/November 2025 · Q5(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=8); [9618/13 · May/June 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=6).

#### Anti-virus software

Used to detect, quarantine and remove viruses / malware.

Methods include:

- scanning files
- comparing with known malware signatures
- checking suspicious behaviour
- quarantining infected files
- updating virus definitions

#### Anti-spyware software

Used to detect and remove spyware.

Spyware may:

- monitor user activity
- collect personal information
- steal passwords
- send data to attacker

---

### Encryption

Sources: [9618/11 · May/June 2025 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=11); [9618/12 · October/November 2024 · Q4(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_12.pdf#page=5); [9618/12 · May/June 2024 · Q3(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=5); [9618/13 · May/June 2024 · Q7(f)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=9); [9618/13 · May/June 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=6).

Encryption converts readable data into unreadable data.

| Term | Meaning |
| --- | --- |
| Plaintext | original readable data |
| Ciphertext | encrypted unreadable data |
| Encryption key | value used to encrypt data |
| Decryption key | value used to decrypt data |

#### Exam-style answer

> Encryption encodes / scrambles data so that if it is intercepted it cannot be understood without the correct key.

#### Important exam warning

Encryption does **not** stop interception.

Better wording:

> If the data is intercepted, the attacker cannot understand it without the decryption key.

---

### Access rights

Sources: [9618/12 · October/November 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=4); [9618/13 · October/November 2025 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=9); [9618/12 · May/June 2025 · Q5(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=8); [9618/13 · October/November 2023 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=9); [9618/11 · October/November 2024 · Q4(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_11.pdf#page=7).

Access rights control what a user can do.

Examples:

- read only
- read/write
- delete
- execute
- admin access
- no access

#### Why access rights protect data

- users only see data they need
- prevents unauthorised modification
- reduces damage if one account is compromised
- supports privacy and confidentiality

#### Exam-style phrasing

> Access rights restrict users to only the files, data or functions they are authorised to access.

---

## Threats to Computer and Data Security

Sources: [9618/13 · October/November 2023 · Q8(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=8); [9618/13 · October/November 2023 · Q8(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=9); [9618/12 · October/November 2025 · Q5(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=8); [9618/12 · October/November 2023 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=6); [9618/11 · October/November 2025 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=13).

### Malware

**Malware** means malicious software.

Examples:

- virus
- spyware
- ransomware
- worm
- Trojan horse

For AS 9618, focus mainly on **virus** and **spyware**, because they are directly listed in the syllabus.

---

### Virus

A virus is malware that can replicate and attach itself to files/programs.

#### Possible effects

- corrupt files
- delete data
- slow down system
- spread to other files/devices
- make system unstable

#### Mitigation

- anti-virus software
- update virus definitions
- avoid unknown attachments
- restrict downloads
- keep backups

---

### Spyware

Spyware secretly monitors user activity or collects data.

#### Possible data stolen

- passwords
- browsing history
- card details
- personal information
- login credentials

#### Mitigation

- anti-spyware software
- avoid suspicious downloads
- keep system updated
- check app permissions

---

### Hackers

A hacker may try to gain unauthorised access to a system.

#### Risks

- stealing data
- changing data
- deleting data
- installing malware
- disrupting service

#### Mitigation

- strong authentication
- firewall
- access rights
- encryption
- software updates
- monitoring logs

---

### Phishing

Phishing uses fake messages to trick users into giving personal information.

#### Common signs

- urgent language
- suspicious link
- asks for password/card details
- fake sender address
- spelling/grammar mistakes
- unexpected attachment

#### Exam-style answer

> Phishing is when a user is tricked by a fake email/message into giving confidential information such as usernames, passwords or bank details.

---

### Pharming

Pharming redirects users to a fake website, often even when the correct URL is typed.

#### Key difference

| Threat | Key idea |
| --- | --- |
| Phishing | fake message/link tricks user |
| Pharming | user is redirected to fake website |

#### Exam-style phrasing

> Pharming redirects a user to a fake website so that personal data entered by the user can be captured.

---

## 6.2 Data Integrity

### What is data integrity?

Data integrity means data is:

- accurate
- complete
- consistent
- unchanged unless authorised

#### Exam-style answer

> Data integrity means data remains accurate, complete and consistent, and has not been changed accidentally or maliciously.

---

### Validation vs Verification

Sources: [9618/13 · May/June 2023 · Q4(d)(i), Q4(d)(ii), Q4(d)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=7); [9618/13 · October/November 2023 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=5); [9618/13 · October/November 2023 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=8); [9618/12 · October/November 2025 · Q1](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=4).

| Method | Main purpose | Done by | Can prove data is correct? |
| --- | --- | --- | --- |
| **Validation** | checks data is reasonable / follows rules | computer/software | No |
| **Verification** | checks data was copied/transferred accurately | human or computer | Helps, but not perfect |

#### Must-remember line

> Validation checks whether data is **reasonable**, not whether it is definitely **correct**.

Example:

If age `26` is typed as `62`, range check may accept it because `62` is still reasonable.

---

## Validation Methods

Sources: [9618/23 · October/November 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=11); [9618/23 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_23.pdf#page=12); [9618/21 · October/November 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=12); [9618/21 · October/November 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_21.pdf#page=13); [9618/12 · May/June 2023 · Q2(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=4); [9618/23 · May/June 2023 · Q2(b)(i), Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_23.pdf#page=3); [9618/13 · May/June 2023 · Q4(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=7); [9618/13 · October/November 2025 · Q7(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=12).

### Range check

Checks data is within a lower and upper boundary.

Example:

```text
Age must be between 16 and 100.
```

#### Exam-style phrasing

> Checks that a value lies between an upper and lower limit.

---

### Limit check

Checks data does not go beyond one boundary.

Example:

```text
Score must be no more than 100.
```

#### Difference from range check

| Check | Boundaries |
| --- | --- |
| Range check | lower and upper |
| Limit check | one limit only |

---

### Length check

Checks the number of characters.

Example:

```text
Password must be at least 8 characters.
Student ID must be exactly 6 characters.
```

---

### Format check

Checks the pattern of data.

Example:

```text
Email must contain @ and a domain.
Date must be in DD/MM/YYYY format.
Postcode must follow a required pattern.
```

---

### Presence check

Checks that data has been entered.

Example:

```text
Username field cannot be blank.
```

---

### Existence check

Checks that data exists in a stored list/file/database.

Example:

```text
CustomerID entered must already exist in CUSTOMER table.
```

---

### Check digit

A check digit is an extra digit calculated from the other digits in a code.

Used for:

- ISBN
- barcodes
- account numbers
- product codes

#### What it detects

- mistyped digit
- missing digit
- extra digit
- transposition error in some systems

#### Exam-style answer

> A check digit is calculated from the other digits and appended to the number. When the number is entered, the check digit is recalculated and compared with the entered check digit.

---

## Verification During Data Entry

Sources: [9618/13 · October/November 2023 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=5); [9618/13 · May/June 2023 · Q4(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=7); [9618/12 · October/November 2025 · Q1](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=4).

### Visual check

A person compares entered data with the original source.

Example:

```text
Compare the typed passport number with the passport document.
```

#### Pros

- simple
- can catch obvious typing errors

#### Cons

- human error
- slow
- not suitable for huge data volumes

---

### Double entry

Data is entered twice and the two entries are compared.

Example:

```text
Enter email address twice.
Enter password twice.
```

#### Exam-style answer

> Data is entered twice and the two versions are compared. If they do not match, an error is flagged.

---

## Verification During Data Transfer

Sources: [9618/13 · May/June 2024 · Q7(f)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=9); [9618/11 · May/June 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=6); [9618/13 · October/November 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=11); [9618/12 · October/November 2025 · Q6(c)(i), Q6(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=9); [9618/11 · May/June 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=11).

### Parity check overview

A parity check adds a **parity bit** to make the number of `1` bits odd or even.

#### Even parity

Total number of 1s should be even.

Example:

```text
Data: 1011000
Number of 1s = 3
Parity bit = 1
Transmitted byte = 10110001
Total 1s = 4 even
```

#### Odd parity

Total number of 1s should be odd.

Example:

```text
Data: 1011000
Number of 1s = 3
Parity bit = 0
Transmitted byte = 10110000
Total 1s = 3 odd
```

---

### Byte parity

Byte parity checks each byte separately.

#### Process

1. Sender and receiver agree on even or odd parity.
2. Sender counts number of 1s in each byte.
3. Sender appends a parity bit.
4. Receiver counts number of 1s again.
5. If parity does not match, an error is detected.

#### Limitation

- can detect some errors
- cannot identify exactly which bit is wrong
- may miss errors if two bits change

---

### Block parity

Block parity checks both rows and columns.

#### Process

1. Bytes are arranged in a block / grid.
2. Horizontal parity is calculated for each row.
3. Vertical parity is calculated for each column.
4. The vertical parity bits form a **parity byte**.
5. Receiver recalculates parity and compares.
6. For a single-bit error, the row and column can locate the incorrect bit.

#### Exam-style phrasing

> In block parity, parity is calculated horizontally and vertically. A parity byte is sent with the data. The receiver recalculates the parity and can identify the position of a single incorrect bit.

---

### Checksum

A checksum is a value calculated from a block of data and sent with the data.

#### Process

```mermaid
sequenceDiagram
    participant S as Sender
    participant R as Receiver
    S->>S: Calculate checksum from data block
    S->>R: Send data block + checksum
    R->>R: Recalculate checksum from received data
    R->>R: Compare recalculated checksum with received checksum
    alt Values match
        R->>R: No error detected by this check
    else Values do not match
        R->>S: Request retransmission
    end
```

#### Exam-style answer

> The sender calculates a checksum from the data block and sends both. The receiver recalculates the checksum and compares it with the received value. A mismatch indicates an error and the receiver can request retransmission. A match means this check detected no error. Different blocks can give the same checksum.

---

## Key exam terms

### Data security

| Topic | Keywords / phrases |
| --- | --- |
| Security | unauthorised access, damage, misuse, protect system/data |
| Privacy | personal data, permitted purpose, appropriate use and disclosure |
| Integrity | accurate, complete, consistent, not altered |
| Authentication | verifies identity, user is who they claim to be |
| Biometrics | fingerprint, face, iris, biological feature, stored template |
| Firewall | monitors traffic, filters packets, rules, blocks unauthorised access |
| Encryption | encodes, scrambles, ciphertext, key, cannot be understood if intercepted |
| Access rights | restrict access, authorised files/functions only |
| Anti-virus | scans, detects, quarantines, removes malware |
| Phishing | fake email/message, tricks user, confidential information |
| Pharming | redirects to fake website, captures personal data |

### Data integrity

| Topic | Keywords / phrases |
| --- | --- |
| Validation | reasonable, meets rules/criteria, computer check |
| Verification | copied accurately, transferred accurately |
| Range check | between lower and upper limit |
| Limit check | one boundary / maximum or minimum |
| Length check | number of characters |
| Format check | required pattern |
| Presence check | field not blank |
| Existence check | exists in list/file/database |
| Check digit | calculated from digits, appended, recalculated and compared |
| Visual check | compare with source document |
| Double entry | entered twice, compared |
| Parity bit | extra bit, makes number of 1s odd/even |
| Parity block | horizontal and vertical parity, parity byte |
| Checksum | calculation from data block, sent with data, recalculated, compared |

---

## Topic-Specific Common Confusions

| Question type | Weak answer | Better answer |
| --- | --- | --- |
| Security definition | "data is safe" | "data/system protected from unauthorised access, damage or misuse" |
| Privacy definition | "secure data" | "controls how personal information is collected, used and shared" |
| Integrity definition | "data is private" | "data is accurate, complete, consistent and not altered" |
| Firewall | "stops viruses" | "monitors/filter traffic and blocks unauthorised access using rules" |
| Encryption | "stops hackers getting data" | "scrambles data so intercepted data cannot be understood without key" |
| Authentication | "logs in" | "verifies identity of user" |
| Biometrics | "uses face" | "compares captured biological feature with stored template" |
| Validation | "checks data is correct" | "checks data is reasonable / follows rules" |
| Verification | "same as validation" | "checks data was copied or transferred accurately" |
| Range vs limit | "both same" | "range has lower and upper; limit has one boundary" |
| Parity | "finds all errors" | "detects some transmission errors; may miss even number of bit changes" |
| Block parity | "same as byte parity" | "checks rows and columns; sends parity byte; may locate one-bit error" |
| Checksum | "adds parity bit" | "calculates value from data block; receiver recalculates and compares" |
| Check digit | "checks any data" | "calculated from digits and appended to detect input errors" |

---

## Scenario Answer Bank

| Scenario | Answer direction |
| --- | --- |
| Bank protects customer data from outside attackers | firewall filters traffic, blocks unauthorised access, encryption protects intercepted data |
| User logs into online account | username identifies user; password/biometric authenticates user |
| Staff should not see all customer records | use access rights; users only access data needed for their role |
| Data sent between banks | use a checksum or parity check to detect transfer errors, and encryption for confidentiality |
| Email asks user to click link and enter card details | phishing; fake email; steals confidential information |
| User types correct URL but reaches fake site | pharming; redirection; captures data |
| A form requires age over 16 | limit check on the lower bound only |
| Email must contain `@` | format check |
| UserID must exist before adding score | existence check |
| Password field cannot be blank | presence check |
| Product barcode number entered | check digit detects input error |
| User enters email twice | double entry verification |
| Data copied from paper form | visual check compares entered data with source |
| A file is transmitted over network | checksum calculated, sent, recalculated and compared |
| One bit changed in a block of transmitted data | block parity may identify row/column of incorrect bit |

---

---

## Targeted Syllabus Drill

1. Two people share a standalone laptop used offline. Explain how local user accounts, passwords, biometrics and encryption can protect their files. A networked office exchanges signed documents. Explain how digital signatures, a firewall, anti-virus software and anti-spyware help there. **[8]**
2. Explain the risk created by each threat and give a suitable restriction/control: virus, spyware, hacker, phishing and pharming. **[10]**
3. For each row, name the validation check and decide whether to accept or reject the sample. **[7]**

   | Rule | Sample |
   | --- | --- |
   | Integer from 1 to 12 inclusive | `13` |
   | Code of exactly eight characters | `ZP154209` |
   | Required field | Empty string |
   | Product must exist in the list `P40`, `P41` | `P04` |
   | Last digit must equal the units digit of the sum of the first three digits | `2518` |
   | Value must be at least 18 | `18` |
   | Date must follow `DD/MM/YYYY` | `31-01-2027` |
4. Distinguish a range check from a limit check, and distinguish validation from verification. Explain why passing validation does not prove that data is correct. **[5]**
5. Apply each verification method and explain what the result shows. **[8]**
   - Compare the original code `XR58` visually with the entry `XR85`. Two independent entries of a second code are `PD4` and `P04`. What action should follow?
   - A block uses even parity on every row and column. The last column and last row hold parity bits. Received rows from top to bottom are `1010`, `1110`, `1001`, `1111`. Number columns from 1 on the left. Assuming one bit changed, locate and correct it, then verify the repair.
   - The sender attaches the units digit of the sum of three values as a checksum. The receiver gets values `7, 5, 3` with checksum `4`. Recalculate and compare. Would a matching result guarantee correct data?

### Targeted Syllabus Drill Answers

1. **Standalone laptop:** separate local accounts restrict which files each person can open **[1]**. A password checks knowledge of the account secret **[1]**. A fingerprint check compares a physical feature with the enrolled template before granting access **[1]**. Encryption keeps files unreadable without the key if the drive is removed **[1]**. **Networked office:** a valid digital signature checked against the sender's trusted public key helps verify origin and detect changes **[1]**. A firewall filters network traffic by rule **[1]**. Anti-virus software scans received files and quarantines detected malware **[1]**. Anti-spyware detects or blocks software that secretly collects staff data **[1]**. **[8]**
2. Virus: malicious code infects/changes files, restricted by current anti-virus scanning and controlled software/media **[2]**. Spyware: secretly captures activity/data, restricted by anti-spyware, patching and least privilege **[2]**. Hacker: attempts unauthorised access, restricted by strong authentication, access rights and firewall rules **[2]**. Phishing: a deceptive message/site obtains credentials, restricted by user checking/training, filtering and multi-factor authentication **[2]**. Pharming: redirection sends a valid-looking request to a false site, restricted by secure DNS/configuration, certificate checking and patched network software **[2]**. **[10]**
3. One mark per correct check **and** decision. In order, range rejects 13, length accepts eight characters, presence rejects the empty string, existence rejects `P04`, the check digit accepts `2518` because `2 + 5 + 1 = 8`, the lower limit accepts 18, and format rejects hyphens where slashes are needed. **[7]**
4. A range check tests both a lower and upper boundary; a limit check tests one boundary **[2]**. Validation tests whether data follows defined rules/is reasonable, while verification checks whether it was copied or transferred accurately **[2]**. An incorrect value can still satisfy every validation rule **[1]**. **[5]**
5. Visual comparison reveals reversed digits, so correct the entry to `XR58` **[1]**. Double entry detects `D` versus `0`. Check the source and re-enter before accepting **[1]**. Row 2 **[1]** and column 3 **[1]** each have three ones. Change their common bit from 1 to 0 to obtain `1100`. Recount to confirm both now have two ones **[1]**. The sum is 15, giving checksum 5 **[1]**. This differs from 4, so report an error and request retransmission **[1]**. A match only means no error was detected, since different inputs can have the same sum **[1]**. **[8]**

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

1. Define data security. [1]  
2. Define data privacy. [1]  
3. State one difference between validation and verification. [1]  
4. Give one example of biometric authentication. [1]  
5. Explain how a firewall helps protect a network. [2]  
6. State one threat caused by phishing. [1]  
7. Identify the validation check used to ensure a field is not left blank. [1]  
8. Explain how double entry verification works. [1]  
9. State what a checksum is used for. [1]

## Quick Check Answers

1. Protecting data/systems from unauthorised access, damage or misuse.  
2. Controlling how personal data is collected, accessed, used and shared for permitted purposes.

3. Validation checks data is reasonable / follows rules; verification checks data was copied/transferred accurately.  
4. Fingerprint / face recognition / iris scan / voice recognition.  
5. It monitors incoming/outgoing traffic [1] and blocks unauthorised/suspicious traffic using rules [1].  
6. User may give away passwords / card details / confidential data.  
7. Presence check.  
8. Data is entered twice and the two entries are compared.  
9. To detect whether data has been changed/corrupted during transfer.

---

## 20-Mark Exam Practice

**Total: 20 marks**

### Question 1: Bank data security and integrity [10]

A bank allows customers to access accounts using a mobile application. Customer data is transferred between the bank and other banks.

(a) Distinguish security, privacy and integrity. For privacy, consider a clerk who may view an address for statements but uses it for unrelated marketing without permission. [3]

(b) Explain why the bank needs to protect its network and how a firewall helps. [3]

(c) Explain why customer records need protection in transit and how encryption helps. [2]

(d) The bank checks transferred data for errors using a checksum. Describe how this works. [2]

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points

(a)  
- Security protects data/system from unauthorised access / damage / misuse. [1]  
- Privacy governs the purpose and use of personal data. Access for statements does not authorise the marketing use. [1]
- Integrity means that records remain accurate and complete, without unintended changes. [1]

(b)  
- Monitors incoming and outgoing network traffic. [1]  
- Applies rules / filters packets by IP/port/protocol/source/destination. [1]  
- Blocks unauthorised access that could let an intruder change account balances or interrupt banking services. Give a specific possible consequence. [1]

(c)  
- Data is encoded / scrambled / converted into ciphertext. [1]  
- An eavesdropper could read private account details sent in plain text. Without the key, the intercepted ciphertext conceals them. [1]

(d)  
- Sender calculates checksum from data and sends checksum with data. [1]  
- Receiver recalculates checksum and compares; if different, error detected / retransmission requested. [1]

---

### Question 2: Validation and verification [10]

A website lets users create accounts and play quizzes. A user must enter:

- username
- password
- email address
- age
- quiz score

(a) Name the check and give a decision for each sample. Where two values appear, give both decisions. [5]

| Rule | Sample |
| --- | --- |
| Age must be over 16 | `16`, `17` |
| Email must contain `@` and a domain | `jo@` |
| Username must not be blank | `jo` |
| Password must be at least 8 characters | A seven-character password |
| Quiz score must be 0 to 100 inclusive | `100`, `101` |

(b) Explain why validation cannot guarantee that entered data is correct. [2]  
(c) Describe two verification methods used during data entry. [2]  
(d) Give one database permission rule that stops a player changing another player's score. [1]

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points

(a) Require the check and all decisions in the row for each mark.
- Age over 16 requires a limit check. There is only a lower bound, so 16 fails and 17 passes. [1]
- Format check rejects `jo@` because the domain is missing. [1]
- Presence check accepts `jo`. [1]
- Length check rejects seven characters. [1]
- Range check accepts 100 and rejects 101. [1]

(b)  
- Validation only checks data is reasonable / follows rules. [1]  
- Incorrect but reasonable data may still be accepted, e.g. age 62 instead of 26. [1]

(c) Any two:
- Visual check: compare entered data with original source. [1]
- Double entry: enter data twice and compare both entries. [1]

(d)  
- Give players read-only access to the scoreboard and restrict score updates to the quiz service. Accept any rule that prevents unauthorised edits. [1]

---

## Final Revision Checklist

- [ ] I can distinguish security, privacy and integrity.
- [ ] I can match threats to prevention, detection and recovery controls.
- [ ] I can distinguish validation from verification with examples.
- [ ] I can explain encryption, access control and backup limits.
- [ ] I can complete and self-mark both chapter practices.
