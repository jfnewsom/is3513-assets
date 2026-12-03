# M3-CH09 Slide Guide: Network Fundamentals

**Deck ID:** M3-CH09
**Title:** Module 3 • Chapter 9: Network Fundamentals
**Source structure:** Approved merged outline v2 (38 slides, one video)
**Source content:** John's 2022 CH09 deck (topics only); Lab 3.1 JSON (Network Addressing Fundamentals) and Lab 3.2 JSON (Protocol Analysis Tools)
**Target length:** about 28 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch09`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script (T C P, V L A N) so ElevenLabs reads the letters. Each slide has an `Image` line; NEW means a ChatGPT image is needed, and the prompts are in the companion file. Slides 11 and 13 are two-column, slide 37 is structure and slide 38 is support, none of which has an image slot. Source URLs are unverified from the build container and need a check before release.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 3 • Chapter 9: Network Fundamentals"

### Video Script
Welcome to Module 3, chapter nine. Almost every attack you will study in this course travels over a network, and almost every defense you will build sits on one. So before we talk about detecting intrusions or hardening devices, we need to know how a network actually works. How is it arranged? What rules do the machines on it follow? How does a packet find its way from your laptop to a server on the other side of the world? And once you understand that, how do you divide a network into zones so that one failure does not become every failure? This is a long chapter, and it is the foundation for everything in this module.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: roadmap from cable to packet to router to zones

### Card content
- `kicker`: "ch09"
- `title`: "What This Deck Covers"
- `subhead`: "From cable to zone"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "How networks work, then how to divide them."
- `lead`: "Two halves: how packets travel, then how networks are separated."

### Bullets
- Architectures, topologies and protocols.
- IP, TCP, UDP, addressing and subnetting.
- How packets are delivered, locally and remotely.
- Security zones and the tools that separate them.

### Video Script
The deck has two halves. In the first half, we cover how networks are built and how packets travel: architectures and topologies, the layered model, the Internet Protocol, TCP and U D P, addressing, subnetting, and network address translation. This is the part that Lab 3.1 puts into practice. In the second half, we look at how networks are divided for security: zones, the D M Z, segmentation, virtual networks, tunnels, and the devices that sit on the network and enforce the rules. That half supports Lab 3.2, where you will capture and analyze real traffic. You cannot defend a network you cannot read, so the first half comes first.

### Key Terms
- Network: a means to connect two or more computers to share information.
- Protocol: an agreed-upon format for exchanging data between systems.

### Think About This
1. Which part of a network do you interact with most each day, and which part is invisible to you?
2. Why might understanding packets make you a better defender?

**Source:** https://www.rfc-editor.org/rfc/rfc1122

---

## Slide 3: Network Architectures

**Layout:** concept
**Image:** NEW: peer to peer ring beside client and server star

### Card content
- `kicker`: "ch09"
- `title`: "Network Architectures"
- `subhead`: "Size and style"
- `section_kicker`: "NETWORKS"
- `card_heading`: "Networks are classified by size and by style."
- `lead`: "A network connects computers so they can share information."

### Bullets
- LAN: small, local. WAN: large, far apart.
- Campus and metropolitan networks fall between.
- Intranet is internal; the Internet is global.
- Client/server centralizes; peer-to-peer shares.

### Video Script
By the simplest definition, a network is a means of connecting two or more computers to share information. The word covers a lot of ground. A local area network, or L A N, is small in size and geographic reach, such as a home or a small office. A wide area network, or W A N, covers a much larger area and links sites that may be far apart, like a corporate network connecting several offices. Between them are campus and metropolitan area networks. The Internet is the global network of networks, and an intranet is a network that works like the Internet but lives entirely inside an organization. And there are two styles of sharing. In client and server, machines request from a central server. In peer to peer, every machine can both ask and answer.

### Key Terms
- Local area network: a small network with limited geographic coverage, such as a home or office.
- Wide area network: a larger network that connects sites across a greater distance.

### Think About This
1. Is your home network a LAN or a WAN, and how do you know?
2. Which style, client and server or peer to peer, does a typical file server use?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 4: Network Topology

**Layout:** concept
**Image:** NEW: five small topology tiles

### Card content
- `kicker`: "ch09"
- `title`: "Network Topology"
- `subhead`: "How it is laid out"
- `section_kicker`: "NETWORKS"
- `card_heading`: "Topology is the shape of the connections."
- `lead`: "It can describe the physical wiring or the logical flow of data."

### Bullets
- Star: everything connects to a central point.
- Bus: devices share one cable.
- Ring: each device links to two neighbors.
- Mixed networks combine these shapes.

### Video Script
Topology refers to how a network is physically or logically arranged. In a star topology, every component connects to a central point, such as a switch, so one failed cable affects only one device, but the center is a single point of failure. In a bus topology, components share one cable, often called the bus. In a ring, each device connects to two neighbors and traffic passes around the loop. Most real networks are a mixed topology, combining these shapes, and you may also hear about mesh designs, where many devices link to many others. For security, topology matters because it decides where traffic can be watched, where it can be cut, and what happens when one piece fails.

### Key Terms
- Topology: how a network is physically or logically arranged.
- Star topology: components connected to a central point.

### Think About This
1. What is the single point of failure in a star topology?
2. Which topology is your home network closest to?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 5: Wireless

**Layout:** concept
**Image:** NEW: access point with waves and an eavesdropper

### Card content
- `kicker`: "ch09"
- `title`: "Wireless"
- `subhead`: "No cable to cut"
- `section_kicker`: "NETWORKS"
- `card_heading`: "Wireless moves packets without a physical link."
- `lead`: "The packets are the same. The medium is open to anyone in range."

### Bullets
- Hub and spoke: access point joins the wired side.
- Mesh: units talk to each other directly.
- No physical link means no physical boundary.
- Anyone in range can listen to the signal.

### Video Script
Wireless networking is the transmission of packetized data over a topology that does not use direct physical links. There are two common layouts. In hub and spoke, a wireless access point is the hub and connects the wireless clients to the wired network. In a mesh, wireless units talk directly to each other, with no central hub. The data inside is the same kind of packets you would see on a cable. What changes is the medium. A cable has a physical boundary: someone has to touch it. Radio does not. Anyone in range can listen, so wireless always needs added protection, and the wireless zones we cover later in this deck exist for that reason.

### Key Terms
- Wireless access point: a device that connects wireless clients to a wired network.
- Mesh: wireless units communicating directly with each other.

### Think About This
1. What physical limit does a cable provide that radio does not?
2. Why would a business separate guest wireless from its internal network?

**Source:** https://csrc.nist.gov/pubs/sp/800/153/final

---

## Slide 6: Network Protocols

**Layout:** concept
**Image:** NEW: two computers sharing a handshake

### Card content
- `kicker`: "ch09"
- `title`: "Network Protocols"
- `subhead`: "Shared rules"
- `section_kicker`: "PROTOCOLS"
- `card_heading`: "A protocol is an agreement about how to talk."
- `lead`: "Two machines cannot communicate until they agree on the format."

### Bullets
- A protocol is an agreed-upon data format.
- It sets error checking and compression rules.
- It signals when a transmission starts and ends.
- Many protocols exist; a few matter most today.

### Video Script
When engineers first connected computers together, they ran into an obvious problem. Two machines have to agree on how to communicate. That agreement is a protocol: an agreed-upon format for exchanging or transmitting data between systems. A protocol defines parameters such as the compression method, the type of error checking, and the way systems signal when they have finished sending or receiving. There have been many protocols over the years, including AppleTalk, Token Ring, and S N A, but a small family has won. Ethernet carries data across a local network, and the Internet Protocol suite carries it across the world. Those are the ones you need to know in detail.

### Key Terms
- Protocol: an agreed-upon format for exchanging or transmitting data between systems.

### Think About This
1. What would happen if two systems used different error-checking rules?
2. Why did one protocol family end up winning?

**Source:** https://www.rfc-editor.org/rfc/rfc1122

---

## Slide 7: The Layered Model

**Layout:** concept
**Image:** NEW: seven layers with a packet moving down and up

### Card content
- `kicker`: "ch09"
- `title`: "The Layered Model"
- `subhead`: "Divide the work"
- `section_kicker`: "PROTOCOLS"
- `card_heading`: "Layers let each protocol do one job."
- `lead`: "The OSI model describes seven layers a message passes through."

### Bullets
- OSI defines seven layers, top to bottom.
- Control passes down on the sender's side.
- It passes back up on the receiver's side.
- Each layer talks to its matching layer.

### Video Script
Most communications protocols were developed around the Open Systems Interconnection model, called O S I. It defines a framework for implementing protocols in seven distinct layers. When a message is sent, control passes from one layer to the next, from the application at the top down to the physical medium at the bottom. At the receiving end, the message passes back up through the same layers. Each layer does one job and speaks only to the layer above it, the layer below it, and its matching layer on the other machine. That division of labor is why we can swap a cable for wireless without rewriting every application. It is also why we can say a problem is at layer two or layer seven, and everyone knows roughly where to look.

### Key Terms
- OSI model: a seven-layer framework for implementing network protocols.
- Layer: one stage in the stack that handles a specific job.

### Think About This
1. Which layer would you check first if a cable were unplugged?
2. Why is it useful to give each layer one job?

**Source:** https://www.iso.org/standard/20269.html

---

## Slide 8: Packets

**Layout:** concept
**Image:** NEW: header, payload and trailer blocks

### Card content
- `kicker`: "ch09"
- `title`: "Packets"
- `subhead`: "Break it up"
- `section_kicker`: "PROTOCOLS"
- `card_heading`: "Data travels in small, self-describing chunks."
- `lead`: "Large messages are broken up before they cross a network."

### Bullets
- Smaller chunks share bandwidth fairly.
- A lost piece can be resent without the whole.
- The MTU is the largest packet a link carries.
- Over-large packets must be fragmented.

### Video Script
Large chunks of data must be broken into smaller, more manageable pieces before they cross a network. There are good reasons. Smaller pieces mean bandwidth is shared more fairly among systems, and if one piece is lost, you only retransmit that piece, not the whole message. Each piece is a packet, with a header that describes it and a trailer, wrapped around the data. The maximum transmission unit, or M T U, is the largest packet a network link can carry, and it decides how many packets a message becomes. If a packet is too big for a hop, a router in I P version four can break it into fragments. In I P version six, the sender works out the path M T U in advance instead, so fragmentation happens at the origin, not in the middle.

### Key Terms
- Packet: a small unit of data, with a header describing it.
- Maximum transmission unit: the largest packet a network channel can carry.

### Think About This
1. Why is it better to resend one lost packet than one lost message?
2. How could an attacker misuse fragmentation?

**Source:** https://www.rfc-editor.org/rfc/rfc791

---

## Slide 9: Internet Protocol

**Layout:** concept
**Image:** NEW: globe with addressed parcels

### Card content
- `kicker`: "ch09"
- `title`: "Internet Protocol"
- `subhead`: "Addressing and delivery"
- `section_kicker`: "IP"
- `card_heading`: "IP gives every packet an address to travel to."
- `lead`: "IP is a suite of protocols, in two versions: v4 and v6."

### Bullets
- IP is a suite, not a single protocol.
- Two versions are in use: IPv4 and IPv6.
- It addresses packets and routes them.
- TCP and UDP ride on top of IP.

### Video Script
The Internet Protocol is not really a single protocol but a suite of them, and two versions are in use today: version four and version six. Their job is addressing and delivery. Every packet carries a source address and a destination address, and the network uses the destination to decide where to send it next. The suite also includes supporting protocols, such as the one that carries control messages, which we look at shortly. Other protocols build on top of I P, most importantly T C P and U D P, which decide whether delivery is reliable or merely fast. When people say the Internet, a good part of what they mean is just this suite, doing the same job, billions of times a second.

### Key Terms
- Internet Protocol: the protocol suite that addresses and routes packets across networks.

### Think About This
1. Why does each packet need both a source and a destination address?
2. What do T C P and U D P add on top of I P?

**Source:** https://www.rfc-editor.org/rfc/rfc791

---

## Slide 10: IP Packets

**Layout:** concept
**Image:** NEW: an exploded packet with a magnifier

### Card content
- `kicker`: "ch09"
- `title`: "IP Packets"
- `subhead`: "Inside the packet"
- `section_kicker`: "IP"
- `card_heading`: "A packet has a header and a data section."
- `lead`: "The header describes the packet. The payload is what it carries."

### Bullets
- Header: everything needed to describe the packet.
- Data section: often called the payload.
- Source and destination addresses live in the header.
- IPv4 and IPv6 headers are laid out differently.

### Video Script
An I P packet, often called a datagram, has two main sections. The header contains all the information needed to describe the packet: where it came from, where it is going, how big it is, and which protocol is inside. The data section, sometimes called the payload, is what the packet is actually carrying. The layout of the header is different in I P version four and version six. Version six uses a simplified header, which can make routing more efficient. For a defender, the header is the most useful thing in a capture. It tells you who talked to whom, using which protocol, and it is what a firewall reads when it decides whether to let a packet pass.

### Key Terms
- Header: the part of a packet that describes it.
- Payload: the data a packet carries, also called the data section.

### Think About This
1. Which header fields would a firewall most need to read?
2. Why can a defender learn a lot from headers alone?

**Source:** https://www.rfc-editor.org/rfc/rfc791

---

## Slide 11: TCP vs UDP

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch09"
- `title`: "TCP vs UDP"
- `subhead`: "Reliable or fast"
- `left_kicker`: "RELIABLE"
- `left_heading`: "TCP, connection-oriented"
- `right_kicker`: "FAST"
- `right_heading`: "UDP, connectionless"

### Left bullets
- Builds a connection before data flows.
- Uses a three-way handshake to start.
- Sequence numbers keep packets in order.
- Lost packets are detected and resent.

### Right bullets
- No connection is built first.
- Very little error recovery.
- The sender never learns whether packets arrived.
- Lower overhead, so well suited to speed.

### Video Script
Two protocols make the Internet possible, and both run on top of I P. T C P is connection-oriented. It is designed to provide a reliable connection between two hosts. Before data flows, the two sides perform a three-way handshake to set it up. Each packet has a sequence number so it can be put back in order, and lost packets are noticed and resent. U D P is connectionless. It has very few error recovery services and no guarantee of delivery, and the sender has no idea whether packets arrived or arrived in order. That sounds worse, but it has far less overhead, so it suits things where speed beats perfection, such as live voice and video. As a defender, remember that the handshake is also something an attacker can abuse.

### Key Terms
- TCP: a connection-oriented protocol that provides reliable delivery.
- UDP: a connectionless protocol with no delivery guarantee.
- Three-way handshake: the exchange that sets up a T C P connection.

### Think About This
1. Why might a video call choose U D P over T C P?
2. What might an attacker do with the handshake?

**Source:** https://www.rfc-editor.org/rfc/rfc9293

---

## Slide 12: ICMP

**Layout:** concept
**Image:** NEW: ping pulse and echo

### Card content
- `kicker`: "ch09"
- `title`: "ICMP"
- `subhead`: "Control messages"
- `section_kicker`: "IP"
- `card_heading`: "ICMP reports on the network, and gets abused."
- `lead`: "A control and information protocol used by network devices."

### Bullets
- Checks whether a remote network is reachable.
- Measures how long a packet takes to arrive.
- Packets are small and connectionless.
- Attackers abuse it for denial of service.

### Video Script
The Internet Control Message Protocol, I C M P, is probably the third most commonly used protocol. It is a control and information protocol, used by network devices to find out things like whether a remote network is reachable and how long it takes to get there. The tool you know as ping uses it. Its messages are very small and connectionless, and that is the problem. A single system can generate thousands of I C M P packets in a very short time, which attackers have used for denial of service, and the protocol has been greatly abused over the last few years. Many networks therefore filter some I C M P messages. The trade is the usual one: block too much and you lose useful diagnostics.

### Key Terms
- ICMP: a control and information protocol used by network devices.
- Denial of service: an attack that prevents legitimate use of a system.

### Think About This
1. Why might a network administrator want to allow some I C M P traffic?
2. What makes small, connectionless packets easy to flood with?

**Source:** https://www.rfc-editor.org/rfc/rfc792

---

## Slide 13: IPv4 vs IPv6

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch09"
- `title`: "IPv4 vs IPv6"
- `subhead`: "Running out of addresses"
- `left_kicker`: "THE COMMON ONE"
- `left_heading`: "IPv4"
- `right_kicker`: "THE REPLACEMENT"
- `right_heading`: "IPv6"

### Left bullets
- Still the most common version in use.
- 32-bit addresses, so the space is running out.
- NAT stretches the supply of addresses.
- Longer-established tools and habits.

### Right bullets
- 128-bit addresses, an enormous space.
- Simplified header and new addressing scheme.
- IPsec is available natively in the protocol.
- Neighbor discovery brings new interception risks.

### Video Script
Version four is still the most common, but its address space is nearly exhausted. Version six was released to solve that, and it is slowly following the typical adoption curve. It has many similarities to the earlier version and a number of enhancements. The address space grows to a hundred and twenty-eight bits, which is so large that scanning every address for a response would take an impractically long time. The header is simpler, which can mean more efficient routing. I P sec is available natively, so security is built into the protocol. There is a cost, though. Version six adds the Neighbor Discovery Protocol, which supports automatic configuration but also opens new ways to intercept or interrupt traffic, for example by a malicious router attaching itself to the network.

### Key Terms
- IPv6: the newer version of the Internet Protocol, with 128-bit addresses.
- Neighbor Discovery Protocol: an IPv6 protocol used for automatic network configuration.

### Think About This
1. Why does a larger address space slow down scanning?
2. What new risk comes with automatic configuration?

**Source:** https://www.rfc-editor.org/rfc/rfc8200

---

## Slide 14: Local Packet Delivery

**Layout:** concept
**Image:** NEW: switch with four computers

### Card content
- `kicker`: "ch09"
- `title`: "Local Packet Delivery"
- `subhead`: "On the same network"
- `section_kicker`: "DELIVERY"
- `card_heading`: "Locally, packets use hardware addresses."
- `lead`: "Ethernet moves packets hop by hop using MAC addresses."

### Bullets
- Ethernet is the most widely used link protocol.
- Packets go to the destination's MAC address.
- ARP finds the MAC for a known IP address.
- ARP can be poisoned to redirect traffic.

### Video Script
Packet delivery divides into two cases. Local delivery is for packets sent on a local network, such as an office L A N, and Ethernet is the most widely implemented way to do it. On a local network, packets are addressed to the destination machine's hardware address, its M A C address. But applications work with I P addresses, so a system must first find out which M A C address belongs to the I P address it wants. It asks with the Address Resolution Protocol, A R P, and remembers the answer in a cache. Here is the security catch. A R P has no way to prove the answer is honest, so an attacker can poison the cache with false entries and slip into the middle of a conversation to sniff or hijack it.

### Key Terms
- MAC address: the hardware address used for local packet delivery.
- ARP: the protocol that maps an IP address to a MAC address.

### Think About This
1. Why can ARP poisoning put an attacker in the middle of a conversation?
2. Which layer of the OSI model does Ethernet belong to?

**Source:** https://www.rfc-editor.org/rfc/rfc826

---

## Slide 15: Remote Packet Delivery

**Layout:** concept
**Image:** NEW: packet hopping through three routers

### Card content
- `kicker`: "ch09"
- `title`: "Remote Packet Delivery"
- `subhead`: "Across networks"
- `section_kicker`: "DELIVERY"
- `card_heading`: "Beyond the LAN, routers pass the packet on."
- `lead`: "Remote delivery uses IP addresses, and routers choose each next hop."

### Bullets
- Remote delivery is addressed by IP address.
- DNS turns names into IP addresses.
- Routers consult forwarding tables for each hop.
- DNSSEC adds trust to DNS answers.

### Video Script
When a packet is going to a distant system, delivery is by I P address. You usually type a name, though, so your system first asks the Domain Name System, D N S, which turns the name into an address. Then comes routing: moving packets from one network to another. Routers use forwarding tables to decide where a packet should go next, and each router along the way makes its own decision, hop by hop. A trip often follows a local, remote, local pattern before it reaches its destination. The biggest difference between local and remote delivery is how the packet is addressed. And just like A R P, D N S was built without a way to authenticate answers, which is why D N S S E C was created, to make those answers trustworthy.

### Key Terms
- Routing: moving packets from one network to another.
- DNSSEC: an extension to D N S that lets answers be authenticated.

### Think About This
1. What could go wrong if a D N S answer cannot be trusted?
2. How does a router decide where a packet goes next?

**Source:** https://www.rfc-editor.org/rfc/rfc1034 and https://www.rfc-editor.org/rfc/rfc4033

---

## Slide 16: Number Systems

**Layout:** concept
**Image:** NEW: binary tiles to a hex tile

### Card content
- `kicker`: "ch09"
- `title`: "Number Systems"
- `subhead`: "Decimal, binary, hex"
- `section_kicker`: "ADDRESSING"
- `card_heading`: "Networks count in binary and read in hex."
- `lead`: "Moving between the three systems is the key addressing skill."

### Bullets
- Decimal is base ten, the one we speak.
- Binary is base two: ones and zeros.
- Hexadecimal is base sixteen, a compact form.
- One hex digit stands for four bits.

### Video Script
Addresses make sense only when you can move between number systems. Decimal is base ten, the one we use every day. Binary is base two, just ones and zeros, and it is what the network actually carries. Hexadecimal is base sixteen, and it is a compact way to write binary, because one hex digit stands for exactly four bits. For example, the decimal number ten is zero zero zero zero one zero one zero in binary, and the single character A in hexadecimal. You will see hex in M A C addresses, in I P version six addresses, and in packet captures. This is the first thing Lab 3.1 asks you to practice, and it will feel slow at first and fast soon after.

### Key Terms
- Binary: a base-two number system using only zero and one.
- Hexadecimal: a base-sixteen number system, a compact way to write binary.

### Think About This
1. How many bits does one hexadecimal digit represent?
2. Where in a packet capture would you expect to see hex?

**Source:** https://www.rfc-editor.org/rfc/rfc4291
**Source note:** Backs only the use of hexadecimal in IPv6 addresses. The base-10, base-2 and base-16 definitions are general mathematics, not from a standard.

---

## Slide 17: IP Addresses and Subnetting

**Layout:** concept
**Image:** NEW: address band split by a divider

### Card content
- `kicker`: "ch09"
- `title`: "IP Addresses and Subnetting"
- `subhead`: "Network part and host part"
- `section_kicker`: "ADDRESSING"
- `card_heading`: "A mask tells you where the network ends."
- `lead`: "An IPv4 address is 32 bits, written as four groups called octets."

### Bullets
- Network ID and host ID share the 32 bits.
- The subnet mask marks the dividing line.
- All zeros in the host part: the network address.
- All ones in the host part: the broadcast address.

### Video Script
An I P version four address is a thirty-two bit number, written as four groups of eight bits called octets. Some bits identify the network, the network I D, and the rest identify the host on that network, the host I D. Subnetting is the process of dividing one address space into smaller networks, and it relies on a subnet mask, which tells you exactly how many bits belong to the network. If you apply the mask to an address with a bitwise A N D, you get the network address. The host part has two reserved values. All zeros is the network address itself, and all ones is the broadcast address. Neither can be given to a host. Also memorize the private ranges: ten dot anything, one seventy-two sixteen through thirty-one, and one ninety-two one sixty-eight.

### Key Terms
- Subnet mask: a value that shows which bits are the network part and which are the host part.
- Broadcast address: the host part set to all ones, used to reach every host on the network.

### Think About This
1. Why can the network address and broadcast address not be given to hosts?
2. Which three address ranges are reserved for private use?

**Source:** https://www.rfc-editor.org/rfc/rfc1918

---

## Slide 18: Working a Subnet

**Layout:** concept
**Image:** NEW: block divided into four sub-blocks

### Card content
- `kicker`: "ch09"
- `title`: "Working a Subnet"
- `subhead`: "A worked example"
- `section_kicker`: "ADDRESSING"
- `card_heading`: "Borrow host bits to make more, smaller networks."
- `lead`: "Dividing 192.168.45.0 with a mask of 255.255.255.224."

### Bullets
- The default mask gives 254 hosts on one network.
- The new mask borrows three host bits.
- That gives eight subnets of 32 addresses.
- Each has 30 usable hosts after the two reserved.

### Video Script
Let us work one. Start with the address one ninety-two dot one sixty-eight dot forty-five dot zero. With the default mask of two fifty-five dot two fifty-five dot two fifty-five dot zero, you have a twenty-four bit network I D and eight host bits, which gives two hundred fifty-four usable hosts. Now suppose you use the mask two fifty-five dot two fifty-five dot two fifty-five dot two twenty-four. You have borrowed three bits from the host part. That creates eight subnets, each with thirty-two addresses, and since two are reserved in each, thirty usable hosts. The first subnet runs from zero to thirty-one. The next begins at thirty-two, then sixty-four, and so on. This is the visual count-out method you will practice in the lab: count in blocks, and the boundaries appear.

### Key Terms
- Subnetting: dividing a network address space into smaller networks.
- CIDR notation: a way to write an address and mask as a slash and a bit count.

### Think About This
1. How many hosts are usable if you borrow four bits instead of three?
2. What are the network and broadcast addresses of the second subnet?

**Source:** https://www.rfc-editor.org/rfc/rfc4632

---

## Slide 19: Network Address Translation

**Layout:** concept
**Image:** NEW: many houses funneling to one shared address

### Card content
- `kicker`: "ch09"
- `title`: "Network Address Translation"
- `subhead`: "Private to public"
- `section_kicker`: "ADDRESSING"
- `card_heading`: "NAT lets many private hosts share one address."
- `lead`: "It stretches limited address space and hides the inside layout."

### Bullets
- Private addresses are not routed on the Internet.
- A router or firewall translates them to public ones.
- Many inside hosts can share one public address.
- Outsiders see only the translating device.

### Video Script
To make up for the shortage of address space, we use network address translation, N A T. It translates private, nonroutable addresses into public, routable ones. The device doing the work, usually a firewall or a router, rewrites the source address on the way out and keeps a table so it can match each reply back to the right inside machine. Many inside hosts can share a single public address this way. A side effect is that outsiders see only the translating device and not the layout of the inside network, which helps privacy. It is not a security control on its own, though, because it hides addresses without checking whether traffic should be allowed. Keep that distinction clear.

### Key Terms
- NAT: translating private IP addresses into public ones.
- Private address: an address not routed across public networks.

### Think About This
1. Why is N A T not a replacement for a firewall?
2. How does a N A T device know which inside host a reply belongs to?

**Source:** https://www.rfc-editor.org/rfc/rfc3022

---

## Slide 20: Reading a Packet

**Layout:** concept
**Image:** NEW: magnifier over a stack of packet cards

### Card content
- `kicker`: "ch09"
- `title`: "Reading a Packet"
- `subhead`: "Putting the first half to work"
- `section_kicker`: "PRACTICE"
- `card_heading`: "Every layer you learned shows up in a capture."
- `lead`: "A packet capture ties addresses, protocols and flags together."

### Bullets
- Ethernet layer: source and destination MAC.
- IP layer: source and destination address.
- TCP or UDP: ports and handshake flags.
- Filters narrow a capture to what matters.

### Video Script
Everything in the first half of this deck shows up when you open a packet capture. The Ethernet portion shows the M A C addresses for the local hop. The I P portion shows the source and destination addresses and the protocol inside. The T C P or U D P portion shows the port numbers, and for T C P, the flags that reveal the three-way handshake. A capture can contain thousands of packets, so analysts use filters to narrow what they see, and that is the skill Lab 3.2 builds with Wireshark. Do not worry about memorizing field layouts. Learn to read a capture as a conversation: who started it, who answered, what they asked for, and whether anything looks wrong.

### Key Terms
- Packet capture: a recording of network traffic for analysis.
- Display filter: a rule that limits which captured packets are shown.

### Think About This
1. What does a T C P handshake look like in a capture?
2. What would make a conversation look wrong to you?

**Source:** https://www.wireshark.org/docs/

---

## Slide 21: Security Zones

**Layout:** concept
**Image:** NEW: floor plan of colored zones

### Card content
- `kicker`: "ch09"
- `title`: "Security Zones"
- `subhead`: "Second half: dividing the network"
- `section_kicker`: "ZONES"
- `card_heading`: "A secure network is built in layers of zones."
- `lead`: "Zones handle the trade-off between access and security."

### Bullets
- A modern network has several layers of protection.
- Each zone has its own security requirements.
- Zones sit between the inside and the Internet.
- Access is traded off against protection.

### Video Script
Now the second half. The first aspect of network security is layered defense. A modern secure network is not one big space with a wall around it. It has different layers of protection, and different zones provide those layers. The reason is the trade-off between access and security. The more freely people and systems can reach a resource, the easier it is to attack. The more you restrict it, the harder it is to use. Zones let you make that trade differently for different parts of the network. Between the inner, secure corporate network and the Internet, where no controls exist, you place intermediate zones with their own rules.

### Key Terms
- Security zone: a part of a network with its own defined security requirements.

### Think About This
1. Why not protect everything to the same level?
2. What goes in the most protected zone of your school's network?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 22: The DMZ

**Layout:** concept
**Image:** NEW: buffer zone between outside and inside

### Card content
- `kicker`: "ch09"
- `title`: "The DMZ"
- `subhead`: "A buffer zone"
- `section_kicker`: "ZONES"
- `card_heading`: "Public servers sit in the middle, not inside."
- `lead`: "A firewall on each side separates outside, DMZ and inside."

### Bullets
- It buffers the Internet from the inner network.
- Public services live there, such as web servers.
- Only filtered traffic is allowed into the zone.
- Machines in it are hardened and kept minimal.

### Video Script
A D M Z acts as a buffer zone between the Internet, where no controls exist, and the inner secure network, where the organization has security policies. To mark the zones and enforce the separation, a firewall is used on each side of the D M Z. Systems that must be reachable from outside, such as a public web server or a mail gateway, sit in the D M Z. That way, if one is compromised, the attacker is still not inside the inner network. Only filtered Internet traffic is allowed into the D M Z, and special attention goes to the settings of every device placed there. Those machines should be hardened: locked down, with unnecessary services removed. A D M Z is a place you expect to be attacked.

### Key Terms
- DMZ: a buffer zone between the Internet and an inner, secure network.
- Hardened system: a system whose functionality is locked down to preserve security.

### Think About This
1. Why not just put the public web server on the inner network?
2. What would you remove from a server in a D M Z?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 23: Internet, Intranet, Extranet

**Layout:** concept
**Image:** NEW: three overlapping circles

### Card content
- `kicker`: "ch09"
- `title`: "Internet, Intranet, Extranet"
- `subhead`: "Three trust levels"
- `section_kicker`: "ZONES"
- `card_heading`: "Public, private and shared: three levels of trust."
- `lead`: "Who may reach a network defines which of the three it is."

### Bullets
- The Internet: a worldwide set of networks.
- Intranet: internal, under administrator control.
- Extranet: part of the intranet shared with partners.
- Each has different rules and different risks.

### Video Script
Three terms describe how open a network is. The Internet is a worldwide connection of networks used to carry e-mail, files, financial records, and remote access. An intranet has the same functionality as the Internet for its users, but lies completely inside the trusted area of a network and under the security control of the system and network administrators. When information has to reach outsiders, there are two options: duplicate it onto machines in the D M Z, or use an extranet. An extranet is an extension of a selected portion of a company's intranet to external partners. It lets a business share information with customers, suppliers, and other trusted groups, using the same Internet protocols. Every step outward needs a deliberate decision about who is trusted and what they may see.

### Key Terms
- Intranet: an internal network with Internet-like functions under organizational control.
- Extranet: part of an intranet extended to selected external partners.

### Think About This
1. Which of the three would a supplier portal be, and why?
2. What would you check before opening an extranet to a new partner?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 24: Wireless Zones

**Layout:** concept
**Image:** NEW: guest and internal wireless separated by a wall

### Card content
- `kicker`: "ch09"
- `title`: "Wireless Zones"
- `subhead`: "Guests are not insiders"
- `section_kicker`: "ZONES"
- `card_heading`: "Give wireless its own zone, and guests another."
- `lead`: "A guest network should reach the Internet and little else."

### Bullets
- Place wireless networks in a separate zone.
- Isolate guests from systems they do not need.
- A honeypot looks real but holds fake data.
- A honeynet is a collection of honeypots.

### Video Script
Wireless needs its own treatment. Place wireless networks in a separate zone, so that a compromise of the radio side does not land an attacker on the inner network. Guests deserve their own zone too, isolated from every system they do not need to reach, which usually means they get Internet access and nothing else. The same zone idea supports deception. A honeypot is designed to look like a real server, but it holds fake data, and all traffic to it is suspect, so any activity is worth a look. A honeynet is a collection of honeypots, a whole decoy network designed to attract attackers. We will see honeypots again in the next chapter. Here, the point is that a zone can be a place to watch, as well as a place to protect.

### Key Terms
- Honeypot: a system designed to look real but hold fake data to attract attackers.
- Honeynet: a collection of honeypots.

### Think About This
1. What should a guest network be allowed to reach?
2. Why is all traffic to a honeypot treated as suspicious?

**Source:** https://csrc.nist.gov/pubs/sp/800/153/final

---

## Slide 25: Flat Networks

**Layout:** concept
**Image:** NEW: one open floor with a spreading threat

### Card content
- `kicker`: "ch09"
- `title`: "Flat Networks"
- `subhead`: "Simple, and risky"
- `section_kicker`: "SEPARATION"
- `card_heading`: "A flat network gives an intruder everywhere to go."
- `lead`: "No internal boundaries means no internal brakes."

### Bullets
- Everything sits on one shared network.
- It avoids packet-looping and recalculation issues.
- It is simple and efficient to run.
- One compromised host can reach all the others.

### Video Script
A flat network is one where everything sits together without internal divisions. There is an engineering reason for the design. Older loop-prevention methods interrupt traffic while the network recalculates, and those disruptions drove a push for flat designs that avoid packet-looping problems. Flat networks are simple and efficient. For security, they are a problem, because an attacker who compromises one machine can reach every other one, with nothing in between to slow them down. This is the problem Lab 3.1 has you analyze: you will look at a flat network and then divide it. The rest of this deck is a set of ways to put boundaries back in.

### Key Terms
- Flat network: a network with no internal boundaries between systems.

### Think About This
1. What is the main security cost of a flat network?
2. Why do engineers sometimes prefer one anyway?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 26: Segregation, Segmentation, Isolation

**Layout:** concept
**Image:** NEW: fence, wall and vault

### Card content
- `kicker`: "ch09"
- `title`: "Segregation, Segmentation, Isolation"
- `subhead`: "Three strengths of separation"
- `section_kicker`: "SEPARATION"
- `card_heading`: "Three ways to separate, from light to total."
- `lead`: "Each step adds a stronger break between systems."

### Bullets
- Segregation limits local traffic using addressing.
- Segmentation breaks a network into parts.
- Isolation separates items so they cannot interfere.
- Each break costs some continuity and convenience.

### Video Script
Three words get used almost interchangeably, so let us separate them. Segregation uses addressing schemes to limit local traffic to a small enclave within the larger environment. Segmentation breaks a network into separate pieces, and network engineers often dislike it, because every segment is by default a break in network continuity. Isolation separates systems so they cannot interfere with each other at all. The strength rises along the list, and so does the cost. Every break you add makes the network less convenient, so the question is not whether to separate, but how much, and for which systems. The most sensitive systems deserve isolation. A printer probably does not.

### Key Terms
- Segmentation: dividing a network into separate pieces.
- Isolation: separating items so they cannot interfere with each other.

### Think About This
1. Which systems on a network deserve isolation, and which just segmentation?
2. What does separation cost an organization?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 27: Physical Separation

**Layout:** concept
**Image:** NEW: two racks with a gap

### Card content
- `kicker`: "ch09"
- `title`: "Physical Separation"
- `subhead`: "Separate hardware"
- `section_kicker`: "SEPARATION"
- `card_heading`: "The strongest separation uses separate hardware."
- `lead`: "Separate switches, routers and cables keep traffic apart."

### Bullets
- Different equipment carries different traffic.
- It is the most secure method of separation.
- It is also the most expensive.
- Contracts may require it for some data.

### Video Script
Physical separation means separate physical equipment for the packets to use: separate switches, separate routers, and separate cables. It is the most secure way to separate traffic, because there is no shared device to misconfigure or attack. It is also the most expensive, because you buy and maintain everything twice. Some situations require it. There are contractual obligations where physical separation is called for, and certain sensitive systems are kept apart for that reason. You will sometimes hear about air gaps, two networks with no connection except a physical gap. Treat the word carefully. Data still crosses gaps, on removable media or through a person, and an air gap is not a guarantee.

### Key Terms
- Physical separation: using separate physical equipment for different traffic.
- Air gap: two networks with no connection except a physical gap.

### Think About This
1. Why might a contract demand physical separation?
2. How could data still cross an air gap?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 28: Enclaves

**Layout:** concept
**Image:** NEW: a dome inside a larger network

### Card content
- `kicker`: "ch09"
- `title`: "Enclaves"
- `subhead`: "Protected pockets"
- `section_kicker`: "SEPARATION"
- `card_heading`: "An enclave is a pocket of extra trust and care."
- `lead`: "Special protections cover a small area inside a larger network."

### Bullets
- Breaks a network into areas of trust.
- Traffic from outside the enclave is limited.
- Anything entering is screened before admission.
- It works alongside, not against, a flat design.

### Video Script
Breaking a network into enclaves creates areas of trust where special protections can be applied. Traffic from outside the enclave is limited, or properly screened before it is admitted. Think of a small group of systems that hold the most sensitive data, with a tight gate around them, inside a larger network that is otherwise relatively open. Enclaves are not diametrically opposed to a flat network. You can keep most of the network simple and flat while still protecting the pieces that matter most. That is an attractive compromise, because you spend your effort where the risk is. A research lab, a payment system, or a set of engineering workstations are all common enclaves.

### Key Terms
- Enclave: a protected area inside a network with limited, screened access.

### Think About This
1. Which systems at a university would make a good enclave?
2. How does an enclave differ from a D M Z?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 29: Logical Separation: VLANs

**Layout:** concept
**Image:** NEW: one switch, colored lanes

### Card content
- `kicker`: "ch09"
- `title`: "Logical Separation: VLANs"
- `subhead`: "Software-defined segments"
- `section_kicker`: "SEPARATION"
- `card_heading`: "A VLAN is a separate network on shared gear."
- `lead`: "Switches and software split one physical network into several."

### Bullets
- Machines on different switches act as one network.
- Built with switches and software.
- Trunks carry several VLANs between switches.
- Misconfigured trunks can break the separation.

### Video Script
A virtual L A N, or V L A N, is a logical implementation of a L A N. It allows computers connected to different physical networks to act and communicate as if they were on the same one, and it also divides a single network into multiple subnets based on function. It is implemented using switches and software. Trunking is the process of spanning a single V L A N across multiple switches, so packets from that V L A N can travel between them. The result is that the physical placement of equipment and cables is logically separated, so adjacent ports on a switch can belong to completely different networks. The security implication is that the separation is only as good as the configuration. Trunks and V L A Ns that are misconfigured can let traffic cross where it should not.

### Key Terms
- VLAN: a logical network that lets computers on different physical networks act as one.
- Trunk: a connection that carries several VLANs between switches.

### Think About This
1. Why might a hospital put medical devices on their own V L A N?
2. What could happen if a trunk is misconfigured?

**Source:** https://standards.ieee.org/ieee/802.1Q/10323/

---

## Slide 30: Zones and Conduits

**Layout:** concept
**Image:** NEW: two zones joined by a conduit

### Card content
- `kicker`: "ch09"
- `title`: "Zones and Conduits"
- `subhead`: "Controlled paths"
- `section_kicker`: "SEPARATION"
- `card_heading`: "A conduit is the only path between two zones."
- `lead`: "Define the zones, then define exactly how data may cross."

### Bullets
- A zone groups elements with shared requirements.
- A conduit is a path for data between zones.
- Data flows in or out only through conduits.
- Each conduit can be monitored and controlled.

### Video Script
A zone is a grouping of elements that share common security requirements, and those requirements differ from the ones outside the zone. A conduit is the path along which data flows between zones. This idea is common in industrial control networks, but it applies anywhere. The point of a conduit is that data flows into or out of a zone only through a defined path, and that path is something you can watch and control. That changes the design question. You stop asking whether a zone is secure in general, and you start asking what must pass between these two zones, in which direction, and what should be checked on the way. It is segmentation with discipline.

### Key Terms
- Zone: a grouping of elements that share common security requirements.
- Conduit: the path for data to flow between zones.

### Think About This
1. What should a conduit between a D M Z and the inside allow?
2. Why is monitoring a single conduit easier than monitoring a whole network?

**Source:** https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards

---

## Slide 31: Tunneling and VPN

**Layout:** concept
**Image:** NEW: encrypted tube through a public cloud

### Card content
- `kicker`: "ch09"
- `title`: "Tunneling and VPN"
- `subhead`: "Private paths on public networks"
- `section_kicker`: "TUNNELS"
- `card_heading`: "Tunnels carry private traffic across the Internet."
- `lead`: "Packets are wrapped inside other packets, and often encrypted."

### Bullets
- Tunneling puts packets inside packets.
- It lets dissimilar protocols share one stream.
- A VPN adds encryption to the tunnel.
- Site-to-site links join two networks securely.

### Video Script
Tunneling is a method of packaging packets so they can cross a network in a secure, confidential manner. It involves encapsulating packets within packets, which also lets dissimilar protocols coexist in a single communication stream. A virtual private network, V P N, adds encryption to that tunnel, so anyone watching the public network sees only scrambled traffic. There are two common uses. A remote access V P N connects an individual to the organization from outside. A site-to-site link connects two or more networks across an intermediary network, using a V P N or a tunnel to secure the traffic between them. Remember what a tunnel does and does not do. It protects the traffic in transit. It does not make either end trustworthy.

### Key Terms
- Tunneling: encapsulating packets within packets to cross a network securely.
- VPN: a tunnel with encryption that creates a private connection over a public network.

### Think About This
1. What does a V P N protect, and what does it not?
2. When would an organization use a site-to-site link?

**Source:** https://csrc.nist.gov/pubs/sp/800/77/r1/final

---

## Slide 32: Sensors and Collectors

**Layout:** concept
**Image:** NEW: sensors feeding a collector

### Card content
- `kicker`: "ch09"
- `title`: "Sensors and Collectors"
- `subhead`: "Seeing the traffic"
- `section_kicker`: "DEVICES"
- `card_heading`: "You cannot defend traffic you cannot see."
- `lead`: "Sensors watch the network and collectors gather what they see."

### Bullets
- Sensors capture data and can act on it.
- Collectors gather data for other systems.
- Correlation engines match data to known patterns.
- Packet filters pass or block at an interface.

### Video Script
A network that is divided into zones also has to be watched. Sensors capture data and can act on it. Collectors are sensors that gather data for processing by other systems. Correlation engines take sets of data and match patterns in them against known patterns, so that one odd event can be connected to a larger story. Packet filters pass or block packets at a network interface based on specific rules. Many enterprise switches can also copy the activity on one port to another, so an analyst can capture traffic without sitting in its path. The design goal is visibility. If a zone boundary is a place where something could go wrong, put a sensor on it, and make sure someone reads what it sees.

### Key Terms
- Sensor: a device that captures data and can act on it.
- Correlation engine: a system that matches sets of data against known patterns.

### Think About This
1. Where would you place sensors in a network with a D M Z?
2. Why is correlating many events better than reviewing one?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 33: Proxies

**Layout:** concept
**Image:** NEW: a go-between box

### Card content
- `kicker`: "ch09"
- `title`: "Proxies"
- `subhead`: "The go-between"
- `section_kicker`: "DEVICES"
- `card_heading`: "A proxy speaks for a client or a server."
- `lead`: "Requests go to the proxy, which passes them on."

### Bullets
- A proxy is a server between clients and systems.
- It can filter, cache and log requests.
- The real server or client stays out of direct view.
- Firewalls apply rules to decide what may pass.

### Video Script
Proxies are servers that act as a go-between for clients and other systems. A client sends its request to the proxy, and the proxy makes the request on the client's behalf and passes the answer back. That gives you a place to filter requests, cache popular content, and log who asked for what. It also keeps the real client or server out of direct contact with the other side. Firewalls are related. They are policy enforcement engines that decide whether traffic may pass, based on rules. And a V P N concentrator takes many individual V P N connections and terminates them at a single point on the network. All three are control points, each placed where traffic must cross.

### Key Terms
- Proxy: a server that acts as a go-between for clients and other systems.
- VPN concentrator: a device that terminates many V P N connections at one network point.

### Think About This
1. What can a proxy log that a direct connection cannot?
2. Why is a single control point easier to manage?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 34: Load Balancers

**Layout:** concept
**Image:** NEW: funnel to three servers

### Card content
- `kicker`: "ch09"
- `title`: "Load Balancers"
- `subhead`: "Spread the traffic"
- `section_kicker`: "DEVICES"
- `card_heading`: "Load balancers spread traffic across servers."
- `lead`: "No single server carries the whole load, or the whole risk."

### Bullets
- They take traffic in and distribute it.
- Servers stay available if one fails.
- DDoS mitigators shield away unwanted traffic.
- Aggregation switches link many other switches.

### Video Script
A load balancer takes incoming traffic from one network location and distributes it across several servers. That does two things. It lets a service handle more users than a single machine could, and it keeps the service available when one server fails. For security, that same property matters in an attack. A flood of traffic aimed at one machine can be spread across many, and D D o S mitigators sit in front and shield the service from unwanted packets. There are a couple of related devices. An aggregation switch just provides connectivity for several other switches. The theme throughout is that each of these devices is placed where traffic concentrates, which makes it both a useful control and an attractive target.

### Key Terms
- Load balancer: a device that distributes incoming traffic across multiple servers.
- DDoS mitigator: a device that shields a service from unwanted flood traffic.

### Think About This
1. How does a load balancer help when one server fails?
2. Why is a device where traffic concentrates also a target?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 35: Storage Area Networks

**Layout:** concept
**Image:** NEW: servers linked to storage by fiber

### Card content
- `kicker`: "ch09"
- `title`: "Storage Area Networks"
- `subhead`: "A network for storage"
- `section_kicker`: "DEVICES"
- `card_heading`: "A SAN makes remote disks look like local ones."
- `lead`: "A dedicated storage network carries data to and from servers."

### Bullets
- SANs provide remote storage across a network.
- iSCSI carries storage traffic over IP networks.
- Fibre Channel is a high-speed storage network.
- FCoE carries Fibre Channel over Ethernet.

### Video Script
Storage area networks, or S A Ns, provide remote storage of data across a network connection. They are designed so that the remote disk appears to the client machine as a local drive, not as attached storage. There are a few common protocols. iSCSI is a protocol for IP-based storage, and it can send storage traffic over existing network infrastructure, which makes it a low-cost option, limited mainly by available bandwidth. Fibre Channel is a high-speed network technology designed specifically for storage, carried over special cables, and its drawback is cost. F C o E encapsulates Fibre Channel frames so they can run over ten gigabit Ethernet. For security, treat the storage network as its own zone. It holds your data, so it deserves its own boundary.

### Key Terms
- Storage area network: a network that provides remote storage that appears local.
- iSCSI: a protocol for IP-based storage.

### Think About This
1. Why should a storage network be its own zone?
2. What is the trade-off between iSCSI and Fibre Channel?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 36: Reading a Network Diagram

**Layout:** concept
**Image:** NEW: diagram board with a magnifier

### Card content
- `kicker`: "ch09"
- `title`: "Reading a Network Diagram"
- `subhead`: "Putting the second half to work"
- `section_kicker`: "PRACTICE"
- `card_heading`: "A diagram shows the boundaries and the risks."
- `lead`: "Read a diagram by finding zones, conduits and control points."

### Bullets
- Find the zones and what each one holds.
- Trace the conduits between them.
- Locate firewalls, proxies and sensors.
- Ask what a compromised host could reach.

### Video Script
Here is how to use all of this. When you are handed a network diagram, do not read it as a pile of boxes and lines. Read it as a set of boundaries. First, find the zones and ask what each one holds and how much it matters. Second, trace the conduits between zones and ask what is allowed to cross. Third, find the control points: the firewalls, proxies, and sensors, and ask whether every conduit passes through one. Finally, pick any single host and ask what an attacker could reach from it. If the answer is everything, you are looking at a flat network. Lab 3.1 closes with you drawing a topology diagram of your own, and this is the lens to use on it.

### Key Terms
- Network diagram: a drawing of a network's devices, links and zones.

### Think About This
1. What is the first thing you look for on an unfamiliar diagram?
2. How can you tell from a diagram that a network is flat?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 37: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch09"
- `title`: "How It Comes Together"
- `subhead`: "Address, divide, watch"
- `lead`: "Every secure network does three things, and does them in order."

### Cards (label, heading, body)
1. `ADDRESS` | Know how packets travel | Layers, protocols, IP addressing, subnets and the path a packet takes.
2. `DIVIDE` | Separate by trust | Zones, a D M Z, segments, V L A Ns and controlled conduits between them.
3. `WATCH` | See what crosses | Sensors, proxies, firewalls and tunnels placed where traffic must pass.

### Video Script
Let me put the chapter in three words. Address: understand how a packet is built, addressed, and delivered, because you cannot reason about a network without that. Divide: break the network into zones by trust, with controlled paths between them, so that one failure does not become every failure. Watch: put sensors and control points where traffic must cross, so you can see what happens and stop what should not. Almost everything you will do in this module, whether subnetting, reading a capture, or reviewing a diagram, is one of those three verbs.

### Key Terms
- Defense in depth: layering separate protections so one failure is not fatal.

### Think About This
1. Which of the three verbs do you find hardest to apply to your own network?
2. Which would you do first on a new network?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 38: Into the Lab

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ch09"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Labs 3.1 and 3.2 put addresses and packets in your hands."
- `philo_body`: "You will work number systems and subnets, document your own networks, then capture and analyze traffic with Wireshark."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 9
- `DISCORD` | Post in #module-3-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 3.1 you will convert between number systems, analyze a flat network, subnet it, check your work, and document the networks on your own machines. In Lab 3.2 you will install Wireshark on your host operating system, learn capture and display filters, and analyze training capture files for security findings. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. The reading is chapter nine of the textbook. If you get stuck, post in the module three help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which part of this chapter do you most want to see working in a capture?
2. What will you check first if your capture shows nothing?

**Source:** https://www.wireshark.org/docs/
