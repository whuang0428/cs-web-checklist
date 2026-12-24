# A2 9618 Chapter 14: Communication and Internet Technologies

<div class="chapter-meta"><strong>A2 9618 · Paper 3</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: protocols and the TCP/IP model; circuit and packet switching; routers.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


<span id="_3-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this overview to trace the TCP/IP stack, compare switching, route packets and match protocols.

### Trace the TCP/IP stack

<span lang="zh-CN">发送时从应用层向下封装，接收时按相反顺序处理。</span>

- The application layer provides network services to user applications.
- At the transport layer, TCP segments, sequences and reassembles data.
- The internet and link layers address, route, frame and transmit data across networks.

**Exam cue:** Name the layer and describe the operation performed there.

### Compare switching

<span lang="zh-CN">比较路径是否预先建立、带宽是否独占以及数据如何到达。</span>

- Circuit switching establishes one dedicated route before transmission begins.
- Packet switching divides data into addressed packets that may take different routes.
- Circuit switching suits continuous traffic, while packet switching shares network capacity efficiently.

**Exam cue:** Give a paired difference and relate it to the communication requirement.

### Route packets

<span lang="zh-CN">路由器依据目标地址和当前路径情况选择下一跳。</span>

- A router reads the destination IP address in a packet header.
- It consults routing information to choose an appropriate next hop.
- It can avoid failed or congested routes before forwarding the packet.

**Exam cue:** Describe the decision and forwarding action, not just “the router sends data”.

### Match protocols

<span lang="zh-CN">根据应用服务选择协议，并说明标准规则为什么必要。</span>

- Protocols define standard rules so different systems exchange data successfully.
- HTTP, FTP, SMTP, POP3 and IMAP support different application services.
- A protocol suite combines related protocols that cooperate across layers.

**Exam cue:** Name the protocol and link it to the service or transfer it supports.

---

## 14.1 Protocols
### What is a protocol?

Sources: [9618/31 · October/November 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=7); [9618/32 · May/June 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=4).

#### Exam-style answer
> A protocol is a standard set of rules that enables successful communication / data transfer between devices.

#### Required ideas / marking points
+ **standard set of rules**
+ **communication**
+ **data transfer**
+ **sender and receiver**
+ **compatibility**
+ **different devices / platforms**

#### Why protocols are essential
<span lang="zh-CN">没有</span> protocol，<span lang="zh-CN">不同设备可能会用不同格式</span>、<span lang="zh-CN">不同顺序</span>、<span lang="zh-CN">不同错误检查方法传数据</span>。<span lang="zh-CN">这样接收方就无法正确解释数据</span>。

#### Exam-style answer
> Protocols establish a standard set of rules for communication, so devices from different manufacturers or platforms can send and receive data successfully.

#### Common weak answer
> Protocols help computers connect.

This is too vague. You need to say **rules** and **successful data transfer / communication**.

---

### Protocol suite

Sources: [9618/32 · May/June 2025 · Q3(a), 3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=5); [9618/31 · October/November 2024 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=6); [9618/32 · October/November 2023 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_32.pdf#page=4); [9618/31 · May/June 2024 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=5).

#### Definition
> A protocol suite is a collection of related protocols used together to enable communication across a network.

#### TCP/IP protocol suite
TCP/IP <span lang="zh-CN">是互联网通信中最重要的</span> protocol suite。A2 9618 <span lang="zh-CN">只要求掌握四层</span>：

| Layer | Chinese meaning | Main idea |
| --- | --- | --- |
| Application | <span lang="zh-CN">应用层</span> | services / protocols used by applications |
| Transport | <span lang="zh-CN">传输层</span> | end-to-end delivery, segmentation, sequencing |
| Internet | <span lang="zh-CN">网络互联层</span> | addressing and routing packets |
| Link | <span lang="zh-CN">链路层</span> | physical network access / local delivery |

#### Correct order
<span lang="zh-CN">发送时从上到下</span>：

```mermaid
flowchart TD
A[Application Layer] --> B[Transport Layer]
B --> C[Internet Layer]
C --> D[Link Layer]
D --> E[Network]
```

<span lang="zh-CN">接收时从下到上</span>：

```mermaid
flowchart TD
A[Network] --> B[Link Layer]
B --> C[Internet Layer]
C --> D[Transport Layer]
D --> E[Application Layer]
```

---

## TCP/IP Four Layers
### Application Layer

Sources: [9618/32 · October/November 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=7); [9618/31 · May/June 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=8); [9618/31 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=9); [9618/31 · October/November 2024 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=6); [9618/32 · May/June 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=5).

#### Main purpose
Application Layer <span lang="zh-CN">是用户和网络服务最接近的一层</span>。<span lang="zh-CN">它为应用程序提供通信服务</span>，<span lang="zh-CN">比如网页访问</span>、<span lang="zh-CN">文件传输</span>、<span lang="zh-CN">电子邮件</span>、peer-to-peer file sharing。

#### Exam-style phrasing
+ **provides services / interface with the user**
+ **access to applications**
+ **file transfer / email / network file access**
+ **defines protocols used to exchange data**
+ **contains programs that exchange data**
+ **may provide mechanisms for securing communication**

#### Strong answer
> The Application Layer provides services and protocols used by applications to exchange data, such as web access, email and file transfer. It is the layer closest to the user.

#### Common mistake
| Weak answer | Better answer |
| --- | --- |
| “It runs applications.” | “It provides services / protocols used by applications to exchange data.” |
| “It sends emails.” | “SMTP sends email; POP3/IMAP receive email; these are Application Layer protocols.” |

---

### Transport Layer

Sources: [9618/31 · May/June 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=8); [9618/31 · May/June 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=5).

#### Main purpose
Transport Layer <span lang="zh-CN">负责</span> source host <span lang="zh-CN">到</span> destination host <span lang="zh-CN">之间的数据传输管理</span>。<span lang="zh-CN">它不关心网页内容是什么</span>，<span lang="zh-CN">而是关心数据如何可靠地送到正确的</span> application process。

#### Exam-style phrasing
+ **end-to-end delivery**
+ **logical communication between applications running on different hosts**
+ **TCP divides the byte stream into segments and adds sequence numbers**
+ **TCP reconstructs the byte stream in order at the destination**
+ **TCP provides flow control and retransmits missing data**

#### Strong answer
> The Transport Layer delivers data between application processes on different hosts. For TCP communication, it segments and sequences data, reconstructs it at the destination and provides error recovery and flow control. These reliability features are not a claim that every transport protocol guarantees delivery.

---

### Internet Layer

Sources: [9618/33 · May/June 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=9).

#### Main purpose
Internet Layer <span lang="zh-CN">负责</span> IP addressing <span lang="zh-CN">和</span> routing。<span lang="zh-CN">它决定</span> packet <span lang="zh-CN">应该往哪里走</span>。

#### Exam-style phrasing
+ **adds source and destination IP addresses**
+ **routes packets across networks**
+ **selects route / next hop**
+ **passes packets between networks**

#### Strong answer
> The Internet Layer is responsible for addressing and routing packets across networks using IP addresses.

---

### Link Layer

Sources: [9618/33 · May/June 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=9); [9618/31 · October/November 2023 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=3); [9618/31 · October/November 2024 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=6); [9618/32 · May/June 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=5).

#### Main purpose
Link Layer <span lang="zh-CN">负责数据在本地网络中的传输</span>，<span lang="zh-CN">和实际</span> network hardware / physical medium <span lang="zh-CN">接口</span>。

#### Exam-style phrasing
+ **interfaces directly with the network**
+ **sends / receives data over the physical medium**
+ **formats data into frames**
+ **local network segment**
+ **MAC / physical addressing**

#### Strong answer
> The Link Layer interfaces directly with the network and handles local transmission of data over the physical medium.

---

### How the layers interact

Sources: [9618/32 · May/June 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=5); [9618/31 · October/November 2024 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=6); [9618/32 · October/November 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=7); [9618/31 · May/June 2024 · Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=5).

#### Exam-style answer
> The TCP/IP suite can be viewed as layers within a stack. Each layer accepts input from the layer above or below it. When a message is sent, it passes from the Application Layer down to the Link Layer. When received, it passes from the Link Layer up to the Application Layer.

#### Diagram
```mermaid
sequenceDiagram
    participant SenderApp as Sender Application
    participant SenderStack as Sender TCP/IP Stack
    participant Network as Network
    participant ReceiverStack as Receiver TCP/IP Stack
    participant ReceiverApp as Receiver Application

    SenderApp->>SenderStack: message
    SenderStack->>SenderStack: segment / packet / frame added
    SenderStack->>Network: transmit data
    Network->>ReceiverStack: receive data
    ReceiverStack->>ReceiverStack: remove layer information
    ReceiverStack->>ReceiverApp: original message
```

#### Common mistake
| Mistake | Correction |
| --- | --- |
| listing layers only | explain movement down/up the stack |
| saying all layers talk directly to all other layers | each layer communicates with adjacent layers |
| saying router uses all layers | routers mainly work with lower layers; do not treat router like an end-user application |

---

## Application Layer Protocols
### Protocol table

Sources: [9618/33 · October/November 2025 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=8); [9618/32 · May/June 2024 · Q2(b), 2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=4); [9618/31 · May/June 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_31.pdf#page=5); [9618/32 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=7); [9618/31 · October/November 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8).

| Protocol | Full name | Purpose / Exam-style phrasing |
| --- | --- | --- |
| HTTP / HTTPS | Hypertext Transfer Protocol / Secure | transfers web pages / hypertext documents on the World Wide Web |
| FTP | File Transfer Protocol | transfers files between a client and a server across a network |
| SMTP | Simple Mail Transfer Protocol | sends email messages to a mail server / between mail servers |
| POP3 | Post Office Protocol 3 | receives / downloads email messages from a mail server |
| IMAP | Internet Message Access Protocol | allows email to be accessed and synchronised across devices without removing it from the server |
| BitTorrent | BitTorrent protocol | provides peer-to-peer file sharing |

---

### SMTP vs POP3 vs IMAP

Sources: [9618/33 · October/November 2025 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=8); [9618/31 · October/November 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8); [9618/32 · October/November 2025 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=8); [9618/31 · October/November 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=3); [9618/32 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=7).

#### SMTP
SMTP is for **sending** email.

> SMTP is used to send emails from a computer to a mail server or between mail servers.

#### POP3
POP3 is for **receiving / downloading** email.

> POP3 handles receiving email messages from a mail server.

#### IMAP
IMAP is also for receiving email, but it keeps messages on the server and synchronises across devices.

> IMAP allows users to access emails from different devices without removing the message from the mail server.

#### Easy memory
| Task | Protocol |
| --- | --- |
| Send email | SMTP |
| Receive/download email | POP3 |
| Access/synchronise email on multiple devices | IMAP |

---

### BitTorrent

Sources: [9618/32 · October/November 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=8); [9618/32 · May/June 2024 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_32.pdf#page=4); [9618/33 · October/November 2025 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_33.pdf#page=8); [9618/32 · October/November 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=7); [9618/31 · October/November 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_31.pdf#page=3).

#### Exam-style answer
> BitTorrent shares a file across peers. A torrent descriptor supplies metadata; in the tracker-based model, peers contact a tracker to locate members of the swarm. Initially, at least one peer holds the entire file, divided into equal-sized pieces except that the final piece may be shorter. A peer downloads pieces from other peers and can upload pieces already received; a peer sharing the complete file is a seed.

#### Important ideas
+ users act as **peers**
+ users can download and upload parts of a file
+ no single central server has to provide the whole file
+ suitable for sharing large files with many users

#### Extension vocabulary
| Term | Simple meaning |
| --- | --- |
| peer | a user/device sharing the file |
| swarm | group of peers sharing the file |
| seeding | sharing the complete file with downloading peers |
| downloading peer | peer still obtaining pieces; it may also upload the pieces already received |

For a process question, explain the descriptor, tracker, pieces and sharing as well as naming peer-to-peer file sharing. A tracker locates peers; it does not have to supply the whole file.

---

## 14.2 Circuit Switching
### What is circuit switching?

Sources: [9618/32 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8); [9618/32 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10); [9618/31 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=5); [9618/31 · May/June 2023 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=5); [9618/32 · May/June 2025 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=6).

Circuit switching <span lang="zh-CN">是在通信开始前</span>，<span lang="zh-CN">先建立一条</span> dedicated path / dedicated channel。<span lang="zh-CN">传输期间</span>，<span lang="zh-CN">数据都沿着同一路径传输</span>，<span lang="zh-CN">直到通信结束</span>。

#### Exam-style answer
> Circuit switching establishes a dedicated communication path between sender and receiver before data transmission begins. The same path is used for the whole communication until the connection is ended.

#### Process
```mermaid
flowchart TD
A[Sender requests communication] --> B[Network checks receiver availability]
B --> C[Dedicated path is established]
C --> D[Data transmitted along same path]
D --> E[Communication ends]
E --> F[Dedicated path released]
```

---

### Benefits of circuit switching

Sources: [9618/32 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=9); [9618/32 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8); [9618/31 · May/June 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=5); [9618/32 · May/June 2025 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=6); [9618/31 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=6).

| Benefit | Exam-style phrasing |
| --- | --- |
| stable communication | suitable for long continuous transmission |
| predictable capacity | the reserved bandwidth is available to the circuit |
| ordered delivery | data follows same path and arrives in order |
| little/no packet management | no need to reorder packets |
| real-time suitability | good for voice / video where continuous stream matters |

#### Strong answer
> Circuit switching is suitable for long continuous communication because a dedicated path is available for the whole transmission, giving a steady data rate and ordered delivery.

---

### Drawbacks of circuit switching

Sources: [9618/32 · May/June 2025 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=6); [9618/31 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=6); [9618/32 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10); [9618/31 · May/June 2023 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=5); [9618/32 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8).

| Drawback | Exam-style phrasing |
| --- | --- |
| setup delay | dedicated connection must be established before transmission starts |
| inefficient bandwidth | other users cannot use the capacity reserved for this circuit |
| not flexible | no alternative route if a line fails |
| resource waste | circuit remains reserved even when little/no data is being sent |
| difficult to scale | many dedicated circuits are costly / hard to manage |

#### Strong answer
> A drawback is that the dedicated connection must be set up before data transfer begins. Also, the reserved bandwidth cannot be used by other transmissions, so resources may be wasted.

---

### Suitable uses

Sources: [9618/31 · May/June 2023 · Q5(a), 5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_31.pdf#page=5); [9618/32 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=9); [9618/32 · May/June 2025 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=6); [9618/31 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=6).

| Scenario | Why circuit switching may be suitable |
| --- | --- |
| traditional telephone call | continuous real-time communication |
| live voice call | steady rate, ordered data |
| leased line between two sites | dedicated reliable connection |
| private long continuous communication | same path and reserved bandwidth |

---

## Packet Switching
### What is packet switching?

Sources: [9618/32 · May/June 2023 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=7); [9618/32 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8); [9618/32 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10); [9618/32 · October/November 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=4); [9618/31 · May/June 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=8); [9618/31 · October/November 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8).

Packet switching <span lang="zh-CN">是把</span> message <span lang="zh-CN">拆成很多</span> packets，<span lang="zh-CN">每个</span> packet <span lang="zh-CN">有</span> header。Packets <span lang="zh-CN">可以独立走不同路线</span>，<span lang="zh-CN">到达后再重新组合</span>。

#### Exam-style answer
> In packet switching, data are broken into packets. Each packet has a header containing information such as the sender and receiver IP addresses. Packets are sent independently and may take different routes. For a TCP transfer, the receiver reconstructs the byte stream in order and the sender can retransmit missing data. UDP alone provides neither guarantee.

---

### Packet switching process

Sources: [9618/32 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8); [9618/32 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10); [9618/32 · October/November 2024 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=4); [9618/31 · May/June 2025 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_31.pdf#page=8); [9618/31 · October/November 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8).

```mermaid
flowchart TD
A[Original message] --> B[Split into packets]
B --> C[Add headers including the destination IP address]
C --> D[Packets sent independently]
D --> E[Routers choose routes]
E --> F[Packets may arrive out of order]
F --> G[Transport protocol handles delivery]
G --> H[TCP can recover missing data and deliver in order]
G --> I[UDP alone does not order or retransmit data]
```

#### Key packet header data
| Header information | Why it matters |
| --- | --- |
| destination IP address | router knows where packet should go |
| source IP address | identifies where to send a response |
| TCP sequence number | receiver can place bytes in order |
| error-checking data | damaged packets can be detected |
| hop count / TTL | prevents packets circulating forever |

---

### Benefits of packet switching

Sources: [9618/32 · May/June 2023 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=7); [9618/32 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8); [9618/32 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=9); [9618/32 · October/November 2024 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=4); [9618/31 · October/November 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8).

| Benefit | Exam-style phrasing |
| --- | --- |
| efficient bandwidth use | bandwidth can be shared between transmissions |
| flexible routing | packets can take different routes |
| fault tolerance | if a route fails, packets can be rerouted |
| recovery with TCP | the sender can retransmit data that was lost or discarded after a failed check |
| suitable for internet data | good for emails, files, web pages, messages |

#### Strong answer
> Packet switching uses bandwidth efficiently because packets from different messages can share the same network links. It is also more fault tolerant because packets can be rerouted if a route is unavailable.

---

### Drawbacks of packet switching

Sources: [9618/32 · October/November 2024 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=4); [9618/32 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8); [9618/32 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10).

| Drawback | Exam-style phrasing |
| --- | --- |
| variable delay | packets may take different routes and arrive at different times |
| ordering overhead | a service that needs ordered data may have to buffer out-of-order arrivals |
| overhead | each packet needs a header |
| congestion possible | packets may be delayed or lost in busy networks |
| less predictable for real-time | delay/jitter can affect live audio/video |

#### Strong answer
> Out-of-order arrivals can delay delivery to an application. For example, TCP buffers later bytes while waiting for a gap to be filled. Packet headers also add extra overhead.

---

## Function of a Router in Packet Switching
### What does a router do?

Sources: [9618/33 · May/June 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_33.pdf#page=9); [9618/31 · October/November 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_31.pdf#page=8).

A router receives packets, examines the destination address in the packet header, chooses a suitable next hop / route, and forwards the packet.

#### Exam-style answer
> A router reads the destination IP address in the header, consults its routing table for available next hops and forwards the packet along the selected route. It also decreases the packet’s hop limit; a packet whose limit is exhausted is discarded rather than circulating indefinitely.

#### Router decision factors
+ destination IP address
+ routing table
+ network congestion
+ failed / unavailable links
+ hop count / TTL
+ best available route, not always physically shortest

#### Diagram
```mermaid
flowchart LR
A[Packet arrives at router] --> B[Read destination IP address]
B --> C[Check routing table]
C --> D{Best available next hop?}
D --> E[Forward packet]
D --> F[Choose alternative route if link fails]
F --> E
```

#### Common weak answer
> Router sends data to the internet.

Better:
> Router forwards packets by using the destination IP address and routing table to choose the next hop.

---

## Circuit Switching vs Packet Switching

Sources: [9618/32 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=9); [9618/32 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_32.pdf#page=10); [9618/32 · October/November 2024 · Q1(a), 1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_32.pdf#page=4); [9618/32 · May/June 2023 · Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_32.pdf#page=8); [9618/31 · October/November 2024 · Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=5); [9618/31 · October/November 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_31.pdf#page=6); [9618/32 · May/June 2025 · Q4](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_32.pdf#page=6).

| Feature | Circuit switching | Packet switching |
| --- | --- | --- |
| Path | dedicated path established first | no dedicated path needed |
| Data format | message usually remains as a stream | data split into packets |
| Route | all data follows same route | packets may take different routes |
| Bandwidth | capacity reserved for the circuit | bandwidth shared |
| Order | data arrives in same order | packets may arrive out of order |
| Fault tolerance | failure may break connection | later packets may take another available route |
| Setup time | setup needed before transmission | no dedicated setup path required |
| Best for | continuous real-time communication | internet data, file transfer, email, web traffic |

### 4-mark compare answer
> Circuit switching establishes a dedicated path before data transfer begins, whereas packet switching does not require a dedicated path. In circuit switching, all data follows the same route, but in packet switching, packets may take different routes. Circuit switching reserves bandwidth for the selected channel, whereas packet switching shares bandwidth. Packet switching may require packets to be reassembled at the destination.

---

## Key exam terms
### Protocols
+ **standard set of rules**
+ **successful data transfer**
+ **communication between devices**
+ **compatibility between devices / platforms**
+ **independent of hardware / software**

### TCP/IP Stack
+ **layers within a stack**
+ **adjacent layer**
+ **Application, Transport, Internet, Link**
+ **message passes down the stack when sent**
+ **message passes up the stack when received**
+ **Link Layer interfaces directly with the network**

### Application Layer
+ **services / interface with the user**
+ **access to applications**
+ **file transfer / email / network file access**
+ **protocols used to exchange data**

### Transport Layer
+ **end-to-end delivery**
+ **logical communication between applications**
+ **TCP segments and sequence numbers**
+ **TCP reconstructs the byte stream in order**
+ **TCP retransmits missing data**

### Packet Switching
+ **data broken into packets**
+ **packet header**
+ **source and destination IP address**
+ **sent independently**
+ **different routes**
+ **next hop selected using a routing table**
+ **arrive out of order**
+ **TCP can restore byte order and retransmit missing data**
+ **UDP alone does not provide these guarantees**

### Circuit Switching
+ **dedicated path / channel**
+ **established before transmission**
+ **same path for whole communication**
+ **allocated bandwidth available**
+ **reserved capacity unavailable to others, even when idle**
+ **setup delay**
+ **no alternative route if failure occurs**

### Router
+ **reads destination IP address**
+ **uses routing table**
+ **selects next hop**
+ **best available route**
+ **forwards packet**

---

## Topic-Specific Common Confusions
| Question type | Weak answer | Better answer |
| --- | --- | --- |
| Define protocol | “a connection method” | “a standard set of rules for communication / data transfer” |
| Why protocols needed | “so internet works” | “so devices using different hardware/software/platforms can communicate successfully” |
| TCP/IP layers | wrong order | Application → Transport → Internet → Link |
| Layer interaction | “all layers communicate together” | “each layer accepts input from adjacent higher/lower layer” |
| Application Layer | “the layer with apps” | “provides services/protocols used by applications to exchange data” |
| Transport Layer | “moves data” | “provides end-to-end delivery. TCP segments, sequences and reassembles data” |
| SMTP/POP3/IMAP | mixing send/receive | SMTP sends; POP3/IMAP receive; IMAP synchronises across devices |
| BitTorrent | “downloads files” | “peer-to-peer file sharing; users share directly” |
| Packet switching | “data goes different ways” | “each packet has a header and is routed independently” |
| Circuit switching | “uses one route” | “dedicated path established before transmission and used for whole communication” |
| Router | “connects internet” | “reads destination IP and forwards packet using routing table” |
| Benefits | generic “faster” | state exact reason: shared bandwidth / rerouting / steady rate / ordered delivery |

---

## Scenario Answer Bank
| Scenario | Best answer direction |
| --- | --- |
| A company wants stable long continuous voice communication | circuit switching; dedicated path; steady rate; same route |
| A website sends pages over the internet | packet switching; packets routed independently; a reliable transport can restore the byte stream |
| A route between two networks fails | routers can forward later packets along an available alternative route. TCP can retransmit missing data |
| Live call needs predictable delay | circuit switching may be suitable; reserved capacity and same route |
| Many users share network bandwidth | packet switching; bandwidth can be shared efficiently |
| Email client sends email | SMTP |
| Email client receives and downloads email | POP3 |
| User wants emails synchronised on phone and laptop | IMAP |
| User downloads a web page | HTTP / HTTPS |
| Client transfers files to server | FTP |
| Users share a large file directly with each other | BitTorrent; peer-to-peer sharing |
| A packet reaches a router | router reads destination IP, checks routing table, forwards to next hop |

---

## Protocol Selection Drill

For each situation, name the most suitable protocol and explain its role. Choose from IMAP, BitTorrent, FTP, SMTP, HTTP and POP3. **[12]**

1. An outgoing mail server passes a message towards its recipient's mail server.
2. A user needs consistent server folders and read/unread states on a phone and laptop.
3. A client downloads messages for local storage; synchronising server folders is not required.
4. A browser requests a web page from a web server.
5. Peers exchange pieces of a large shared file, with clients also uploading pieces they hold.
6. A user transfers files between a client and a remote file server.

**Total: 12 marks**

### Protocol Selection Drill Answers

Suggested allocation: one mark for each protocol and one for its linked role.

1. SMTP: sends/relays outgoing email between mail systems.
2. IMAP: manages messages/folders on the server and synchronises their state across clients.
3. POP3: downloads mailbox messages to a client; server copies may be retained or removed according to settings.
4. HTTP: client requests and server responses transfer web resources; HTTPS adds TLS protection.
5. BitTorrent: peers download and upload file pieces within a swarm, distributing transfer load.
6. FTP: a client sends/retrieves files using a file-transfer service.

## TCP/IP Message Transfer Drill

A browser sends an HTTP request to a server on another network. Trace the request down the four TCP/IP layers at the sender and up the four layers at the receiver. State one relevant action at each layer. **[8]**

### TCP/IP Message Transfer Drill Answers

- Sender application layer: HTTP creates the request and passes application data down. **[1]**
- Sender transport layer: TCP divides data into segments and adds port/control information for end-to-end delivery. **[1]**
- Sender internet layer: IP adds logical source/destination addresses and selects delivery between networks. **[1]**
- Sender link layer: the IP datagram carrying the TCP segment is placed in a frame for the current link. **[1]**
- Receiver link layer: receives the frame, checks/removes link information and passes the contained data up. **[1]**
- Receiver internet layer: checks the destination IP information and passes the payload to the required transport protocol. **[1]**
- Receiver transport layer: TCP checks, orders and reassembles segments and uses the port to select the application. **[1]**
- Receiver application layer: the web server receives and processes the HTTP request. **[1]**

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
1. Define the term protocol. [1]  
2. State the four layers of the TCP/IP protocol stack in order from top to bottom. [2]  
3. State the purpose of SMTP. [1]  
4. State one difference between POP3 and IMAP. [1]  
5. Describe one function of the Transport Layer. [1]  
6. State what is meant by packet switching. [2]  
7. Give one drawback of circuit switching. [1]  
8. State one function of a router in packet switching. [1]

## Quick Check Answers
1. A standard set of rules for communication / data transfer. [1]  
2. Application, Transport, Internet, Link. Suggested allocation: [1] for two/three in correct relative order, [2] for all four.
3. SMTP sends email messages / transfers email to or between mail servers. [1]  
4. POP3 downloads/receives email; IMAP allows email to be accessed/synchronised across devices without removing it from server. [1]  
5. Provides end-to-end delivery between processes. Accept one TCP function, such as using sequence numbers to restore byte order or retransmitting missing data. [1]
6. Data is split into packets [1]. Packets are routed independently and may take different routes to the destination [1].
7. Dedicated path must be set up first / other users cannot use the reserved capacity / no alternative route if line fails / inefficient use of resources. [1]
8. Reads destination IP address and forwards packet using routing table / chooses next hop. [1]

---

## 20-Mark Exam Practice

**Total: 20 marks**
### Question 1: TCP/IP stack and protocols [7]
A student uses a laptop to submit a report by email over Wi-Fi. The mail server runs a different operating system and also hosts a website. Assume the mail connection uses TCP.

(a) Explain why the laptop and server can exchange the report despite their different operating systems. [2]

(b) A technician replaces Wi-Fi with a wired Ethernet connection. Identify which layer must now build a different frame and explain why the mail application can keep using its existing protocol. [2]

(c) Explain how the server directs incoming TCP data to the correct service and restores byte order if two segments arrive in reverse order. [2]

(d) The student later wants the same read status and folder changes on a phone. Name the mail retrieval protocol to use. [1]

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points
(a) The software on both devices follows common rules for message formats and exchanges [1]. Each can therefore interpret the other device's requests and responses independently of its operating system [1].

(b) The link layer constructs the Ethernet frame [1]. The application still uses the same lower-layer services because the framing details are handled below it [1].

(c) The destination port identifies the service [1]. TCP uses sequence numbers to place the bytes in the correct order before delivery [1].

(d) IMAP [1].

---

### Question 2: Packet switching [7]
A student sends a large file across the internet.

(a) Describe how packet switching is used to transmit the file. [4]  
(b) State two benefits of using packet switching. [2]  
(c) State one drawback of packet switching. [1]

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points
(a) File/data is split into packets [1]. Each packet has a header containing information such as source and destination IP addresses [1]. Packets are sent independently and may take different routes [1]. For a TCP transfer, missing data can be retransmitted and the byte stream reassembled in order [1].

(b) Any two: bandwidth can be shared; packets can be rerouted if a link fails; efficient for high-volume internet data; with TCP, only the missing data need to be retransmitted. [2]

(c) Packets may arrive out of order / variable delay / headers add overhead / packets may be lost or delayed. [1]

---

### Question 3: Circuit switching and routers [6]
(a) Describe circuit switching. [3]  
(b) Give one benefit for a live audio stream and one drawback of circuit switching. [2]

(c) Describe the function of a router in packet switching. [1]

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points
(a) A dedicated path/channel is established before data transmission begins [1]. The same path is used for the whole communication [1]. The path is released when communication ends [1].  
(b) Reserved capacity allows a steady audio stream, or the fixed path keeps samples in order [1]. Give the effect on delivery to earn this mark. Repeating the path description from (a) alone is insufficient. A drawback is the setup delay, loss of the circuit if a link fails or the inability of others to use reserved capacity even when it is idle [1].

(c) Router reads destination IP address and forwards packet to next hop / best available route using routing table. [1]

---

## Final Revision Checklist

- [ ] I can trace data through all TCP/IP layers.
- [ ] I can explain and select required application protocols.
- [ ] I can compare circuit and packet switching in context.
- [ ] I can explain router decisions and end-to-end packet delivery.
- [ ] I can complete and self-mark both chapter practices.
