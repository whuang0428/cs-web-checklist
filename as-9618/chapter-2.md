# AS 9618 Chapter 2: Communication

<div class="chapter-meta"><strong>AS 9618 · Paper 1</strong><span>9618 · 2027–2029 · Version 3</span></div>

## Official Syllabus Checklist

Revise: networks and topologies; packets; internet services; hardware; Ethernet and bit streaming.

> The checklist paraphrases the syllabus for revision. Use the official syllabus as the final authority.

## Core Knowledge

Use the topic sections below to connect definitions, processes, comparisons and calculations.


<span id="_3-one-page-mind-map" class="legacy-anchor" aria-hidden="true"></span>

## Chapter at a Glance

Use this map to choose, trace, explain and justify.

### Choose the network

<span lang="zh-CN">根据范围、所有权和服务方式选择网络方案。</span>

- Decide between a LAN and WAN using geographical scope and infrastructure ownership.
- Choose client-server for centralised services and peer-to-peer for simple direct sharing.
- Select a topology by relating reliability, cost and traffic to the scenario.

**Exam cue:** State and justify the network type, model and topology.

### Trace the journey

<span lang="zh-CN">按数据经过的设备顺序说明每一步的作用。</span>

- Follow data from the user's device through the local network to its destination.
- Identify each device and explain the role it performs.
- Connect addressing and DNS resolution to the requested internet service.

<ol class="overview-route" aria-label="Data route from a device to a DNS or application server">
  <li><svg aria-hidden="true"><use href="assets/overview-icons.svg#device"></use></svg><span>Device</span></li>
  <li><svg aria-hidden="true"><use href="assets/overview-icons.svg#switch"></use></svg><span>Switch</span></li>
  <li><svg aria-hidden="true"><use href="assets/overview-icons.svg#router"></use></svg><span>Router</span></li>
  <li><svg aria-hidden="true"><use href="assets/overview-icons.svg#internet"></use></svg><span>Internet</span></li>
  <li><svg aria-hidden="true"><use href="assets/overview-icons.svg#server"></use></svg><span>DNS / Server</span></li>
</ol>

**Exam cue:** Name the order and role of each device.

### Select the technology

<span lang="zh-CN">把带宽、距离、成本和环境与介质或设备匹配。</span>

- Choose copper, fibre or wireless transmission for the required link.
- Identify access devices such as a NIC or WNIC, WAP and modem.
- Match bandwidth, distance, interference, mobility and cost to the scenario.

**Exam cue:** State the medium and access device, then justify both.

### Score the marks

<span lang="zh-CN">答案必须引用场景，并写出设备的具体作用。</span>

- Justify every network choice with evidence from the scenario.
- Name the device and explain its specific role rather than listing hardware.
- Keep the internet, WWW, IP address, URL and DNS as distinct concepts.

**Exam cue:** Justify, name the device and avoid concept confusion.

---

## 2.1 Networks including the Internet

### Purpose and benefits of networking devices

Sources: [9618/12 · May/June 2023 · Q1(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=3).

#### Core idea

A network connects computers and devices so that they can communicate and share resources.

#### Benefits of networking

| Benefit | Student-friendly explanation | Exam-style phrasing |
| --- | --- | --- |
| Share hardware | <span lang="zh-CN">多台电脑可以共用</span> printers / storage | **share resources / peripherals** |
| Share data | <span lang="zh-CN">用户可以访问共同文件</span> | **share files / data** |
| Central backup | <span lang="zh-CN">数据可统一备份</span> | **centralised backup** |
| Central security | <span lang="zh-CN">管理员可统一设置权限</span> | **centralised access rights / permissions** |
| Communication | <span lang="zh-CN">用户可发送</span> messages / email / video calls | **communication between users** |
| Software management | <span lang="zh-CN">可以集中安装或更新软件</span> | **centralised software update / management** |

#### Drawbacks of networking

| Drawback | Explanation |
| --- | --- |
| Initial cost | cables, switches, servers, WAPs cost money |
| Management complexity | large network needs trained network manager |
| Security risk | malware/hacking can spread through network |
| Server failure | if central server fails, many users may be affected |
| Dependency | users may lose access when network connection fails |

#### Exam-style answer

> A network allows devices to share resources, share data and communicate. It can also allow centralised backup, centralised security and centralised software management.

---

## LAN and WAN

Sources: [9618/13 · May/June 2023 · Q2(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=3); [9618/12 · May/June 2025 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=10); [9618/12 · October/November 2025 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=7); [9618/12 · May/June 2023 · Q1(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=3); [9618/13 · October/November 2024 · Q9(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=8).

### LAN — Local Area Network

#### Definition

> A LAN is a network that covers a small geographical area, usually one site, building, school or office.

#### Key features

+ Covers a **small area**
+ Hardware is usually **owned by one organisation**
+ Transmission media is often **private / dedicated**
+ Can use wired Ethernet or wireless WiFi
+ Usually easier to manage than a WAN

### WAN — Wide Area Network

#### Definition

> A WAN is a network that covers a large geographical area and connects LANs across cities, countries or continents.

#### Key features

+ Covers a **large geographical area**
+ Often connects multiple LANs
+ May use **external / public / leased transmission media**
+ May use the internet, cell phone network, satellite, fibre links, dedicated lines
+ More complex and more expensive to manage

### LAN vs WAN comparison

| Point | LAN | WAN |
| --- | --- | --- |
| Geographical area | small area | large area |
| Ownership | usually owned by one organisation | may use external / third-party infrastructure |
| Transmission media | usually dedicated/private | may use public/external/leased media |
| Cost | lower for one site | higher due to large area/infrastructure |
| Speed/latency | usually faster/lower latency | may be slower/higher latency |
| Example | school network | company network across cities |

#### Exam-style answer

> A WAN covers a larger geographical area than a LAN. A WAN may use external or non-company-owned transmission media, while a LAN usually uses dedicated hardware and media owned by the organisation.

#### Common mistake

| Weak answer | Why weak | Better answer |
| --- | --- | --- |
| WAN is wireless and LAN is wired | Not always true | WAN covers larger area; LAN covers smaller area |
| WAN is just the internet | Too narrow | WAN can use internet or other long-distance infrastructure |
| LAN is faster | Sometimes true, but needs reason | LAN often has lower latency because devices are closer and media is local |

---

## Network Models

### Client-server model

Sources: [9618/13 · May/June 2025 · Q3(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_13.pdf#page=7); [9618/11 · May/June 2024 · Q5(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=6).

#### Meaning

A **server** provides services or resources. A **client** requests and uses those services.

#### Examples

+ File server stores shared files
+ Web server sends web pages
+ Email server handles email
+ Print server manages printer jobs
+ Authentication server checks usernames/passwords

#### Benefits

| Benefit | Explanation |
| --- | --- |
| Centralised management | easier to control users, files and permissions |
| Centralised backup | important data can be backed up from one place |
| Better security | access rights can be managed centrally |
| Easier updates | software/data can be maintained centrally |

#### Drawbacks

| Drawback | Explanation |
| --- | --- |
| Server cost | dedicated server hardware/software can be expensive |
| Server failure | many clients lose access if server fails |
| Network manager needed | needs specialist maintenance |
| Bottleneck | server may become overloaded |

#### Exam-style answer

> In a client-server network, clients request services or data from a central server. This allows centralised management, backup and security, but the server can be expensive and may become a single point of failure.

---

### Peer-to-peer model

Sources: [9618/11 · May/June 2021 · Q4(a), Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s21_ms_11.pdf#page=6).

#### Meaning

In a **peer-to-peer network**, each computer can act as both client and server. There is no central server controlling the network.

#### Benefits

+ Cheaper because no dedicated server is needed
+ Simple to set up for small networks
+ Users can share files directly
+ No single central server dependency

#### Drawbacks

+ Harder to manage security
+ Backups are not centralised
+ Files may be duplicated or inconsistent
+ Performance depends on individual peers
+ Not suitable for large organisations

#### Scenario choice

| Scenario | Better model | Reason |
| --- | --- | --- |
| Small home network | peer-to-peer | cheap and simple |
| School network | client-server | needs central login, access rights and backup |
| Business with sensitive data | client-server | better central security |
| Temporary file sharing between two laptops | peer-to-peer | direct sharing is enough |

---

### Thin client and thick client

Sources: [9618/12 · May/June 2024 · Q3(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=6); [9618/12 · May/June 2023 · Q1(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=3); [9618/13 · May/June 2023 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=4).

#### Thin client

A **thin client** depends heavily on a server for processing and storage.

+ Less local processing
+ Less local storage
+ Cheaper/simple client device
+ Needs reliable network/server connection
+ If server/network fails, client may not work properly

#### Thick client

A **thick client** can process and store more data locally.

+ More local processing
+ More local storage
+ Can work with less server dependency
+ More expensive hardware
+ Harder to update/security-manage individually

#### Comparison table

| Feature | Thin client | Thick client |
| --- | --- | --- |
| Processing | mostly server-side | mostly local/client-side |
| Storage | server-side | local + server possible |
| Hardware cost | lower | higher |
| Network dependency | high | lower |
| Central management | easier | harder |
| Offline use | poor | better |

#### Exam-style answer

> A thin client relies on the server for most processing and storage. A thick client performs more processing locally and can store more data locally.

---

## Network Topologies

Sources: [9618/11 · October/November 2023 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=5); [9618/11 · May/June 2024 · Q8(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=8); [9618/12 · October/November 2025 · Q5(b), Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=7); [9618/12 · May/June 2025 · Q6(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=11); [9618/13 · May/June 2023 · Q2(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=3).

### Bus topology

#### Structure

All devices connect to one central cable called the **backbone**.

```mermaid
flowchart LR
A[Computer A] --- B[Backbone cable]
C[Computer B] --- B
D[Printer] --- B
E[Computer C] --- B
```

#### Benefits

+ Cheap for small networks
+ Uses less cable than star
+ Simple basic layout

#### Drawbacks

+ Central cable failure can bring down network
+ Collisions likely when many devices transmit
+ Performance decreases with more devices
+ Harder to isolate faults

#### Topology clue

> all devices connect to a central cable  
> most likely to lose data through collisions

These describe **bus topology**.

---

### Star topology

#### Structure

Each network node has a separate, direct link to the central device, usually a **switch**. A network printer has its own link. A USB printer shared through a computer is a local peripheral of that computer.

```mermaid
flowchart TD
S[Central switch]
S --- C1[Computer 1]
S --- C2[Computer 2]
S --- C3[Computer 3]
S --- P[Printer]
S --- SV[Server]
S --- R[Router / modem<br/>Internet access]
```

#### Benefits

+ Easy to add/remove devices
+ If one cable fails, only that device is affected
+ Fewer collisions when using a switch
+ Easier to identify faults
+ Good for office/school LANs

#### Drawbacks

+ Central switch failure affects whole network
+ More cable than bus
+ Switch adds cost

#### Drawing exam tip

When asked to draw a star topology:

+ Put **switch** in the centre.
+ Connect each device directly to the switch.
+ Label every device.
+ If internet access is mentioned, connect **router/modem** to the switch.
+ Do not connect computers in a chain.

---

### Mesh topology

#### Structure

Devices have multiple connections to other devices, giving packets multiple possible paths.

```mermaid
flowchart LR
A[Node A] --- B[Node B]
A --- C[Node C]
A --- D[Node D]
B --- C
B --- D
C --- D
```

#### Benefits

+ Very robust
+ Multiple paths for packets
+ If one link fails, data can use another route
+ Good fault tolerance

#### Drawbacks

+ Expensive because many connections are needed
+ Complex to install/manage
+ More cabling/wireless links required

#### Topology clue

> multiple paths for packets  
> robust against damage because if any line fails, the rest of the network retains functionality

These describe **mesh topology**.

---

### Hybrid topology

A **hybrid topology** combines two or more topologies, such as star-bus or star-mesh.

#### Use

Large real networks often use hybrid layouts because one topology may not fit all parts of the organisation.

---

### Topology choice scenario bank

| Scenario | Best topology | Why |
| --- | --- | --- |
| Small temporary network, very low cost | bus | uses little cable, cheap |
| Office LAN with computers, printers, server | star | central switch, easy management, fewer collisions |
| Critical network needing high reliability | mesh | multiple paths, robust if link fails |
| Large company with different departments | hybrid | combines suitable layouts for different areas |

---

## Packets and Transmission between Hosts

Sources: [9618/12 · October/November 2023 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=8); [9618/12 · October/November 2025 · Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=7); [9618/13 · May/June 2024 · Q5(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=6).

### Packet basics

Data is split into **packets** before being transmitted across a network.

Each packet commonly contains:

+ source address
+ destination address
+ packet number / sequence number
+ payload/data
+ error checking data

### Why packets are used

+ Large data can be split into manageable parts
+ Different packets can take different routes
+ Lost/corrupt packets can be resent
+ Network bandwidth can be shared by many users

### Packets in topologies

| Topology | Packet route idea |
| --- | --- |
| Bus | packets travel along backbone; devices check if packet is for them |
| Star | device sends frame to switch, which looks up the destination MAC address |
| Mesh | packets can use different routes; alternative path if a link fails |

#### Exam-style wording

> Packets include a destination address. Network devices use the destination address to forward the packet to the correct device or next network.

---

## Cloud Computing

Sources: [9618/12 · October/November 2025 · Q8(a)(i), Q8(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=10); [9618/13 · October/November 2023 · Q3(a)(i), Q3(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_13.pdf#page=4); [9618/11 · October/November 2023 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=4); [9618/13 · May/June 2024 · Q5(a)(i), Q5(a)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=6).

### Meaning

Cloud computing means using remote servers over a network/internet to store, process or manage data instead of relying only on local hardware.

### Public cloud vs private cloud

| Type | Meaning | Example scenario |
| --- | --- | --- |
| Public cloud | shared cloud infrastructure provided by a third-party provider | small business uses online storage |
| Private cloud | cloud infrastructure dedicated to one organisation | bank stores sensitive internal data |

### Benefits

+ Data can be accessed from different locations
+ Less need to buy local servers
+ Scalable storage/processing
+ Provider may handle maintenance and updates
+ Easier collaboration
+ Backup/disaster recovery can be improved

### Drawbacks

+ Requires reliable internet connection
+ Ongoing subscription cost
+ Security/privacy concerns
+ Less control over infrastructure
+ Provider downtime can affect users
+ Possible data transfer delay/latency

#### Scenario answer

> A public cloud may be suitable when a small business wants scalable storage without buying servers. A private cloud may be more suitable when sensitive data must stay under the organisation’s control.

---

## Wired and Wireless Networks

Sources: [9618/13 · May/June 2023 · Q2(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=4); [9618/13 · October/November 2025 · Q4(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=6); [9618/13 · October/November 2025 · Q4(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_13.pdf#page=7); [9618/13 · October/November 2024 · Q9(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=8).

### Wired networks

#### Copper cable

| Feature | Explanation |
| --- | --- |
| Cost | usually cheaper than fibre |
| Speed | acceptable for many LANs |
| Interference | affected by electromagnetic interference more than fibre |
| Distance | shorter effective distance than fibre |

#### Fibre-optic cable

| Feature | Explanation |
| --- | --- |
| Speed | very high bandwidth |
| Distance | can transmit over long distances |
| Interference | not affected by electromagnetic interference |
| Cost | more expensive and harder to install |
| Security | harder to tap without detection |

### Wireless networks

#### Radio waves / WiFi

+ Used for wireless LANs
+ Devices connect through a WAP or wireless router
+ Convenient because no physical cable is needed
+ Can suffer from interference, weaker signal, security issues

#### Microwaves

+ Used for line-of-sight communication
+ Can be used between buildings or with satellites
+ Requires clear path
+ Weather/obstacles may affect signal

#### Satellites

+ Useful for remote areas
+ Covers wide geographical areas
+ Higher latency because signal travels long distances
+ Can be affected by weather

### Wired vs wireless comparison

| Point | Wired | Wireless |
| --- | --- | --- |
| Mobility | poor | good |
| Installation | cables needed | easier where cabling is difficult |
| Speed/stability | usually faster/more stable | can be affected by signal/interference |
| Security | harder to intercept physically | easier to intercept if not secured |
| Cost | cabling can cost more initially | fewer cables, but WAPs/security needed |

#### Exam-style answer

> Wired networks usually provide faster and more reliable transmission, but cabling can be expensive and limits mobility. Wireless networks allow mobile devices to connect more easily, but may suffer from interference and security risks.

---

## Cell Phone Network

Sources: [9618/12 · May/June 2025 · Q6(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=10).

### Exam focus

You should be able to explain how a smartphone accesses a company WAN using the cell phone network.

#### How data is transmitted

1. The land area is divided into **cells**.
2. Each cell has a **tower / base station / antenna**.
3. The smartphone sends and receives data wirelessly using **low-power radio signals**.
4. The tower receives and transmits data between the phone and the wider network.
5. Multiple devices can communicate with the same tower at the same time.
6. As the user moves, connection can be handed over to another cell/tower.

#### Exam-style answer

> The area is divided into cells. Each cell has a tower with an antenna. The smartphone communicates wirelessly with the tower using low-power radio signals. The tower transmits the data to the wider network.

#### Common mistake

| Mistake | Correction |
| --- | --- |
| saying “the phone connects directly to the WAN” | mention tower/base station/cell phone network |
| saying “satellite” for every mobile connection | normal smartphone data usually uses cell towers |
| forgetting wireless signal | say radio signals/frequencies |

---

## LAN Hardware

Sources: [9618/11 · October/November 2023 · Q2(a), Q2(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_11.pdf#page=4); [9618/12 · May/June 2024 · Q3(c)(i), Q3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=6); [9618/12 · May/June 2025 · Q6(d), Q6(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=11); [9618/12 · October/November 2025 · Q5(b), Q5(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=7); [9618/12 · October/November 2023 · Q7(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=7); [9618/12 · October/November 2023 · Q7(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=8).

### Switch

#### Role

A switch connects devices in a LAN. It learns which port a device uses from the source MAC address of an incoming frame. For a unicast frame it looks up the destination MAC address.

#### Exam-style wording

+ records the source MAC address and the port on which the frame arrived
+ forwards a frame for a known destination on a different port to that port alone
+ floods an unknown unicast to the other forwarding ports in the same LAN until it learns the destination's port
+ provides a central point of connection
+ enables connected devices to communicate

#### Student answer

> A switch can deliver a frame to one known destination port, leaving other ports free of that traffic. If the destination port is unknown, the switch sends copies out the other eligible ports. The source MAC address on a reply tells the switch which port now leads to that device.

---

### Router

#### Role

A router connects different networks and forwards packets between networks.

#### Key points

+ Connects LAN to WAN/internet
+ Uses IP addresses to decide where to send packets
+ Can act as default gateway
+ Can choose a route for packets
+ Usually has a public IP address on the internet side
+ Can use NAT to allow private LAN devices to access internet

#### Exam-style answer

> A public IP address on the router's internet interface lets other networks route packets to it. Firewall rules determine which incoming connections are allowed.

---

### Modem

#### Role

A modem converts signals so data can be sent over transmission media such as phone lines.

#### Exam-style wording

> Converts digital data into analogue for transmission down phone lines, or converts analogue data into digital after transmission.

#### Exam warning

Modern network devices often combine router and modem in one box, but in answers keep the roles separate:

+ **router**: forwards packets between networks
+ **modem**: converts signal form for transmission medium

---

### Dedicated lines

A dedicated line is a private/direct connection between sites.

#### Benefits

+ faster transmission
+ more reliable connection
+ not shared with general public traffic in the same way
+ can improve security/control

#### Exam-style answer

> A dedicated line provides a direct/private connection, which can provide faster and more reliable transmission.

---

### Other LAN hardware

| Hardware | Role |
| --- | --- |
| Server | provides services/resources to clients |
| NIC | allows a device to connect to wired network |
| WNIC | allows a device to connect wirelessly |
| WAP | allows wireless devices to connect to a wired/wireless LAN |
| Bridge | connects two LAN segments using same protocol |
| Repeater | regenerates/amplifies signal to extend range |
| Cables | carry data in wired network |

---

## Ethernet and CSMA/CD

Sources: [9618/13 · May/June 2024 · Q5(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=6); [9618/13 · May/June 2024 · Q5(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_13.pdf#page=7); [9618/12 · October/November 2025 · Q5(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_12.pdf#page=7); [9618/12 · October/November 2023 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=8); [9618/12 · May/June 2023 · Q1(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_12.pdf#page=3).

### Ethernet

Ethernet is a set of protocols for wired LAN communication. Data is carried in **frames** with source and destination addresses and error-checking information. On a shared Ethernet medium, CSMA/CD controls access.

### Collision

A collision happens when two devices transmit on the same shared medium at the same time, causing data to interfere.

### CSMA/CD

**CSMA/CD** = Carrier Sense Multiple Access / Collision Detection

#### Process

1. Device listens to check if the transmission medium is free.
2. If free, it transmits data.
3. If another device transmits at the same time, a collision is detected.
4. Devices send a **jam signal** and abort the transmission.
5. Each waits a **random backoff time** before checking the medium again.
6. If it is free, retransmit; repeated collisions increase the possible waiting interval.

#### Exam-style answer

> Listen before sending. On detecting a collision, send a jam signal, stop, wait a random time, then check again and retransmit when the medium is free.

#### Scope warning

CSMA/CD applies to a **shared, half-duplex Ethernet medium**. Match the question: an Ethernet description may require frames and addressing; a CSMA/CD question requires the access and collision sequence.

---

## Bit Streaming

Sources: [9618/11 · May/June 2025 · Q2(a), Q2(b)(i), Q2(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=5); [9618/12 · October/November 2023 · Q6(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=6); [9618/13 · October/November 2024 · Q9(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=8); [9618/11 · May/June 2024 · Q2(e)(i), Q2(e)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=4).

### Meaning

Bit streaming is transmitting media as a continuous stream of bits so the user can start watching/listening before the whole file has downloaded.

### Real-time bit streaming

Used for live events, video calls and live conferences.

#### Features

+ Data is transmitted continuously
+ Usually uploaded to a media server
+ Users download from the media server
+ Data is stored briefly in a buffer
+ User views/listens from the buffer
+ Delay must be small because it is live

#### Exam-style answer

> The video is transmitted continuously as a series of bits. The video is uploaded to a media server and downloaded by users. The data is sent to a buffer on the user’s device and the user views the stream from the buffer.

### On-demand bit streaming

Used for videos/music available at any time.

#### Features

+ File is stored on a server before the user requests it
+ User can pause/rewind/fast-forward more easily
+ Less time pressure than live streaming
+ Buffering can occur before playback

### Buffer in streaming

A buffer temporarily stores data before playback.

#### Why needed

+ Transmission speed may vary
+ Receiving/processing speed may differ from sending speed
+ Buffer reduces playback interruption
+ Allows smooth streaming

### Importance of bit rate and broadband speed

| Term | Meaning | Effect |
| --- | --- | --- |
| Bit rate | amount of data needed per second for the stream | higher quality usually needs higher bit rate |
| Broadband speed | rate at which user can receive data | must be high enough for smooth streaming |
| Buffering | waiting while enough data is collected | happens when speed is too low/unstable |

### Compression and real-time streaming

Video-conferencing questions may combine compression with real-time streaming.

#### Why compress video before real-time streaming?

+ Video is data-intensive
+ File size/data rate is reduced
+ Less bandwidth is needed
+ Buffering is reduced
+ People with lower bandwidth can still participate
+ In live conversation, lower buffering reduces delay and prevents users being behind

#### Lossy vs lossless for real-time streaming

Choose from the stated constraints. **Lossy** can reduce the data rate enough for live transmission when some quality loss is acceptable. **Lossless** preserves all original data where quality must be retained and the available bandwidth is sufficient.

#### Justification

+ Reduces file size more than lossless
+ Requires less bandwidth
+ Reduces buffering more
+ Some removed data may not be noticed by users
+ Slight quality reduction is acceptable in video calls
+ Example: reduce video resolution or audio sample rate

---

## WWW, Internet, URL and DNS

### Internet vs World Wide Web

Sources: [9618/11 · May/June 2021 · Q4(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s21_ms_11.pdf#page=7).

| Term | Meaning |
| --- | --- |
| Internet | global network of interconnected networks using TCP/IP |
| World Wide Web | collection of web pages/websites accessed using the internet |

#### Exam-style answer

> The internet is the physical/global network infrastructure. The WWW is a service that runs on the internet and consists of websites and web pages.

#### Common mistake

| Mistake | Correction |
| --- | --- |
| Internet and WWW are the same | WWW uses the internet; it is not the whole internet |
| WWW is hardware | WWW is a service/resource system, not physical cables |

---

### Hardware supporting the internet

Sources: [9618/12 · May/June 2024 · Q3(c)(i), Q3(c)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_12.pdf#page=6); [9618/11 · May/June 2025 · Q2(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_11.pdf#page=5).

| Hardware / infrastructure | Use |
| --- | --- |
| Modem | converts signals for transmission over lines |
| Router | forwards packets between networks |
| Dedicated lines | private/direct high-speed link |
| PSTN | traditional telephone network infrastructure |
| Cell phone network | mobile data using cells/towers/radio signals |
| Servers | store and provide web/data services |
| Fibre/copper/satellite links | carry data over distance |

---

### IP addresses

Sources: [9618/12 · October/November 2023 · Q7(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=7); [9618/12 · October/November 2023 · Q7(d)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=9); [9618/11 · October/November 2025 · Q7(a), Q7(b)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=11); [9618/12 · May/June 2025 · Q6(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s25_ms_12.pdf#page=10); [9618/11 · May/June 2024 · Q8(b)(i), Q8(b)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s24_ms_11.pdf#page=8); [9618/11 · May/June 2023 · Q4(d)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=7).

An IP address identifies a device/interface on a network so packets can be routed.

#### IPv4

+ 32 bits
+ four groups
+ each group is 8 bits
+ groups shown in denary
+ separated by full stops
+ example: `192.168.1.10`

#### IPv6

+ 128 bits
+ eight groups
+ each group has 4 hexadecimal digits
+ separated by colons
+ consecutive groups of zeros can be replaced by `::` once
+ example: `2001:0DB8:0000:0000:0000:FF00:0042:8329`

#### IPv4 vs IPv6 table

| Feature | IPv4 | IPv6 |
| --- | --- | --- |
| Total bits | 32 bits | 128 bits |
| Groups | 4 groups | 8 groups |
| Group size | 8 bits | 4 hexadecimal digits / 16 bits |
| Separator | full stops | colons |
| Address space | smaller | much larger |
| Example | `192.168.1.1` | `2001:DB8::1` |

---

### Public vs private IP address

| Type | Meaning | Security implication |
| --- | --- | --- |
| Public IP | globally routable on the internet | a firewall can still block incoming traffic |
| Private IP | routable between internal subnets | not routed on the public internet, but internal access still needs controls |

#### Exam-style answer

> A web server can have a public IP address and accept web requests while its firewall blocks other services.

#### Exam-style answer

> A school laptop on one campus can reach a printer on a different campus subnet if internal routes and access rules allow it. Both addresses can be private. The laptop can receive its address from a DHCP server while an administrator sets the printer's address manually.

---

### Static vs dynamic IP address

| Type | Meaning | Use |
| --- | --- | --- |
| Static IP | does not change each time the device connects | useful for servers, printers, remote access |
| Dynamic IP | can change when device connects | common for normal client devices |

#### Exam-style phrasing

> A dynamic IP address can change each time the computer connects to a network.

---

### Subnetting

Sources: [9618/12 · October/November 2023 · Q7(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w23_ms_12.pdf#page=8); [9618/11 · May/June 2023 · Q4(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_11.pdf#page=8); [9618/13 · May/June 2023 · Q2(e)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_s23_ms_13.pdf#page=4); [9618/13 · October/November 2024 · Q9(d)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w24_ms_13.pdf#page=9).

Subnetting divides a network into smaller subnetworks. An IP address has a **network ID** and a **host ID**: hosts in the same subnet share the network ID and have different host IDs. The subnet mask identifies the split.

#### Benefits

+ Reduces network traffic within each subnet
+ Improves performance
+ Improves security by separating groups/devices
+ Easier management
+ Faults can be isolated

#### Student answer

> Subnetting divides a network into smaller subnetworks. This reduces traffic because data can stay within its subnet and improves security because access can be controlled between subnetworks.

---

### URL

A **URL** identifies the location of a resource on the World Wide Web.

Example:

```text
https://www.example.com/revision/chapter2.html
```

| Part | Meaning |
| --- | --- |
| `https` | protocol |
| `www.example.com` | domain name / host |
| `/revision/chapter2.html` | path/resource |

### DNS

Sources: [9618/11 · October/November 2025 · Q7(c)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/9618_w25_ms_11.pdf#page=11).

DNS = **Domain Name Service / Domain Name System**

#### Role

DNS translates a human-readable domain name into an IP address.

#### Process

1. User enters a URL/domain name in the browser.
2. Browser/computer checks local cache.
3. If there is no cached address, the computer queries DNS for the hostname `www.example.com`.
4. DNS server returns the matching IP address.
5. The browser contacts the server at that address, establishes a secure HTTPS connection and requests `/revision/chapter2.html`.
6. Web server sends the requested web page/resource.

#### Exam-style answer

> DNS resolves/translates a domain name into the corresponding IP address so the browser can locate and request the resource from the correct web server.

---

## Key exam terms

| Topic | Keywords / phrases to memorise |
| --- | --- |
| LAN | small geographical area; one site/building; dedicated hardware |
| WAN | large geographical area; connects LANs; external/non-company-owned media |
| Client-server | central server; clients request services; centralised backup/security |
| Peer-to-peer | no central server; each computer can act as client and server |
| Thin client | relies on server for processing/storage |
| Thick client | performs processing locally; local storage |
| Bus | central cable/backbone; collisions; cheap; cable failure affects network |
| Star | central switch; all devices connected directly; easy fault isolation |
| Mesh | multiple paths; robust; expensive/complex |
| Switch | learns MAC-to-port mappings and uses the destination MAC address to forward frames |
| Router | connects networks; uses IP address; forwards packets; default gateway |
| Modem | converts digital to analogue / analogue to digital |
| Dedicated line | direct/private connection; faster transmission |
| Cell network | cells; tower/antenna; low-power radio signals |
| Real-time streaming | continuous bits; media server; buffer; live/low delay |
| Compression | reduce file size; less bandwidth; less buffering |
| IPv4 | 32 bits; four 8-bit groups; full stops |
| IPv6 | 128 bits; eight groups; hexadecimal; colons; `::` for zeros |
| Public IP | globally routable on the internet, subject to access controls |
| Private IP | routed internally across permitted subnets, configured manually or via DHCP |
| Dynamic IP | can change when reconnecting |
| DNS | translates domain name to IP address |
| URL | locates resource on WWW |

---

## Topic-Specific Common Confusions

| Mistake | Why it is weak | Correct exam wording |
| --- | --- | --- |
| Saying WAN is always wireless | WAN can be wired/wireless | WAN covers large geographical area |
| Saying LAN is always one room | too narrow | LAN covers small area such as building/site |
| Drawing star topology as a chain | wrong topology | every device connects directly to central switch |
| Saying a switch always sends data to every port | confused with a hub | look up the destination MAC address and distinguish known from unknown destinations |
| Saying router connects devices in same LAN | incomplete | router connects different networks / LAN to internet |
| Saying modem “gives internet” only | too vague | converts digital/analogue signals for transmission |
| Saying IPv6 is just “newer” | does not state an examinable difference | 128 bits, 8 groups, hex, colons |
| Saying a private IP guarantees security | ignores internal access | private addresses are not routed on the public internet, but internal traffic may still need filtering |
| Saying DNS “stores websites” | wrong | DNS maps domain names to IP addresses |
| Saying streaming downloads whole file first | wrong | data is played from a continuous stream/buffer |
| Saying lossless is best for video calls | usually wrong | lossy reduces file size more and lowers bandwidth/buffering |

---

## Scenario Answer Bank

### Company with multiple city offices

> A WAN is suitable because the company has multiple sites in different cities. A WAN covers a large geographical area and can connect LANs at different sites. It may use external transmission media or the internet/cell phone network.

### Office LAN with computers, printers and server

> A star topology is suitable because all devices can connect directly to a central switch. If one cable fails, only that device is affected. The switch can forward data directly to the intended recipient.

### Critical network where link failure cannot stop communication

> A mesh topology is suitable because there are multiple paths for packets. If one link fails, packets can be routed through another path, so the network is more robust.

### Smartphone driver connecting to company WAN

> The phone communicates wirelessly with a cell tower using low-power radio signals. The land is divided into cells and each cell has a tower/antenna that receives and transmits data to the wider network.

### Video conference using real-time streaming

> Real-time bit streaming sends video continuously as a series of bits. The stream is uploaded to a media server and users download it. Data is stored in a buffer so the user can view the stream smoothly even if transmission speed varies.

### Why compress video conference data?

> Video is data-intensive, so compression reduces the file size/data rate. This reduces bandwidth use and buffering, allowing people with lower bandwidth to take part and reducing delay in the conversation.

### Why use lossy compression for real-time streaming?

> Lossy compression is suitable because it reduces file size more than lossless, so less bandwidth is needed and buffering is reduced. Some data can be removed without noticeably affecting the user experience.

### Router has public IP address

> When a router uses a public IP address for NAT, replies from the internet are routed to that address. The router uses its translation table to forward them to the correct internal device.

### DNS used when entering a URL

> The user enters a URL containing a domain name. DNS translates the domain name into its IP address so the browser can contact the correct web server and request the resource.

---

## Process Diagrams

### Real-time bit streaming

```mermaid
flowchart LR
A[Camera / microphone captures live video] --> B[Video compressed]
B --> C[Uploaded continuously to media server]
C --> D[Sent as stream of bits]
D --> E[Buffer on user's device]
E --> F[Video played from buffer]
```

### DNS lookup

```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant DNS as DNS Server
    participant Web as Web Server
    User->>Browser: Enter URL
    Browser->>DNS: Request IP for domain name
    DNS-->>Browser: Return IP address
    Browser->>Web: Request resource using IP address
    Web-->>Browser: Send web page / resource
```

### Packet transmission in a star LAN

```mermaid
flowchart LR
A[Computer A] --> S[Switch]
S --> B[Computer B]
S --- C[Printer]
S --- D[Server]
S --- R[Router]
R --> I[Internet]
```

---

---

## Targeted Syllabus Drill

1. Compare client-server and peer-to-peer networks. Include the role of a client, server and peer, one benefit and one drawback of each model, and explain why a large network may be divided into subnetworks. **[10]**
2. For bus, star, mesh and hybrid topologies, describe the layout and explain how data travels between two hosts. For the mesh, include what happens if a link fails. For the hybrid, use two switched stars joined by a backbone. **[8]**
3. Distinguish public and private cloud storage, then give two benefits and two drawbacks of storing organisational data in the cloud. **[6]**
4. Compare copper cable, fibre-optic cable, radio/Wi-Fi, microwave and satellite as transmission media. Give one relevant strength or limitation for each. **[5]**
5. State the purpose of each LAN component: switch, server, network interface card, wireless network interface card, wireless access point, cables, bridge and repeater. **[8]**
6. Explain how a modem, the PSTN, a dedicated line and a cellular network can support access to the internet. **[4]**
7. For IP addressing, compare the lengths and written formats of IPv4 and IPv6 addresses, explain the purposes of subnetting and associating an address with a device, compare public and private addresses in terms of internet visibility/security, and distinguish static from dynamic allocation. **[10]**
8. For `https://maps.example.org/routes/blue.html`, explain what the browser looks up using DNS, what it receives and how it locates the correct resource on the server. Assume an empty cache. **[3]**

### Targeted Syllabus Drill Answers

1. A client requests a service/resource and a server provides/manages it centrally **[2]**. Central administration, security or backup is a benefit, while server cost/dependence or a bottleneck is a drawback **[2]**. In peer-to-peer networking, each peer can request and provide resources **[1]**. Low setup cost/direct sharing is a benefit, while inconsistent security, backup or availability is a drawback **[2]**. Subnetworks divide a larger network into manageable broadcast/address groups, reducing unnecessary traffic or separating departments/security zones **[2]**. One developed comparison **[1]** could explain that one central backup schedule covers shared server files while each peer’s files may need separate arrangements. **[10]**
2. Each layout earns one mark and the corresponding journey earns one more. **[8]**
   - **Bus:** nodes share a backbone. All attached hosts receive the signal and the addressed host accepts the frame.
   - **Star:** each node has its own link to the centre. A switch uses a learned destination MAC address to forward the frame to the receiving host's port.
   - **Mesh:** interconnected nodes provide multiple routes. A router can select a different next hop towards the packet's destination when a link fails and an alternative route is available.
   - **Hybrid:** two or more topology types are combined. Between these stars, data goes via the first switch, across the shared backbone and through the second switch to the destination.
3. Public cloud infrastructure is shared between customers and operated by a provider, whereas a private cloud is dedicated to one organisation **[2]**. Benefits include access from different locations, scalable capacity, provider-managed maintenance or off-site resilience **[2]**. Drawbacks include dependence on connectivity/provider availability, recurring cost, migration/lock-in, or confidentiality/control concerns **[2]**. **[6]**
4. Copper is inexpensive and simple but has lower bandwidth/more electromagnetic interference than fibre **[1]**. Fibre has high bandwidth, low attenuation and immunity to electromagnetic interference but can cost more to install/terminate **[1]**. Radio/Wi-Fi supports mobility without cabling but is affected by interference, range and interception **[1]**. Terrestrial microwave can provide a high-capacity point-to-point link but normally needs line of sight **[1]**. Satellite covers remote/wide areas but has high latency, weather effects or high cost **[1]**. **[5]**
5. Switch: forwards frames to the appropriate LAN port **[1]**. Server: provides centrally managed services/resources to clients **[1]**. NIC: provides a device's wired network interface **[1]**. WNIC: provides its wireless network interface **[1]**. Wireless access point: connects wireless devices to the LAN **[1]**. Cables: carry signals between wired devices **[1]**. Bridge: connects/filters traffic between LAN segments **[1]**. Repeater: regenerates a weakened signal to extend distance **[1]**. **[8]**
6. A modem converts between the signalling required by the access link and the computer/network's digital data **[1]**. The PSTN can carry an internet connection over the public telephone network **[1]**. A dedicated line provides an always-available link reserved for the customer **[1]**. A cellular network provides internet access using a mobile radio connection to a base station **[1]**. **[4]**
7. IPv4 uses 32 bits, IPv6 uses 128 **[1]**. IPv4 normally uses dotted decimal and IPv6 uses colon-separated hexadecimal groups **[1]**. Subnetting divides an address/network into smaller logical networks for management, routing, traffic or security **[2]**. An IP address identifies/locates a network interface so packets can be delivered **[1]**. A public address is globally routable **[1]**. A private address can be routed between internal subnets but not across the public internet **[1]**. This reduces direct exposure but does not replace access controls **[1]**. A static address, such as a manually configured printer address, stays assigned until changed **[1]**. A dynamic address is leased for a period, commonly by DHCP, and may change **[1]**. **[10]**
8. The browser queries DNS for the hostname `maps.example.org` **[1]**. It receives a matching IP address **[1]**, contacts that server over HTTPS and requests `/routes/blue.html` **[1]**. **[3]**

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

1. State one difference between a thin client and a thick client. [1]
2. State one difference between client-server and peer-to-peer networking. [1]
3. Distinguish a public cloud from a private cloud and state one drawback of cloud computing. [2]
4. Explain how CSMA/CD handles a collision on shared, half-duplex Ethernet. [2]
5. State one difference between the internet and the World Wide Web. [1]
6. State one difference between IPv4 and IPv6. [1]
7. What does DNS do? [1]
8. Why is a buffer used in bit streaming? [1]

## Quick Check Answers

1. A thin client depends mainly on server processing/storage; a thick client performs more processing and storage locally.
2. Client-server uses dedicated central servers; in peer-to-peer, devices provide resources directly to one another without a dedicated central server.
3. A public cloud is shared infrastructure supplied to customers, whereas a private cloud is dedicated to one organisation **[1]**; one drawback such as dependence on network/provider availability, ongoing fees, migration difficulty or reduced direct control **[1]**. **[2]**
4. Both stations detect the collision and stop sending the frame [1]. Each waits for a random back-off interval, then checks the medium and retries when idle [1].
5. The internet is the global network infrastructure; the WWW is a collection of linked web resources accessed over it.
6. IPv4 is 32 bits; IPv6 is 128 bits / IPv4 uses full stops; IPv6 uses colons.
7. Translates domain names into IP addresses.
8. Temporarily stores data to allow smooth playback when transmission speed varies.

---

## 20-Mark Exam Practice

**Total: 20 marks**

### Question 1 — WAN and cell phone network [5]

A delivery company has offices in three cities. Drivers use smartphones to connect to the company network while travelling.

**(a)** State two ways a WAN is different from a LAN. [2]  
**(b)** A driver's phone is uploading a delivery photo through cell A. As the van moves, the signal from tower A weakens and tower B can serve the phone. Explain how the network can keep the upload going, including the link from the phone and the route onward. [3]

<span id="question-1-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 1 Indicative Marking Points

**(a)** Suggested allocation: 1 mark each:

+ WAN covers larger geographical area; LAN covers smaller area.
+ WAN may use external / non-company-owned transmission media; LAN usually uses dedicated / company-owned hardware or media.
+ WAN may connect several LANs.

**(b)** The phone uses radio to send the photo data to tower A [1]. The network hands the connection over to tower B as coverage changes [1]. Tower B relays the remaining data via the mobile network to the company network [1].

---

### Question 2 — Star topology and switch [8]

A school office has six computers, one server, two network printers and one router for internet access. All ten devices are separate nodes on one wired star LAN.

**(a)** Describe how the devices are connected in this topology. [3]  
**(b)** A computer on port 2 sends a unicast frame to the printer on port 6. The switch has just restarted with an empty address table. The printer replies. Explain how the switch handles the first frame, the reply and a second frame from that computer to the printer. Assume all ports are in one LAN and forwarding. [3]

**(c)** Give one drawback of using a star topology and explain why it is nevertheless suitable for this office. [2]

<span id="question-2-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 2 Indicative Marking Points

**(a)** A switch is at the centre [1]. Each of the six computers has a separate link to the switch [1]. The server, both network printers and the router also have their own direct links to the switch [1]. Connecting a printer via a computer or the router via the server loses the last mark.

**(b)** The printer's MAC address is unknown, so the switch floods the first frame to all other ports, including port 6 [1]. It learned the computer's source address on port 2 from that frame, so it sends the reply only to port 2 [1]. The reply's source address identifies port 6 as the printer's port, so only port 6 receives the second frame [1].

**(c)** Suggested allocation: 1 mark for a drawback:

+ If central switch fails, the network is affected.
+ More cable/cost than bus.

Suggested allocation: 1 mark for a contextual justification, such as a cable failure affects only one office device, the switch forwards traffic directly, or the server/printers can all connect through one managed central device. **[2]**

---

<span id="question-3-ip-addresses-dns-and-url-4" class="legacy-anchor" aria-hidden="true"></span>

### Question 3 — IP addresses, DHCP and subnetting [4]

**(a)** Complete the following statements. [3]

+ In the usual decimal notation, the four parts of an IPv4 address are separated by __________.
+ In full, uncompressed notation, an IPv6 address has eight groups of __________ digits.
+ DHCP can lease a __________ IP address from a pool. This address may change when the device reconnects.

**(b)** Explain one purpose of subnetting. [1]

<span id="question-3-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 3 Indicative Marking Points

**(a)** Suggested allocation: 1 mark each:

+ full stops
+ hexadecimal (also accept “four hexadecimal” for each full group)
+ dynamic

**(b)** Subnetting divides a network into smaller subnetworks to reduce local traffic or allow security/access controls between subnets. [1]

---

### Question 4 — Real-time bit streaming [3]

(a) Distinguish real-time bit streaming from on-demand bit streaming. [1]

(b) Explain how source bit rate, broadband speed and buffering affect whether a stream plays smoothly. [2]

<span id="question-4-mark-scheme" class="legacy-anchor" aria-hidden="true"></span>

#### Question 4 Indicative Marking Points

(a) Real-time streaming is captured/transmitted while the event occurs, whereas on-demand content is already stored and starts when requested. [1]

(b) The connection must deliver data at least as quickly as the source consumes its bit rate **[1]**; a buffer stores data ahead of playback to absorb short speed variations, but sustained broadband speed below the required bit rate eventually empties it and causes interruption **[1]**. **[2]**

---

## Final Revision Checklist

- [ ] I can compare network models, topologies and transmission media.
- [ ] I can trace switching, routing, DNS and internet communication.
- [ ] I can explain Ethernet, IP addressing and cloud services.
- [ ] I can explain the protocols and communication technologies specified for AS Section 2.1.
- [ ] I can complete and self-mark both chapter practices.
