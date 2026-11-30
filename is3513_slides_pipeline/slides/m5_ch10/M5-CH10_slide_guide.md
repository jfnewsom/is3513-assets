# M5-CH10 Slide Guide: Infrastructure Security

**Deck ID:** M5-CH10
**Title:** Module 5 • Chapter 10: Infrastructure Security
**Source structure:** Approved outline (40 slides, one video, merged); content from the 2022 CH10 deck
**Target length:** about 28 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch10`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Source URLs are unverified from the build container and need a check before release.

---


## Slide 1: Infrastructure Security

**Layout:** title
**Image:** none (this layout has no image slot)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 5 • Chapter 10: Infrastructure Security"

### Video Script
Welcome to Module 5. Up to now we have looked at individual protections and individual attacks. This chapter steps back and looks at the whole infrastructure those protections live in: the workstations and servers, the virtual machines, the switches and routers, the firewalls and monitoring devices, the cables and radio links between them, the removable media, and the cloud. For each piece we ask the same question. What does this device do, and how does it become a weakness? That question is the core of Lab 5.1, where you will deploy an infrastructure, scan it, and decide which findings matter most. Read this chapter as a map of where vulnerabilities hide.

### Key Terms
- None.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "What This Deck Covers"
- `subhead`: "A map of the infrastructure"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Devices, virtual systems, networks and cloud."
- `lead`: "Each piece has a job, and each piece has a way to fail."

### Bullets
- Endpoints, servers and storage.
- Virtual machines and containers.
- Network and security devices.
- Cabling, media and the cloud.

### Video Script
This deck moves through the infrastructure from the edge inward. We begin with the devices people use, workstations, servers, mobile devices, and storage. Then we cover virtualization, which changes where those systems actually run. Next come the network devices that connect everything, then the security devices that watch and filter the traffic. After that, the physical side: the cables, radio signals, and removable media that carry data. We finish with cloud computing and how it shifts responsibility. For each device, ask what it does and how it fails, because those are the two halves of a vulnerability assessment.

### Key Terms
- Infrastructure: the devices, networks and services an organization runs on.

### Think About This
1. Which device in your home network would an attacker reach first?
2. Why map the infrastructure before testing it?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 3: Workstations and Servers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Workstations and Servers"
- `subhead`: "The endpoints"
- `section_kicker`: "DEVICES"
- `card_heading`: "Workstations and servers hold work and data."
- `lead`: "Many threats start at a workstation."

### Bullets
- A workstation is the machine on the desk.
- Many threats to information start there.
- Servers host applications and data for everyone.
- Server operating systems are more robust.

### Video Script
A workstation is the machine on the desk, used every day for e-mail, documents, and the web. When it is connected to a network, it becomes an important part of the security picture, because many threats to information security start at a workstation. The good news is that a few simple steps protect against many of them. Servers are different. They host applications and data for many users at once. They come in many sizes, run operating systems ranging from Windows Server to UNIX to mainframe systems, and tend to be more robust than workstation systems. Because a server serves many people, one weakness on it can affect all of them.

### Key Terms
- Workstation: a user's desktop computer.
- Server: a computer that hosts applications and data for many users.

### Think About This
1. Why does one server weakness affect more people than one workstation weakness?
2. What simple steps protect a workstation?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 4: Mobile Devices

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Mobile Devices"
- `subhead`: "What is different"
- `section_kicker`: "DEVICES"
- `card_heading`: "Mobile devices join the network and leave it."
- `lead`: "They can open a major security gap."

### Bullets
- Laptops, tablets and phones join the network.
- Users may mix personal and corporate e-mail.
- Personal accounts may lack protection.
- Lost devices carry data away with them.

### Video Script
Mobile devices such as laptops, tablets, and phones are the latest devices to join the corporate network. They can create a major security gap. A user might read a corporate e-mail account and a personal one on the same device, and the personal side may have no antivirus protection at all. Mobile devices also leave the building. They are carried through airports and left in cars, so the data on them travels with them, and a lost device is a lost copy of that data. Treat a mobile device as part of the infrastructure, with its own configuration, patching, and encryption, not as a personal accessory.

### Key Terms
- Mobile device: a portable computing device such as a laptop, tablet or phone.

### Think About This
1. What data is on your phone that your employer would care about?
2. Why does mixing personal and work accounts raise risk?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 5: Common Device Concerns

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Common Device Concerns"
- `subhead`: "Defaults and exposure"
- `section_kicker`: "DEVICES"
- `card_heading`: "Default accounts and passwords are well known."
- `lead`: "Changing them is the first step with any device."

### Bullets
- More interactive devices means a new threat source.
- Default credentials are known to attackers.
- Change default credentials first.
- Keep patching and configuration current.

### Video Script
As more and more interactive devices are designed, a new source of threats appears. Printers, cameras, and other connected devices often ship with default accounts and passwords, and those defaults are well known in the hacker community. The first step in securing any such device is to change the default credentials. After that, apply updates, close services you do not use, and keep track of what is connected. These devices are easy to forget because nobody sits in front of them. That is exactly why they are a favorite target, and why a scan that finds a forgotten device with a default password is one of the most common findings.

### Key Terms
- Default credentials: the factory-set username and password of a device.

### Think About This
1. Which devices in a building are easy to forget?
2. Why do attackers try default credentials first?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 6: Network-Attached and Removable Storage

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Network-Attached and Removable Storage"
- `subhead`: "Where data lands"
- `section_kicker`: "DEVICES"
- `card_heading`: "Storage is a target because data lands there."
- `lead`: "Both network and removable storage need controls."

### Bullets
- NAS manages storage across the network.
- Affordable devices now reach terabytes.
- A NAS is a network device and can be attacked.
- Removable storage crosses the boundary.

### Video Script
Network-attached storage, or N A S, manages data storage across the network. Inexpensive drives, fast networks, and simple server software have made N A S devices in the terabyte range affordable even for home users. As a network device, it is susceptible to attacks, so it needs the same patching and access control as a server. Removable storage is a different problem. It can move data outside the controlled environment, and it can bring unprotected or corrupted data back in. Scan removable devices when they connect, and write policies about copying data to them. Data is the thing attackers want, so storage is where it ends up.

### Key Terms
- NAS: network-attached storage, a device that provides storage over a network.

### Think About This
1. Why is a N A S a network device first and a storage device second?
2. What policy would you write for removable drives?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 7: Virtualization

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Virtualization"
- `subhead`: "What it buys you"
- `section_kicker`: "VIRTUALIZATION"
- `card_heading`: "Virtualization lets one machine run many systems."
- `lead`: "Software is separated from the hardware."

### Bullets
- Hosts multiple operating systems on one machine.
- The hardware is the host, the VMs are guests.
- Separation of software and hardware helps security.
- Common products include Hyper-V and VMware.

### Video Script
Virtualization lets a computer have more than one operating system present, and in many cases running at the same time. It is an abstraction of the operating system layer. The underlying hardware is the host machine, and the virtual machines running on it are the guest systems. A major advantage is the separation of software from hardware, which creates a barrier that can improve many system functions, including security. Common products include Hyper-V, VMware, VirtualBox, Parallels, and Xen. You are already using this idea. The lab environment in this course runs as virtual machines, so you have seen what a guest system is.

### Key Terms
- Virtualization: running multiple operating systems on one piece of hardware.
- Guest: a virtual machine running on a host.

### Think About This
1. What does separating software from hardware make easier?
2. Which virtualization product have you used?

**Source:** https://csrc.nist.gov/pubs/sp/800/125/final

---

## Slide 8: Hypervisors

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Hypervisors"
- `subhead`: "The layer under the guests"
- `section_kicker`: "VIRTUALIZATION"
- `card_heading`: "The hypervisor manages every virtual machine."
- `lead`: "It acts as the traffic cop for memory and I/O."

### Bullets
- A low-level program that runs many systems at once.
- Type 1 runs directly on the hardware.
- Type 2 runs on top of a host operating system.
- Type 2 suits desktops and small setups.

### Video Script
A hypervisor is the low-level program that makes virtualization possible, allowing multiple operating systems to run concurrently on one host. It acts as the traffic cop, controlling input and output and memory management. There are two types. A Type 1 hypervisor runs directly on the hardware. It is called native, bare-metal, or embedded, and it is designed for speed and efficiency because it does not work through another operating system. A Type 2 hypervisor runs on top of a host operating system, such as VirtualBox or VMware Workstation Player, and it suits a limited number of virtual machines on a desktop or small server. Because everything depends on the hypervisor, protecting it is critical.

### Key Terms
- Hypervisor: software that creates and manages virtual machines.
- Type 1: a hypervisor running directly on hardware.

### Think About This
1. Which type is your lab environment likely to use?
2. Why does compromising the hypervisor affect every guest?

**Source:** https://csrc.nist.gov/pubs/sp/800/125/final

---

## Slide 9: Containers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Containers"
- `subhead`: "Lighter than VMs"
- `section_kicker`: "VIRTUALIZATION"
- `card_heading`: "A container carries only what an app needs."
- `lead`: "Multiple containers share one operating system."

### Bullets
- Holds the parts of an OS the app needs.
- Containers share the host operating system.
- Each has separate memory, CPU and storage.
- The whole runtime travels together.

### Video Script
Application cells, usually called containers, hold the portions of an operating system that an application needs, separate from the kernel. Several containers can share one operating system while keeping separate memory, processor, and storage. A container packages an entire runtime environment, so the application platform and its dependencies move together as one unit. That makes containers lighter and faster to start than full virtual machines. The tradeoff is that containers share the host kernel, so isolation is not as deep as between full virtual machines. When you see containers in an infrastructure diagram, remember that the host and the images they are built from need patching too.

### Key Terms
- Container: a packaged runtime environment that shares the host operating system.

### Think About This
1. What does a container share, and what does it keep separate?
2. Why must container images be kept up to date?

**Source:** https://csrc.nist.gov/pubs/sp/800/125/final

---

## Slide 10: VM Sprawl and VM Escape

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "VM Sprawl and VM Escape"
- `subhead`: "Two virtualization risks"
- `section_kicker`: "VIRTUALIZATION"
- `card_heading`: "Easy to create means easy to lose track of."
- `lead`: "Sprawl and escape are the two classic risks."

### Bullets
- Sprawl: uncontrolled spread of many similar VMs.
- It is a symptom of disorganized structure.
- Escape: an attacker leaves one VM for the host.
- The attacker may resurface in another VM.

### Video Script
Two risks are worth knowing by name. VM sprawl is the uncontrolled spread of virtual machines caused by a lack of organizational structure. It is easy to create a virtual machine, so people create many and forget them, and a forgotten machine is an unpatched machine. Avoiding sprawl is done through policy. VM escape is the more dramatic risk. It happens when malware or an attacker escapes from one virtual machine to the underlying operating system and then resurfaces in a different virtual machine. Large virtual environments use specific modules to detect escape attempts and protect other modules. The lesson is that the isolation between guests is a control that can fail.

### Key Terms
- VM sprawl: uncontrolled growth in the number of virtual machines.
- VM escape: breaking out of a guest to reach the host or other guests.

### Think About This
1. How would a policy limit VM sprawl?
2. Why is VM escape more serious than compromising one guest?

**Source:** https://csrc.nist.gov/pubs/sp/800/125/final

---

## Slide 11: Snapshots and Patch Compatibility

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Snapshots and Patch Compatibility"
- `subhead`: "Operations risks"
- `section_kicker`: "VIRTUALIZATION"
- `card_heading`: "A snapshot saves a virtual machine at a moment."
- `lead`: "It is quick recovery, but patches still matter."

### Bullets
- A point-in-time saving of a VM's state.
- Roll back after a change goes wrong.
- Faster than normal backup and recovery.
- Patches are still needed on every guest.

### Video Script
A snapshot is a point-in-time saving of the state of a virtual machine. You can use it to roll a system back, undo operations, or recover quickly from a complex change that went wrong. Snapshots act as a form of backup, and they are typically much faster than normal backup and recovery. You will use this in the lab: taking a snapshot before you try something risky is a good habit. One caution, though. Virtualization does not remove the need for patching. Patches are still needed and should be applied independent of virtualization status, and a machine restored from an old snapshot is an old, unpatched machine.

### Key Terms
- Snapshot: a saved point-in-time state of a virtual machine.

### Think About This
1. When would you take a snapshot before a change?
2. What is the risk of restoring an old snapshot?

**Source:** https://csrc.nist.gov/pubs/sp/800/125/final

---

## Slide 12: Elasticity and Security Control Testing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Elasticity and Security Control Testing"
- `subhead`: "Scale and checking"
- `section_kicker`: "VIRTUALIZATION"
- `card_heading`: "Systems scale, and controls must keep up."
- `lead`: "Test the controls inside the virtual environment too."

### Bullets
- Protect the host and hypervisor first.
- Avoid installing applications on the host.
- Elasticity: expand or contract with demand.
- Test every security control in the VM world.

### Video Script
In a virtual environment, protecting the host operating system and the hypervisor is critical for stability. A best practice is to install no applications on the host-level machine at all. Elasticity is the ability of a system to expand and contract as requirements change, which is one of the big benefits of virtualization. But when systems appear and disappear on demand, the controls have to appear with them. That is why security control testing matters. It is important to test the controls applied to a system to confirm they give the desired results, and it is essential to test them specifically inside the virtual environment, because their behavior may differ from physical systems.

### Key Terms
- Elasticity: the ability of a system to expand or contract as needed.

### Think About This
1. Why keep applications off the host machine?
2. How do you confirm a control actually works?

**Source:** https://csrc.nist.gov/pubs/sp/800/125/final

---

## Slide 13: Sandboxing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Sandboxing"
- `subhead`: "Safe places to run things"
- `section_kicker`: "VIRTUALIZATION"
- `card_heading`: "A sandbox isolates a system from its surroundings."
- `lead`: "Virtualization can sandbox an entire system."

### Bullets
- Quarantine or isolation from surroundings.
- Run suspicious code without risking the real system.
- Virtualization can sandbox a whole machine.
- Used for testing and malware analysis.

### Video Script
Sandboxing means quarantining or isolating a system from its surroundings. A sandbox is a safe place to run something you do not trust, so that whatever it does stays inside the box. Virtualization can be used as a form of sandboxing for an entire system, which is why analysts run suspicious files in virtual machines, and why your lab machines are separate from your real computer. The idea reaches beyond virtual machines. Browsers sandbox web pages, and some tools sandbox programs while they are analyzed. A sandbox is only as good as its isolation, so remember the VM escape risk we just covered.

### Key Terms
- Sandbox: an isolated environment used to run untrusted code safely.

### Think About This
1. What would you run in a sandbox first?
2. What would break the protection a sandbox provides?

**Source:** https://csrc.nist.gov/pubs/sp/800/125/final

---

## Slide 14: Network Interface Cards, Hubs, Bridges

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Network Interface Cards, Hubs, Bridges"
- `subhead`: "The basics"
- `section_kicker`: "NETWORK"
- `card_heading`: "Everything starts with the network interface card."
- `lead`: "Hubs and bridges are the early, weaker building blocks."

### Bullets
- A NIC is the physical link to the network.
- Each has a 48-bit MAC address that can be spoofed.
- A hub shares one domain and can be sniffed.
- A bridge splits a network by MAC address.

### Video Script
To connect a server or workstation to a network, you need a network interface card, or N I C, the physical connection between the computer and the network. Each port has a unique forty-eight bit code called a MAC address, and unfortunately, these addresses can be changed, or spoofed, rather easily. A hub connects devices in a star at the physical layer, but all connections share one collision domain, and it repeats traffic to everyone, which creates a security weakness through sniffing. A bridge works at the data link layer and filters by MAC address, splitting a network into two collision domains. Hubs are obsolete, and switches replaced both.

### Key Terms
- NIC: network interface card.
- MAC address: a 48-bit hardware address burned into a network interface.

### Think About This
1. Why does a hub make sniffing easy?
2. Why is a MAC address a weak form of identity?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 15: Switches

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Switches"
- `subhead`: "What they do and risks"
- `section_kicker`: "NETWORK"
- `card_heading`: "A switch is the basis of most wired networks."
- `lead`: "It filters traffic, but it can be attacked."

### Bullets
- Each port is its own collision domain.
- Port security limits which systems may connect.
- Switches ship with default passwords.
- ARP poisoning and MAC flooding are risks.

### Video Script
A switch forms the basis for connections in most Ethernet networks and has replaced hubs and bridges. Each port is its own collision domain, so performance improves, and an administrator can disable a port or limit which systems may send data to it, using MAC addresses. That is port security. Switches are also intelligent devices, which means they can be hijacked. They are commonly managed with S N M P and Telnet, both of which send passwords in cleartext, and they ship with default passwords. They are subject to electronic attacks such as A R P poisoning and MAC flooding. Loop protection matters too, and the spanning tree protocol exists to break loops.

### Key Terms
- Port security: controlling which systems may send traffic through a switch port.
- Spanning Tree Protocol: a protocol that prevents switching loops.

### Think About This
1. Why is Telnet a poor choice for managing a switch?
2. What does port security stop?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 16: Routers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Routers"
- `subhead`: "Forwarding and access lists"
- `section_kicker`: "NETWORK"
- `card_heading`: "Routers connect networks and steer packets."
- `lead`: "They form the backbone of the Internet."

### Bullets
- Operate at the network layer.
- Use tables and algorithms to pick a path.
- Access control lists decide what may enter.
- Access to a router must be limited.

### Video Script
A router connects different network segments, and it operates at the network layer. Routers form the backbone of the Internet, using algorithms and tables to decide where to send each packet. They also use access control lists to decide whether a packet is allowed to enter the network. Because a router controls how traffic moves, it must itself be protected. You need to limit who can reach its management functions and what they can change. A compromised router lets an attacker redirect traffic, which is how some of the man-in-the-middle attacks you studied in the last module begin. A small home router that combines routing and firewalling is the same idea at a smaller scale.

### Key Terms
- Router: a device that forwards packets between networks.
- ACL: access control list, a set of rules that permits or denies traffic.

### Think About This
1. Why would an attacker want to control a router?
2. What does an access control list decide?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 17: Wireless Devices and Modems

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Wireless Devices and Modems"
- `subhead`: "Access paths"
- `section_kicker`: "NETWORK"
- `card_heading`: "Wireless and modems are doors into the network."
- `lead`: "Radio carries data to anyone within range."

### Bullets
- Radio or infrared lets anyone in range listen.
- A wireless access point joins wireless to wired.
- DSL and cable modems stay always connected.
- A firewall belongs behind the modem.

### Video Script
Wireless devices bring additional security concerns. Radio waves carry the data, so anyone within range can reach the signal. The point of entry from a wireless device to a wired network is a wireless access point, which can support many devices at once. Modems are another path in. A DSL modem connects over telephone lines and a cable modem over cable television lines, and both are designed for a continuous connection. The modem simply converts the signal into a standard Ethernet signal, which means there is no security device between the Internet and the client. The common fix is a router acting as a hardware firewall installed between the modem and the clients.

### Key Terms
- Access point: a device that connects wireless clients to a wired network.

### Think About This
1. Why does a modem alone provide no security?
2. What controls limit who can join a wireless network?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 18: Telephony and VPN Concentrators

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Telephony and VPN Concentrators"
- `subhead`: "Voice and remote access"
- `section_kicker`: "NETWORK"
- `card_heading`: "Phone systems and VPNs are infrastructure too."
- `lead`: "Both connect the inside to the outside."

### Bullets
- A PBX extends the public phone network inward.
- Phone hackers can abuse it for free calls.
- A PBX can bridge to data networks.
- A VPN concentrator ends encrypted tunnels.

### Video Script
A private branch exchange, or P B X, is an extension of the public telephone network into a business. It can be compromised from the outside and used by phone hackers to make calls at the business's expense, and it may provide a path to outside data networks and the Internet, so it needs a firewall on those connections. A V P N concentrator is a different kind of device. A virtual private network provides a secure channel between users across a public network, and the most common implementation uses I P sec to encrypt the traffic. Concentrators act as endpoints for protocols such as VPN and S S L, and specialized hardware can provide hardware-based encryption efficiently.

### Key Terms
- PBX: private branch exchange, a business telephone system.
- VPN: virtual private network, an encrypted channel across a public network.

### Think About This
1. Why does a phone system belong in a security review?
2. What does a V P N concentrator do for remote users?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 19: Reading an Infrastructure Diagram

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Reading an Infrastructure Diagram"
- `subhead`: "What to look for"
- `section_kicker`: "ASSESSMENT"
- `card_heading`: "A diagram shows where traffic can go."
- `lead`: "Look for boundaries, entry points and single points of failure."

### Bullets
- Find the boundary between inside and outside.
- Locate every entry point to the network.
- Note which devices sit between zones.
- Look for single points of failure.

### Video Script
Now put the pieces together. When you read an infrastructure diagram, you are looking at where traffic can go and what stands in the way. Find the boundary between the inside and the outside. Locate every entry point, including the ones people forget, such as a modem, a wireless access point, or a V P N. Note which devices sit between zones, because those are where the rules are enforced. Then look for single points of failure, the one device whose loss or compromise stops everything. A diagram is the attacker's map and the defender's map at the same time, and the person who understands it first has the advantage.

### Key Terms
- Entry point: any place where traffic can cross into a network.
- Single point of failure: a component whose loss stops a service.

### Think About This
1. What entry points would you look for first?
2. Why is a diagram useful to an attacker?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 20: Where Vulnerabilities Hide

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Where Vulnerabilities Hide"
- `subhead`: "Links to Lab 5.1"
- `section_kicker`: "ASSESSMENT"
- `card_heading`: "Weaknesses hide in what is forgotten or misset."
- `lead`: "Each device type has its usual weak spots."

### Bullets
- Default passwords and unneeded services.
- Unpatched hosts, guests and images.
- Management protocols that send cleartext.
- Forgotten devices and overlooked entry points.

### Video Script
Every device in this chapter has its own usual weak spots, and they repeat. Default passwords. Services nobody needs but nobody turned off. Unpatched hosts, unpatched guests, and old images. Management protocols that send passwords in cleartext. Forgotten devices and overlooked entry points. A vulnerability assessment is the process of finding these systematically instead of by luck. In Lab 5.1, you will deploy an infrastructure, scan it, and look at what the scanners report. Keep this list in mind as you read the results, because many of the findings will be one of these patterns wearing a different name.

### Key Terms
- Vulnerability assessment: the process of finding and ranking weaknesses in a system.

### Think About This
1. Which weak spot on this list is the easiest for a scanner to find?
2. Which is hardest?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 21: Firewalls

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Firewalls"
- `subhead`: "The idea"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "A firewall allows or denies traffic by policy."
- `lead`: "The heart of a firewall is its set of rules."

### Bullets
- Hardware, software or both.
- Enforces a policy across its connections.
- Policy follows the principle of least access.
- Know your network before writing rules.

### Video Script
A firewall is a network device, hardware, software, or a combination, that enforces a security policy across its connections by allowing or denying traffic into or out of the network. The heart of a firewall is the set of policies it enforces, and a key principle for those policies is least access: allow only what is needed. The ideal firewall policy is one the end user never sees and one that never lets a single unauthorized packet in. To write a good policy, you first need a complete understanding of your network resources and how they are used. A firewall without that understanding is only a box with guesses written on it.

### Key Terms
- Firewall: a device or software that allows or denies traffic according to rules.
- Least access: allowing only the access that is needed.

### Think About This
1. What does least access mean for a firewall rule?
2. Why must you understand the network before writing rules?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 22: How Firewalls Work

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "How Firewalls Work"
- `subhead`: "Rules and state"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "Firewalls enforce policy several ways."
- `lead`: "Access control lists are the cornerstone."

### Bullets
- Network address translation.
- Basic and stateful packet filtering.
- Access control lists.
- Application layer proxies.

### Video Script
Firewalls enforce the established policies through several mechanisms: network address translation, basic packet filtering, stateful packet filtering, access control lists, and application layer proxies. Basic packet filtering looks at each packet by itself. Stateful filtering remembers the conversation, so it can tell whether a packet belongs to a connection that was started from inside. An application layer proxy goes further and understands the protocol itself. Access control lists are a cornerstone of firewall security, because they list what is permitted and what is denied. Firewalls can also act as traffic regulators. When you read firewall rules in a scan or audit, you are reading the policy the organization actually enforces.

### Key Terms
- Stateful filtering: packet filtering that tracks connection state.
- NAT: network address translation, rewriting addresses as traffic crosses a boundary.

### Think About This
1. How is stateful filtering different from basic filtering?
2. Why does an application proxy see more than a packet filter?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 23: Next-Generation Firewalls

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Next-Generation Firewalls"
- `subhead`: "What they add"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "Next-generation firewalls look deeper than ports."
- `lead`: "They manage traffic by content, not only address."

### Bullets
- Deep packet inspection.
- Add application-level inspection.
- Add intrusion prevention.
- Use intelligence from outside the firewall.

### Video Script
Next-generation firewalls go beyond inspecting ports and protocols. They add deep packet inspection, which looks at the content of traffic, and application-level inspection, so they can tell what application is really running rather than trusting the port number. They add intrusion prevention and can bring in intelligence from outside the firewall, such as lists of known bad sites. The result is that traffic can be managed based on content, not merely on site or U R L. This matters because attackers often hide inside allowed ports. A traditional firewall sees web traffic and passes it. A next-generation firewall can ask what that web traffic is actually carrying.

### Key Terms
- Deep packet inspection: examining the content of packets, not just headers.

### Think About This
1. Why can port numbers be misleading?
2. What does intrusion prevention add to a firewall?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 24: Web Application vs Network Firewalls

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch10"
- `title`: "Web Application vs Network Firewalls"
- `subhead`: "Different jobs"
- `left_kicker`: "WEB TRAFFIC"
- `left_heading`: "Web application firewall"
- `right_kicker`: "ALL PACKETS"
- `right_heading`: "Network firewall"

### Left bullets
- Applies a rule set to HTTP and HTTPS traffic.
- Filters SQL injection, malware and cross-site scripting.
- Can be software, an appliance or a filter.
- Shapes web traffic for an application.

### Right bullets
- Controls the flow of packets into and out of a network.
- Works from addresses, ports and connection state.
- Can be hardware or software.
- Protects the network boundary as a whole.

### Video Script
These two firewalls do different jobs. A web application firewall is any software, appliance, or filter that applies a rule set to H T T P and H T T P S traffic. It understands web requests, so it can filter out attacks such as S Q L injection and cross-site scripting that a simple packet filter would let straight through. A network firewall is a hardware or software package that controls the flow of packets into and out of a network, working from addresses, ports, and connection state. One protects an application. The other protects the boundary. Most organizations need both, because a request can be perfectly allowed by the network firewall and still be an attack on the application.

### Key Terms
- WAF: web application firewall.

### Think About This
1. Which firewall would stop a SQL injection attempt?
2. Why do organizations run both?

**Source:** https://owasp.org/www-community/Web_Application_Firewall

---

## Slide 25: IDS and Network Access Control

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "IDS and Network Access Control"
- `subhead`: "Seeing and admitting"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "Detect what gets in, and control who joins."
- `lead`: "Two ways to manage the people and traffic on the network."

### Bullets
- IDS detects, logs and responds to misuse.
- Network-based and host-based types.
- NAC manages endpoints as they connect.
- NAP checks host health, NAC enforces policy.

### Video Script
Intrusion detection systems are designed to detect, log, and respond to unauthorized network or host use, both in real time and after the fact. They come as network-based systems and host-based systems, and large networks often need dedicated hardware. Network access control is a different idea: managing endpoints case by case as they connect. Two competing approaches were Microsoft's Network Access Protection, which measures the health of a host when it connects, and Cisco's Network Admission Control, which enforces policies chosen by the administrator. Both of those products are nearing end of life, but the idea of checking a device before admitting it remains central to modern security.

### Key Terms
- IDS: intrusion detection system.
- NAC: network access control, checking and admitting devices as they connect.

### Think About This
1. What does an IDS do that a firewall does not?
2. Why check a device before it joins the network?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 26: Network Monitoring and Diagnostics

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Network Monitoring and Diagnostics"
- `subhead`: "Visibility"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "You cannot protect what you cannot see."
- `lead`: "A network operations center watches the whole network."

### Bullets
- A NOC lets operators observe the network.
- Devices self-report their status.
- Operators can change configurations remotely.
- SNMP supports monitoring and fault resolution.

### Video Script
A network operations center lets operators observe and interact with the network, using the self-reporting, and in some cases self-healing, nature of network devices to keep things running. Software lets them measure the actual performance of devices and change configuration and operation remotely. S N M P was developed for management, monitoring, and fault resolution across networks. This visibility is a security tool as well as an operations tool. A sudden change in traffic, a device that stops reporting, or a configuration that changed overnight are all signals. The caution is that the same management channel is a target, which is why the cleartext management protocols we saw on switches are such a concern.

### Key Terms
- NOC: network operations center.
- SNMP: Simple Network Management Protocol, used to monitor and manage devices.

### Think About This
1. What would an unexplained traffic spike tell you?
2. Why is the management channel itself a target?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 27: Load Balancers and Proxies

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Load Balancers and Proxies"
- `subhead`: "Traffic handlers"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "Some devices share load or stand in the middle."
- `lead`: "Both shape traffic, and both can help security."

### Bullets
- Load balancers spread work over several systems.
- They add fault tolerance.
- Proxies filter undesirable traffic.
- A proxy can modify or answer requests itself.

### Video Script
A load balancer distributes the processing load over two or more systems. It improves resource utilization and throughput and adds fault tolerance, because if one system fails, the others pick up its work. That also helps against some denial of service attacks. A proxy server stands between users and the sites they visit. It can filter out undesirable traffic and prevent employees from reaching hostile websites. A proxy can be completely transparent, or it can modify the client's request before sending it on, or even serve the request without contacting the destination at all. There are several categories of proxies. Both device types sit in the traffic path, which is exactly why they are useful control points.

### Key Terms
- Load balancer: a device that distributes work across multiple systems.
- Proxy: a server that makes requests on behalf of a client.

### Think About This
1. How does a load balancer help availability?
2. What can a proxy block that a firewall may not?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 28: Web Gateways and Content Filters

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Web Gateways and Content Filters"
- `subhead`: "Filtering"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "Web gateways pair a proxy with filtering."
- `lead`: "They address the dangers unique to web traffic."

### Bullets
- Real-time malware protection.
- Content and productivity monitoring.
- Data protection and compliance.
- Filters block inappropriate or malicious content.

### Video Script
Some vendors combine proxy functions with content filtering to create a web security gateway, a product aimed at the threats and pitfalls unique to web-based traffic. Its capabilities include real-time malware protection, content monitoring, productivity monitoring, and data protection and compliance. An Internet content filter protects an organization from employees viewing inappropriate or illegal content, and from malicious activity such as browser hijacking attempts and cross-site scripting. Content filtering faces real challenges. Encrypted traffic is harder to inspect, and determined users look for ways around the filter. These tools reduce risk, but they are one layer, not a complete answer.

### Key Terms
- Web security gateway: a proxy combined with content filtering and malware protection.

### Think About This
1. What risks does web browsing add to an organization?
2. Why is encrypted traffic a challenge for filters?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 29: Data Loss Prevention

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Data Loss Prevention"
- `subhead`: "Stopping leaks"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "DLP watches for data leaving where it should not."
- `lead`: "It scans for patterns such as account numbers."

### Bullets
- Detects and prevents transfers of data.
- Scans packets for specific patterns.
- Can be tuned to account numbers or files.
- Encryption can hide data from the sensor.

### Video Script
Data loss prevention, or D L P, is technology that detects and prevents transfers of data across an enterprise. It can scan for specific data patterns and be tuned to detect account numbers, secrets, specific markers, or particular files. The primary challenge is where to place the sensor. A D L P sensor has to be able to see the data, so if the channel is encrypted, the technology can be thwarted. That is a good example of a control and a protection pulling against each other. Encryption protects data from outsiders, but it can also blind the tools that watch for insiders leaking it. Planning where the data is visible is part of the design.

### Key Terms
- DLP: data loss prevention, technology that detects and blocks unauthorized data transfers.

### Think About This
1. What kinds of data would your school want a D L P to catch?
2. Why can encryption defeat a D L P sensor?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 30: Unified Threat Management

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Unified Threat Management"
- `subhead`: "Combined appliances"
- `section_kicker`: "SECURITY DEVICES"
- `card_heading`: "One appliance can do many security jobs."
- `lead`: "It simplifies operations under one package."

### Bullets
- All-in-one security appliances.
- Commonly firewall, IDS and IPS, and antivirus.
- May add VPN, antispam and content filtering.
- Simplifies security as a single task.

### Video Script
A unified threat management appliance, or U T M, is an all-in-one security device that combines multiple functions in the same hardware. Most commonly these are a firewall, intrusion detection and prevention, and antivirus, although they can also include V P N capabilities, antispam, malicious web traffic filtering, antispyware, content filtering, and traffic shaping. A U T M simplifies security by turning it into a single task under a common software package. URL filters block connections to prohibited sites, content inspection filters web requests, and the appliance can be tuned to detect malware. The tradeoff is concentration. One appliance doing everything is convenient, and it is also one place where a failure affects everything.

### Key Terms
- UTM: unified threat management, an all-in-one security appliance.

### Think About This
1. Who benefits most from a U T M, a small office or a large company?
2. What is the risk of putting everything in one box?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 31: Guided Media

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Guided Media"
- `subhead`: "Coax, twisted pair, fiber"
- `section_kicker`: "MEDIA"
- `card_heading`: "Guided media carry signals along a cable."
- `lead`: "Each type trades cost, bandwidth and exposure."

### Bullets
- Coax has high bandwidth and shielding.
- A vampire tap pierces a coax cable.
- Twisted pair is cheap and common, with RJ-45.
- Fiber has the most bandwidth but costs more.

### Video Script
Guided media are cables that carry a signal along a path. Coaxial cable has high bandwidth and shielding and is much less prone to interference, but it costs more to run. It carries a particular security risk, the vampire tap, which drills through the outer layer to reach the signal. Twisted pair is the standard today. Shielded twisted pair adds a foil shield, unshielded twisted pair relies on the twist, and both connect with an RJ-45 connector in categories from Cat three through Cat seven. Fiber uses laser light over thin glass and has the biggest bandwidth, but connections are difficult and expensive. Cable runs can be tapped, so physical access to cabling is a security issue.

### Key Terms
- Guided media: transmission media that carry a signal along a physical path.
- Vampire tap: a connection made by piercing a coaxial cable.

### Think About This
1. Which cable would you choose for a long, high-bandwidth link?
2. Why is physical access to cabling a security concern?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 32: Unguided Media

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Unguided Media"
- `subhead`: "Radio, microwave, infrared"
- `section_kicker`: "MEDIA"
- `card_heading`: "Unguided media travel through the air."
- `lead`: "Assume unauthorized users can reach the signal."

### Bullets
- Radio, infrared and microwave methods.
- The signal can reach many machines at once.
- Infrared is slow and cannot pass walls.
- Radio and microwave penetrate buildings.

### Video Script
Unguided media cover all transmission that is not guided by a wire or fiber. That includes radio frequency, infrared, and microwave methods. They have one thing in common: the signal travels to many machines at once, so you must assume that unauthorized users can reach it. Infrared is a band just beyond the red end of the visible spectrum. It is slow compared with other wireless technologies, and it cannot penetrate walls or solid objects, so it bounces off them. Radio and microwave waves are a common wireless method, with key features such as penetrating building structures and broadcast capability. Because anyone in range can listen, encryption and authentication become the real protection.

### Key Terms
- Unguided media: transmission through air or space, such as radio, microwave and infrared.

### Think About This
1. Why does broadcast make unguided media riskier?
2. What protects data on a wireless link?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 33: Removable Media

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Removable Media"
- `subhead`: "Magnetic, optical, electronic"
- `section_kicker`: "MEDIA"
- `card_heading`: "Removable media carry data and risk with them."
- `lead`: "Control what goes out and what comes back in."

### Bullets
- Magnetic: hard drives and tape.
- Optical: CD, DVD and Blu-ray.
- Electronic: USB sticks, SD cards and SSDs.
- Risks are lost data and introduced malware.

### Video Script
Removable media fall into three families. Magnetic media store data on magnetic particles. They include hard drives, which can be protected with full drive encryption using a key controlled through a trusted platform module, and tape, which is cheap bulk backup but a serious concern because backup tapes hold so much data. Optical media use a laser to read marks on a disc, from CDs and DVDs to Blu-ray discs that hold much more. Electronic media are static memory that keeps data without power, such as flash cards, memory sticks, and solid-state drives. Moving media creates two risks, loss of control over the data, and introducing a virus or worm when it is reattached to the network. Policy and effective software address both.

### Key Terms
- Full drive encryption: encrypting all data on a drive so a lost drive is unreadable.
- TPM: trusted platform module, hardware that protects encryption keys.

### Think About This
1. Which kind of media would you worry most about losing?
2. What policy would stop a virus arriving on a flash drive?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 34: Media and Physical Security Concerns

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Media and Physical Security Concerns"
- `subhead`: "Eavesdropping and theft"
- `section_kicker`: "MEDIA"
- `card_heading`: "Physical access can defeat software controls."
- `lead`: "Balance cost and risk when protecting equipment."

### Bullets
- Prevent unauthorized physical access to servers.
- Limit access to network connections.
- Sniffing reveals names, passwords and locations.
- Use a firewall or VPN for wireless entry.

### Video Script
The primary security concern for a system administrator has to be preventing physical access to a server by an unauthorized person. A close second is preventing unfettered access to a network connection. This is costly, but so is replacing a server that was stolen. A balanced approach is the most sensible. Information is a key to a successful attack. Usernames, passwords, and server locations can all be obtained by someone who can observe network traffic, which is sniffing. Limiting physical access is difficult, but it is essential. To keep unauthorized traffic from entering through a wireless access point, use a firewall with an authentication system or establish a V P N.

### Key Terms
- Physical security: protecting equipment and facilities from unauthorized access.

### Think About This
1. Which is easier to defend, a server or a network jack in a hallway?
2. How does physical access make software controls irrelevant?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 35: Cloud Computing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Cloud Computing"
- `subhead`: "Models in brief"
- `section_kicker`: "CLOUD"
- `card_heading`: "Cloud computing is a service over a network."
- `lead`: "Security is harder when a remote party holds the data."

### Bullets
- Computing, storage and applications over IP.
- Clouds can be internal or external.
- Private, public, hybrid and community models.
- Transparency to the end user.

### Video Script
Cloud computing is a common term for computer services provided over a network, including computing, storage, applications, and services delivered over the Internet Protocol. One characteristic is transparency to the end user. Security is a particular challenge when data and computation are handled by a remote party. There are four deployment models. A private cloud is reserved for one organization, more expensive but with less exposure. A public cloud is open for public use and separates users with security restrictions that are less deep by definition. A hybrid cloud combines private, public, and community elements. A community cloud is shared by organizations with a common interest. The model decides who controls what.

### Key Terms
- Cloud computing: services delivered over a network by a provider.
- Hybrid cloud: a mix of private, public and community clouds.

### Think About This
1. Which model would a hospital choose for patient records?
2. What changes about security when someone else holds your data?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 36: Hosted, Cloud and VDI

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Hosted, Cloud and VDI"
- `subhead`: "Where it runs"
- `section_kicker`: "CLOUD"
- `card_heading`: "Where a system runs decides who controls it."
- `lead`: "On-premises, hosted and cloud each trade control for convenience."

### Bullets
- On-premises: total control, local resources needed.
- Hosted: housed elsewhere in a shared setting.
- SaaS, PaaS and IaaS offer different layers.
- VDI keeps the desktop on a central server.

### Video Script
Where a system runs determines who controls it. On-premises systems reside within the local enterprise, which gives total control and generally high connectivity, but requires local resources and does not scale easily. Hosted services are housed somewhere else, commonly in a shared environment. Cloud services come in layers: Software as a Service delivers software from the cloud, Platform as a Service delivers a computing platform, and Infrastructure as a Service delivers a virtual platform so firms can contract for computing as needed. Virtual desktop infrastructure hosts the user's desktop on a central server, so the data stays on the server, edge requirements are lower, and there is nothing to compromise if a device is lost.

### Key Terms
- SaaS, PaaS, IaaS: software, platform and infrastructure delivered as a service.
- VDI: virtual desktop infrastructure.

### Think About This
1. Which layer gives the customer the most responsibility?
2. Why does VDI help when a laptop is lost?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 37: Security as a Service and CASB

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "Security as a Service and CASB"
- `subhead`: "Outsourced controls"
- `section_kicker`: "CLOUD"
- `card_heading`: "Security itself can be outsourced."
- `lead`: "A CASB enforces your policy in someone else's cloud."

### Bullets
- Security as a Service outsources security functions.
- Vendors may offer scale, cost or speed advantages.
- A CASB sits between customers and cloud providers.
- It enforces enterprise policy on cloud resources.

### Video Script
Security as a Service is the outsourcing of security functions to a vendor that has advantages in scale, cost, or speed. Different vendors specialize in different things, and depending on the architecture, needs, and scale, a third party can offer a compelling economic advantage for part of a security solution. A cloud access security broker, or C A S B, is an integrated suite of tools or services focused on cloud security. It acts as a policy enforcement point between cloud service providers and their customers, applying the enterprise's security policies as cloud resources are used. The key idea is that when your data lives in someone else's infrastructure, you still need a way to enforce your own rules.

### Key Terms
- CASB: cloud access security broker, a policy enforcement point for cloud use.
- MSSP: managed security service provider.

### Think About This
1. What risk comes with outsourcing a security function?
2. What does a C A S B enforce, and where?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 38: From Infrastructure to Findings

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch10"
- `title`: "From Infrastructure to Findings"
- `subhead`: "What a scan reports"
- `section_kicker`: "ASSESSMENT"
- `card_heading`: "A scan turns infrastructure into findings."
- `lead`: "Each finding points back to a device and a weakness."

### Bullets
- A scan finds hosts, services and versions.
- Findings name a weakness on a specific device.
- Scores help decide what to fix first.
- Context decides the real priority.

### Video Script
Here is how this chapter connects to what comes next. A vulnerability scan turns an infrastructure into a list of findings. It discovers hosts, the services they run, and the versions of that software, and it reports known weaknesses on specific devices. Each finding points back to a device and a weakness, which is why you spent this chapter learning what the devices are. A score helps decide what to fix first, but a score is not the whole story. Context, such as what the system does and what data it holds, decides the real priority. In Lab 5.1 you will see exactly this: scanning, scoring the top findings, and turning them into a prioritized picture of risk.

### Key Terms
- Finding: a reported weakness on a specific system.
- CVSS: Common Vulnerability Scoring System, a standard way to score severity.

### Think About This
1. Why is a high score not always the top priority?
2. What would you need to know about a server to judge its risk?

**Source:** https://www.first.org/cvss/

---

## Slide 39: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch10"
- `title`: "How It Comes Together"
- `subhead`: "Device, layer, control"
- `lead`: "For every piece of infrastructure, ask three questions in order."

### Cards (label, heading, body)
1. `DEVICE` | What is it | Name the device and the job it does in the network.
2. `LAYER` | Where does it sit | Find its place between users, data and the outside.
3. `CONTROL` | What protects it | Identify the control, and test whether it works.

### Video Script
Here is the chapter in three words. Device: what is this thing, and what job does it do? Layer: where does it sit, between which users, which data, and which outside networks? Control: what protects it, and have we actually tested that the protection works? A switch, a hypervisor, a firewall, a cloud service, a stack of backup tapes, each one fits that pattern. When a scan reports a finding, it is telling you that one of those three answers is wrong. The device is exposed, the layer is misplaced, or the control is missing or failing. Work through them in order and the finding usually explains itself.

### Key Terms
- Defense in depth: layering several controls so one failure is not fatal.

### Think About This
1. Pick a device and answer the three questions.
2. Which question is hardest to answer for a cloud service?

**Source:** https://csrc.nist.gov/pubs/sp/800/41/r1/final

---

## Slide 40: Into the Lab

**Layout:** support
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch10"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Lab 5.1 puts a whole infrastructure in front of you."
- `philo_body`: "Lab 5.1 has you deploy the LoneStar infrastructure, run network and application scans, score your top findings with CVSS, and build a risk matrix."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 10
- `DISCORD` | Post in #module-5-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 5.1 you will deploy the LoneStar infrastructure, run network and vulnerability scans, run application-specific scans, score your top findings with the Common Vulnerability Scoring System, and build a risk matrix to prioritize them. Everything in this chapter feeds that work. Knowing what each device does tells you what a finding means, and knowing where vulnerabilities hide tells you what to expect. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. The lab is longer than usual, so start early. The reading is chapter ten of the textbook. If you get stuck, post in the module five help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which finding do you expect to rank highest, and why?
2. What will you need to explain to someone who did not run the scan?

**Source:** https://www.first.org/cvss/

---
