# M4-CH16 Slide Guide: Tools and Testing

**Deck ID:** M4-CH16
**Title:** Module 4 • Chapter 16: Tools and Testing
**Source structure:** Approved outline (30 slides, one video, streamlined); content from the 2022 CH16 deck and the 6e table of contents
**Target length:** about 20 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch16`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Source URLs are unverified from the build container and need a check before release.

---


## Slide 1: Tools and Testing

**Layout:** title
**Image:** none (this layout has no image slot)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 4 • Chapter 16: Tools and Testing"

### Video Script
Welcome back to Module 4. The last deck covered how attackers operate. This one covers the other side of the same coin: the tools that security professionals use to look at a network, collect evidence, and test for weaknesses, and the testing methods and vulnerability types those tools reveal. Many of these tools are used by both defenders and attackers, which is why they appear in the same toolbox. As you go, notice that each tool answers a simple question, such as what route does this packet take, which ports are open, or what does this file contain. Learn the question each tool answers and you will remember the tool. Then we turn to how testing is organized, and what kinds of weaknesses it finds.

### Key Terms
- None.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "What This Deck Covers"
- `subhead`: "The tools, the tests, the findings"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Tools to see, collect, test, and what they find."
- `lead`: "Tools, then pen testing, then weaknesses."

### Bullets
- Reconnaissance, file, shell and packet tools.
- Forensic tools and tool suites.
- Penetration testing and vulnerability testing.
- Common weaknesses the tools discover.

### Video Script
This deck follows the chapter in order. We start with network reconnaissance and discovery tools, the ones that let you see a network. Then file manipulation tools, shell and script environments, and packet capture and replay tools. After that, forensic tools and the larger tool suites that bundle many tools together. The second half turns to method: penetration testing, then vulnerability testing and scanning, then auditing. We finish with the kinds of vulnerabilities these tools uncover, such as weak configurations, weak encryption, unsecure protocols, and poor patch management. For every tool, remember its question, and for every finding, remember its fix.

### Key Terms
- Reconnaissance: gathering information about a target before testing it.

### Think About This
1. Which tool in this list have you already used?
2. Why do defenders and attackers share the same tools?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 3: Seeing the Network

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Seeing the Network"
- `subhead`: "Route, name and address tools"
- `section_kicker`: "RECON TOOLS"
- `card_heading`: "You never notice a network until it breaks."
- `lead`: "These tools show where traffic goes and what it finds."

### Bullets
- Tracert and traceroute show the path to a target.
- Ping tests whether a host answers.
- Pathping adds statistics along the path.
- Ipconfig and ifconfig show a host's own settings.

### Video Script
A network is like most infrastructure: you never see or care about it until it is not working. A set of simple tools lets you look inside. The trace route tools, called tracert on Windows and traceroute on Linux, display the route a packet takes to a destination and count the hops, which shows where a packet may be getting stuck. Ping sends echo requests to see whether a host answers. Pathping, a Windows utility, adds statistics about each hop along the way. Ipconfig and ifconfig show a computer's own network settings, such as its addresses. Each of these answers one plain question, and together they are the first things you reach for when something is wrong.

### Key Terms
- Hop: one router a packet passes through on its way to a destination.

### Think About This
1. Which tool would you use to find where a connection stalls?
2. What does a host's own configuration tell an attacker?

**Source:** https://nmap.org/book/

---

## Slide 4: DNS and Port Discovery

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "DNS and Port Discovery"
- `subhead`: "Names and open doors"
- `section_kicker`: "RECON TOOLS"
- `card_heading`: "Two tools answer who is it, and what is open."
- `lead`: "Nslookup and dig query names. N map finds ports."

### Bullets
- Nslookup and dig examine a D N S query.
- N map discovers systems and open ports.
- N map has been a standard mapping tool since 1999.
- Hping crafts custom test packets.

### Video Script
To examine a D N S query for a specific name, use nslookup on Windows or dig on Linux. They show how a name resolves to an address. N map is a free, open source port scanner developed by Gordon Lyon, and it has been a standard network mapping utility for Windows and Linux since 1999. It discovers what systems are on a network and which ports are open, so it answers the question of what doors exist. Hping is a related tool that builds custom packets, which lets a tester probe how a firewall or host reacts to unusual traffic. Remember from the last deck that scanning is detectable, so using these tools on a network you do not own, without permission, is a problem.

### Key Terms
- Port scan: probing a host to find which ports are open.

### Think About This
1. What can a D N S lookup reveal about an organization?
2. Why is permission needed before scanning?

**Source:** https://nmap.org/book/

---

## Slide 5: Connections and Routes

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Connections and Routes"
- `subhead`: "Local state tools"
- `section_kicker`: "RECON TOOLS"
- `card_heading`: "Some tools look at the host, not the network."
- `lead`: "They show connections, addresses and routes."

### Bullets
- Netstat lists connections and listening ports.
- Arp shows the address-resolution cache.
- Route shows and edits the routing table.
- Netcat reads and writes network connections.

### Video Script
Some tools look at the local host to show what it is doing on the network. Netstat monitors network connections to and from a system, and it lists active connections and listening ports, which is how you spot a service that should not be there. Arp interfaces with the address resolution cache, the table that maps I P addresses to hardware addresses, so it helps you notice poisoning. Route works on Linux and Windows to show the current routing table, and it can also change it. Netcat is the Linux utility for reading from and writing to network connections over T C P or U D P, built for scripts and automation. Because it is so flexible, it is a favorite of both administrators and attackers.

### Key Terms
- Netcat: a utility for reading and writing data across network connections.

### Think About This
1. Which tool would reveal an unexpected listening service?
2. How could arp output show a poisoning attack?

**Source:** https://nmap.org/book/

---

## Slide 6: Reconnaissance Tools

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Reconnaissance Tools"
- `subhead`: "Gathering information"
- `section_kicker`: "RECON TOOLS"
- `card_heading`: "Recon tools collect what is publicly known."
- `lead`: "They map the target before anyone touches it."

### Bullets
- Curl transfers data to and from a server.
- theHarvester gathers public information.
- Dnsenum enumerates D N S records and subdomains.
- Sn1per automates a series of scans.

### Video Script
Reconnaissance tools collect information about a target. Curl transfers data to and from a server without user interaction, and it supports many protocols, which makes it a handy way to look at what a web server returns. theHarvester is a Python program that helps testers gather information during reconnaissance, showing what is publicly available about an organization on the web. Dnsenum is a script that enumerates D N S information, including subdomains, mail records, and addresses, and it can query public records about who owns a domain. Sn1per is an automated scanner that runs a series of scripts to enumerate servers, open ports, and vulnerabilities. Scanless runs port scans through a website so the scan appears to come from that site, which hides the tester.

### Key Terms
- Enumeration: listing the resources, names or services a target exposes.

### Think About This
1. What public information about your school could theHarvester find?
2. Why does a scan through a third-party site hide the tester?

**Source:** https://nmap.org/book/

---

## Slide 7: Scanners and Sandboxes

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Scanners and Sandboxes"
- `subhead`: "Finding weakness, studying malware"
- `section_kicker`: "RECON TOOLS"
- `card_heading`: "Two tools go deeper than a port scan."
- `lead`: "Nessus scans for weaknesses. Cuckoo studies malware."

### Bullets
- Nessus is a leading vulnerability scanner.
- It can use credentials and check patch levels.
- Cuckoo is a malware analysis sandbox.
- It runs a file safely and records what it does.

### Video Script
Two tools in this group go well beyond listing ports. Nessus is one of the leading vulnerability scanners. It comes in a free version with limits and in fully featured commercial versions, and it performs a wide range of tests, including using user credentials and checking patch levels. We will return to scanners in the testing section. Cuckoo is a sandbox for malware analysis. It lets you run a suspicious file in a controlled, isolated environment and observe what it does, such as which files it changes and which network connections it makes. It is open source and runs on Linux and Windows. One tool tells you what is wrong with a system you own, and the other tells you what a file you do not trust is trying to do.

### Key Terms
- Sandbox: an isolated environment used to run untrusted files safely.

### Think About This
1. Why run a suspicious file in a sandbox first?
2. What does a credentialed scan add for a tool like Nessus?

**Source:** https://www.tenable.com/products/nessus

---

## Slide 8: Files and Text

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Files and Text"
- `subhead`: "File manipulation tools"
- `section_kicker`: "FILE TOOLS"
- `card_heading`: "Almost everything in a computer is a file."
- `lead`: "A few small commands handle most of the work."

### Bullets
- Head and tail show the start or end of a file.
- Cat displays or combines files.
- Grep searches contents for a pattern.
- Chmod sets permissions. Logger writes to logs.

### Video Script
In computer systems, most information can be represented as a file, including directories and even whole storage systems. That is why a small set of file tools goes so far. Head returns the first lines of a file, and tail returns the last lines, which is how you read the newest entries in a log. Cat, short for concatenate, displays the contents of a file or combines several. Grep performs pattern-matching searches on file contents, and its name comes from a phrase meaning globally search for a regular expression and print the matching lines. Chmod changes the access permissions of a file. Logger adds your own entries to the system log. Together they let an analyst find one line in a mountain of text.

### Key Terms
- Regular expression: a pattern used to match text.
- Permissions: rules defining who can read, write or run a file.

### Think About This
1. Which tool would find every failed login in a log?
2. Why do file permissions matter for security?

**Source:** https://man7.org/linux/man-pages/

---

## Slide 9: Shells and Scripts

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Shells and Scripts"
- `subhead`: "Automation"
- `section_kicker`: "SHELL TOOLS"
- `card_heading`: "Scripts make a command repeatable."
- `lead`: "Shells combine tools, and scripts automate them."

### Bullets
- Shell scripts combine commands and redirect output.
- SSH provides a secure remote shell.
- PowerShell automates Windows administration.
- Python and OpenSSL add power and cryptography.

### Video Script
One of the more powerful aspects of Linux is the ability to write shell scripts. By combining commands and redirecting their input and output, you can do significant data manipulation. S S H, Secure Shell, is a cryptographically secured way to manage a system over an unsecured network, and it replaced plaintext tools like Telnet, so never use a plaintext protocol for remote administration. PowerShell is a Windows automation and configuration framework with a command line and a scripting language. Python is a full programming language widely used for scripting and data analysis. OpenSSL is a general-purpose cryptography library that handles keys, certificates, and secure connections. If you do something more than twice, a script should do it for you.

### Key Terms
- SSH: Secure Shell, an encrypted protocol for remote administration.
- Script: a file of commands that runs automatically.

### Think About This
1. Why did S S H replace Telnet?
2. What task would you automate first?

**Source:** https://www.openssh.org/manual.html

---

## Slide 10: Packet Capture and Replay

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Packet Capture and Replay"
- `subhead`: "Seeing the traffic"
- `section_kicker`: "PACKET TOOLS"
- `card_heading`: "Packets are how computers talk, so capture them."
- `lead`: "Capture, edit, and replay to test or diagnose."

### Bullets
- Computers exchange data as packets.
- Tcpdump captures and filters packets.
- Wireshark analyzes protocols graphically.
- Tcpreplay replays a captured file on a network.

### Video Script
Computers communicate by exchanging packets, so tools that capture, edit, and replay packet streams are very useful to a security professional, whether you are testing or diagnosing a problem. Tcpdump analyzes network packets from a live connection or a recorded file, and it can create files of captures, called P C A P files, and filter what it records. Wireshark is the gold standard for graphical analysis. With dissectors for virtually any protocol, it lets you examine individual packets, follow conversations, and carve out files. T shark is its command-line counterpart. Tcpreplay edits and replays captured traffic onto a network, originally designed to test security devices. You used Wireshark with capture files in Lab 3.2, so you have already seen what these tools show.

### Key Terms
- PCAP: a file containing captured network packets.

### Think About This
1. What can a packet capture show that a log cannot?
2. Why would you replay traffic on a test network?

**Source:** https://www.wireshark.org/docs/

---

## Slide 11: Forensic Tools

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Forensic Tools"
- `subhead`: "Collecting evidence"
- `section_kicker`: "FORENSICS"
- `card_heading`: "Forensics asks who did what, and when."
- `lead`: "It starts by copying evidence without changing it."

### Bullets
- Digital forensics determines who did what, when.
- Dd copies data bit by bit.
- Memdump captures the contents of memory.
- FTK Imager makes forensic disk images.

### Video Script
Digital forensics is the use of specific methods to determine who did what on a system at a specific time. Computers hold many artifacts that can answer that question, and there are tools to collect and analyze them. Dd is a Linux utility that converts and copies data, and because Linux treats nearly everything as a file, it can copy whole drives. Memdump copies the contents of system memory, where running programs and keys may live. WinHex is a hexadecimal editor that can read almost any file and perform hash verification. FTK Imager captures a forensic image of a drive, which is a bit-by-bit copy supported by hashes to show the copy matches the original. Autopsy is an open-source suite that performs most forensic functions. The hash is what makes the evidence trustworthy.

### Key Terms
- Forensic image: an exact bit-by-bit copy of a storage device.
- Hash: a fixed-length fingerprint of data used to show it is unchanged.

### Think About This
1. Why is a hash needed when copying evidence?
2. Why capture memory as well as the disk?

**Source:** https://csrc.nist.gov/pubs/sp/800/86/final

---

## Slide 12: Tool Suites

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Tool Suites"
- `subhead`: "Bundles of tools"
- `section_kicker`: "TOOL SUITES"
- `card_heading`: "Suites bundle tools under one roof."
- `lead`: "The same suites serve testers and adversaries."

### Bullets
- Metasploit exploits systems and injects payloads.
- Kali and Parrot OS preload many security tools.
- Security Onion supports monitoring and response.
- SET targets the people who use systems.

### Video Script
A variety of tool suites are used by security professionals, and the same tools in the hands of an adversary can be used maliciously. Metasploit is a widely used framework for exploiting systems and delivering payloads, and when a new vulnerability is discovered, exploits for it often appear there quickly. Kali is a Linux distribution preloaded with many penetration testing tools, and Parrot OS is a Debian-based distribution for penetration testing and incident response. Security Onion is a distribution built for monitoring, threat hunting, and log management, so it serves defenders. The Social-Engineering Toolkit targets the people who use systems, with tools to build phishing messages. A suite saves setup time, but it does not supply judgment.

### Key Terms
- Payload: the code an exploit delivers to a target.
- Distribution: a packaged version of an operating system with chosen software.

### Think About This
1. Which suite is built for defenders, and which for testers?
2. Why does a suite not replace skill?

**Source:** https://www.kali.org/docs/

---

## Slide 13: Attack and Testing Suites

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Attack and Testing Suites"
- `subhead`: "Commercial tools"
- `section_kicker`: "TOOL SUITES"
- `card_heading`: "Commercial suites automate and integrate testing."
- `lead`: "Cost buys automation and reporting."

### Bullets
- Cobalt Strike replicates advanced threats.
- Core Impact is an expensive commercial suite.
- Burp Suite handles web application testing.
- Burp includes an intercepting proxy.

### Video Script
Some suites are commercial. Cobalt Strike is a powerful application that can replicate advanced threats and support targeted attacks, extending the Armitage tool with advanced methods. Core Impact is an expensive commercial suite of penetration test tools with a wide spectrum of proven attack capabilities across an enterprise, and its price buys a high level of automation and integration. Burp Suite began as a port scanner with some extras and grew into a widely used web application testing tool, with an intercepting proxy, a scanner, and web content tools. It is commercial but reasonably priced and well liked. An intercepting proxy sits between your browser and a website so you can look at and change requests before they are sent.

### Key Terms
- Intercepting proxy: a proxy that lets a tester inspect and modify web requests.

### Think About This
1. Why would a team pay for a commercial suite?
2. What can a tester do with an intercepting proxy?

**Source:** https://portswigger.net/burp/documentation

---

## Slide 14: Penetration Testing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Penetration Testing"
- `subhead`: "Simulating an attacker"
- `section_kicker`: "PEN TESTING"
- `card_heading`: "A pen test simulates an attack, with permission."
- `lead`: "It tests whether an attacker can really get in."

### Bullets
- Simulates an attack from a malicious outsider.
- Often the most aggressive form of testing.
- Authorization is the first step.
- Exploits vulnerabilities to show how much access.

### Video Script
A penetration test, or pen test, simulates an attack from a malicious outsider, probing your network and systems for a way in. It is often the most aggressive form of security testing. Regardless of scope, the goal is the same: to find out whether an attacker can bypass your security and reach your systems. Unlike a vulnerability assessment, which usually just lists weaknesses, a pen test tries to exploit them to see how much access each one allows. The first step is always authorization, obtained in advance from the system owner. It defines what may be tested, when, and by what methods. Without that permission, the same activity is simply an attack.

### Key Terms
- Pen test: an authorized simulated attack used to evaluate security.
- Scope: the systems and methods a test is allowed to cover.

### Think About This
1. What belongs in an authorization document?
2. How does a pen test differ from a scan?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 15: Reconnaissance

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Reconnaissance"
- `subhead`: "The first phase"
- `section_kicker`: "PEN TESTING"
- `card_heading`: "Reconnaissance builds the picture before the test."
- `lead`: "Multiple methods give good coverage."

### Bullets
- First step of performing a penetration test.
- Goal: understand the system and its components.
- Several methods are used for coverage.
- Active and passive are the two broad kinds.

### Video Script
Reconnaissance is the first step in performing a penetration test, after authorization. The objective is to understand the system and its components, so the tester knows what to attack. In most cases multiple methods are used to get good coverage and to find the potential vulnerabilities that may be present. Two broad kinds exist. Active reconnaissance uses tools that interact with the network and systems, and those interactions can be observed. Passive reconnaissance uses tools that do not send anything to the network under investigation, such as reading public sources. A tester who skips reconnaissance wastes time and makes noise, and an attacker who does the same is easier to catch.

### Key Terms
- Active reconnaissance: gathering information by interacting with the target.
- Passive reconnaissance: gathering information without touching the target.

### Think About This
1. Which sources would you use for passive recon?
2. Why does active recon risk detection?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 16: Passive vs Active Tools

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch16"
- `title`: "Passive vs Active Tools"
- `subhead`: "Observe or interact"
- `left_kicker`: "QUIET"
- `left_heading`: "Passive tools"
- `right_kicker`: "NOISY"
- `right_heading`: "Active tools"

### Left bullets
- Do not interact with the target system.
- Cannot be detected by sending packets or altering traffic.
- Use public sources and recorded information.
- Give less detail, but leave no trace.

### Right bullets
- Interact with the target in a detectable way.
- A port scan with N map is an active act.
- May trigger alerts and be logged.
- Give more detail about live systems.

### Video Script
Tools are classified as passive or active. Passive tools do not interact with the target system in a way that could be detected. They do not send packets or alter traffic, and they rely on public sources and information already collected. They leave no trace, but they give less detail. Active tools interact with the target in a fashion where their use can be detected. Scanning a network with N map is an active act, and although a single scan might not be specifically flagged, it can show up in logs and alerts. Active tools give more detail about live systems. A tester chooses between them based on how much detail is needed and how much attention is acceptable.

### Key Terms
- Passive tool: a tool that gathers information without touching the target.

### Think About This
1. When would you accept the risk of being detected?
2. Which type would a patient attacker prefer first?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 17: Pivoting

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Pivoting"
- `subhead`: "Moving across the network"
- `section_kicker`: "PEN TESTING"
- `card_heading`: "Pivoting uses one machine to see the next."
- `lead`: "It reveals sections of the network that were hidden."

### Bullets
- The tester gains a presence on machine A.
- Then examines the network from machine A.
- Machine A can see sections hidden from outside.
- Pivoting is not easy, because it must traverse.

### Video Script
Pivoting is a key method used by a penetration tester or an attacker to move across a network. First, the attacker gains a presence on one machine, call it machine A. Then they examine the network again, this time from machine A, using its address and its view of the network. That reveals sections of the network that were invisible from the outside, and it can expose systems that trust machine A. Pivoting is not easy, because the attacker has to traverse a network that was designed to separate things. It is also the reason that segmentation and internal monitoring matter. A foothold on a minor machine can become a route to the important ones.

### Key Terms
- Pivoting: using a compromised system as a stepping stone to reach others.

### Think About This
1. Why does segmentation limit pivoting?
2. What would you monitor to notice a pivot?

**Source:** https://attack.mitre.org/tactics/TA0008/

---

## Slide 18: Exploitation, Persistence, Escalation

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Exploitation, Persistence, Escalation"
- `subhead`: "Getting in, staying, rising"
- `section_kicker`: "PEN TESTING"
- `card_heading`: "A tester exploits, persists and escalates."
- `lead`: "Each step shows how far a weakness can go."

### Bullets
- Initial exploitation shows the risk that is real.
- Testing stops short of destructive activity.
- Persistence keeps access, as APTs do.
- Escalation moves to root or higher privilege.

### Video Script
After reconnaissance comes initial exploitation. Exploiting a vulnerability demonstrates the level of risk that is actually present and shows the attack method is viable. During a penetration test, exploitation stops short of destructive activity. Persistence is a key element of advanced persistent threats, which put invisibility and lasting presence at the front. It can be achieved in many ways, from agents that beacon out to accounts or weaknesses left to allow reinfection. Escalation of privilege is movement to an account with root or higher-level privilege. Typically a normal account exploits a vulnerability in a process that runs with high privilege, and takes on that privilege. Once there, the attacker can change logs and build more persistent access.

### Key Terms
- Persistence: maintaining access to a compromised system over time.
- Escalation of privilege: gaining a higher level of access than initially obtained.

### Think About This
1. Why does a tester stop short of destruction?
2. How can a low-privilege account become root?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 19: Vulnerability Testing and Scanning

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Vulnerability Testing and Scanning"
- `subhead`: "Finding known weaknesses"
- `section_kicker`: "VULNERABILITY TESTING"
- `card_heading`: "Vulnerability testing looks for known weaknesses."
- `lead`: "Scanners find them, and people judge them."

### Bullets
- Scans for specific vulnerabilities and weaknesses.
- Left unguarded, they can result in loss.
- Scanners help administrators discover them.
- Administrators judge severity and business effect.

### Video Script
Vulnerability tests scan for specific vulnerabilities or weaknesses that, if left unguarded, can result in loss. The results are analyzed to see how the security controls respond and whether management is notified, which says something about the adequacy of the controls. Vulnerability scanners are designed to help administrators discover and address vulnerabilities, but the scanner only produces a list. Administrators must analyze each discovered vulnerability, decide how severe it is, how to address it, and whether a business process will be affected by the fix. Most organizations treat scanning as an ongoing process, because new vulnerabilities are announced constantly. A scan from last month says nothing about this week.

### Key Terms
- Vulnerability scanner: a tool that checks systems for known weaknesses.

### Think About This
1. Why does a scan result expire?
2. Who decides whether a fix is worth the business disruption?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 20: False Positives vs False Negatives

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch16"
- `title`: "False Positives vs False Negatives"
- `subhead`: "Two kinds of wrong"
- `left_kicker`: "REPORTED, NOT REAL"
- `left_heading`: "False positive"
- `right_kicker`: "REAL, NOT REPORTED"
- `right_heading`: "False negative"

### Left bullets
- The test reports a problem that is not there.
- Wastes time investigating a harmless finding.
- Too many erode trust in the scanner.
- A person must verify each important finding.

### Right bullets
- The test misses a problem that is really there.
- For example, a scan misses an open port.
- Creates false confidence that things are safe.
- Reduced by different tools and manual checks.

### Video Script
Any system that measures something to detect a condition can make errors, and a vulnerability scanner is no exception. A false positive is a result that reports a problem that is not actually there. It wastes time, and too many of them make people stop trusting the tool. A false negative is the opposite. You test something, it comes back negative, but in fact it was positive. For example, a port scan misses an open port. That is the more dangerous error, because it creates false confidence that things are safe. You reduce both by verifying important findings by hand, by using more than one tool, and by remembering that a clean report does not prove there is nothing wrong.

### Key Terms
- False positive: a reported problem that is not real.
- False negative: a real problem that was not reported.

### Think About This
1. Which error is more dangerous, and why?
2. How would you confirm a finding is real?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 21: Credentialed vs Non-Credentialed

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch16"
- `title`: "Credentialed vs Non-Credentialed"
- `subhead`: "Inside view or outside view"
- `left_kicker`: "OUTSIDER VIEW"
- `left_heading`: "Non-credentialed scan"
- `right_kicker`: "INSIDER VIEW"
- `right_heading`: "Credentialed scan"

### Left bullets
- Runs without logging in to the target.
- Shows what a true outsider on the network sees.
- Reports the state of exposed services.
- Can miss weaknesses visible only from inside.

### Right bullets
- Logs in with provided credentials.
- Sees patch levels, settings and local files.
- Gives a more complete and accurate list.
- Fewer false results, with more access needed.

### Video Script
Vulnerability scans can be run with or without credentials. A non-credentialed scan does not log in to the target. It gives you the view of a true outsider on the network, showing the state of exposed services and whether they might be vulnerable, and it can miss weaknesses that are visible only from the inside. A credentialed scan logs in with provided credentials, so it can see patch levels, system settings, and local files. It gives a more complete and accurate list, with fewer false results, but it requires more access. The two answer different questions. One asks what an outsider could find, and the other asks what is actually wrong. Many assessments run both. You may also meet the terms intrusive and non-intrusive, which describe whether a scan tries to exploit what it finds.

### Key Terms
- Credentialed scan: a scan performed with a valid login on the target.
- Intrusive scan: a scan that attempts to exploit what it finds.

### Think About This
1. Which scan would you run to see what an outsider sees?
2. Why does a credentialed scan produce fewer false results?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 22: CVE and CVSS

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "CVE and CVSS"
- `subhead`: "Naming and scoring"
- `section_kicker`: "VULNERABILITY TESTING"
- `card_heading`: "CVE names a weakness. CVSS scores its severity."
- `lead`: "Together they give everyone the same reference."

### Bullets
- CVE: a list of known vulnerabilities, each numbered.
- Each entry has an ID, description and references.
- CVSS scores severity from 0 to 10.
- Higher scores mean greater risk.

### Video Script
Two systems give the security community a common language. The Common Vulnerabilities and Exposures list, or C V E, is a list of known vulnerabilities in software. Each entry has an identification number, a description, and references, and the list is the basis for most vulnerability scanners. The Common Vulnerability Scoring System, or C V S S, scores how risky a vulnerability can be to a system, on a scale from zero to ten. As the score rises, so does the severity. A C V E tells you what the weakness is, and a C V S S score tells you how worried to be. One caution: a score describes the weakness in general, not your particular business. A high score on an unimportant system may matter less than a medium score on a critical one.

### Key Terms
- CVE: Common Vulnerabilities and Exposures, a catalog of numbered vulnerabilities.
- CVSS: Common Vulnerability Scoring System, a 0 to 10 severity score.

### Think About This
1. Why does a scanner need a shared list of vulnerabilities?
2. Why might a medium score outrank a high one?

**Source:** https://www.first.org/cvss/

---

## Slide 23: Black, White and Gray Box Testing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Black, White and Gray Box Testing"
- `subhead`: "How much the tester knows"
- `section_kicker`: "VULNERABILITY TESTING"
- `card_heading`: "Tests differ in how much the tester knows."
- `lead`: "Black box knows nothing, white box knows everything."

### Bullets
- Black box: no knowledge of internals.
- White box: detailed knowledge of structure.
- Gray box: some knowledge of the system.
- Gray box can be efficient and focused.

### Video Script
Systems can be tested with different levels of information given to the tester. In black box testing, the tester has no knowledge of the internal workings. They treat the system as a black box, putting in input and looking at the output, as an outside attacker would. White box testing is almost the opposite, sometimes called clear box testing. The tester has detailed knowledge of the internal structures and can test them for bugs and vulnerabilities. Gray box testing mixes the two. The testers typically have some knowledge of the software, network, or systems, which can make the test efficient and focused. Which you choose depends on what question you are trying to answer, and on how much time and access you have.

### Key Terms
- Black box testing: testing with no knowledge of internals.
- White box testing: testing with full knowledge of internals.

### Think About This
1. Which approach best imitates an outside attacker?
2. Why can gray box be the most efficient?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 24: Configuration Review, Logs and Auditing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Configuration Review, Logs and Auditing"
- `subhead`: "Checking what is set and recorded"
- `section_kicker`: "VULNERABILITY TESTING"
- `card_heading`: "Check settings, logs and audits."
- `lead`: "Misconfigurations and missed events are quiet weaknesses."

### Bullets
- Misconfigurations can bypass controls entirely.
- Verifying configuration is a key check.
- A well-configured log is a treasure trove.
- Audits cover access, rights, storage and rules.

### Video Script
Three more checks round out vulnerability testing. First, configuration review. System configurations play a significant role in security, and misconfigurations leave a system more vulnerable, sometimes bypassing controls completely, so verifying configuration is an important check. Second, log review. A properly configured log system can provide tremendous insight into what has happened on a system, but the key is proper configuration, so you capture the events you want without drowning in extra data. Third, auditing. In computer security, auditing assesses the security state against a standard. Routine audits cover user access, user rights, storage, retention, and firewall rules. These checks are less exciting than exploits, but they find many problems at low cost.

### Key Terms
- Configuration review: checking system settings against a standard.
- Audit: an assessment of security state against a standard.

### Think About This
1. Which setting on your own computer would you review first?
2. Why must logging be configured with care?

**Source:** https://csrc.nist.gov/pubs/sp/800/92/final

---

## Slide 25: Cloud, On-Premises and Zero Day

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Cloud, On-Premises and Zero Day"
- `subhead`: "Where and when"
- `section_kicker`: "VULNERABILITIES"
- `card_heading`: "Every system has weaknesses, wherever it runs."
- `lead`: "On-premises and cloud simply move the responsibility."

### Bullets
- Cloud is computing on someone else's computer.
- Both cloud and on-premises have vulnerabilities.
- A zero day is not yet addressed by a patch.
- Most vulnerabilities are unknown until found.

### Video Script
Vulnerabilities exist in all systems, so whether a system is on premises or in the cloud, it will always have potential vulnerabilities. Cloud computing has been described as computing on someone else's computer. What changes is who is responsible for finding and fixing which weaknesses, and the customer still owns the configuration of what they deploy. A zero day is a vulnerability that is newly discovered and not yet addressed by a patch. Most vulnerabilities exist in an unknown state until a researcher or developer finds them. If a discoverer does not share the finding, attackers may find it independently, and the defender has no patch to apply. Against zero days, layered defenses and monitoring matter more than scanning.

### Key Terms
- Zero day: a vulnerability with no available patch at the time it is exploited.

### Think About This
1. Why can a scan not find a zero day?
2. Who is responsible for configuration in a cloud service?

**Source:** https://owasp.org/www-project-top-ten/

---

## Slide 26: Weak Configurations

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Weak Configurations"
- `subhead`: "Settings that invite attack"
- `section_kicker`: "VULNERABILITIES"
- `card_heading`: "Weak settings are the most common weakness."
- `lead`: "Permissions, root accounts and defaults are the usual suspects."

### Bullets
- Open permissions give actors too much access.
- Unsecure root accounts are master keys left out.
- Default settings may not have been made secure.
- Open ports and services are extra doors.

### Video Script
Most systems have significant configuration options, and a weak configuration may not achieve the security objectives. Open permissions are a classic case. Permissions define what an actor may do to an object, they are tedious to manage as an enterprise grows, and loose ones give too much access. Unsecure root accounts are like leaving the master keys on the curb. Root accounts can do almost anything, so all of them should be monitored and every use verified. Default settings can be a risk unless they were designed with security in mind. Older systems had everything enabled by default, and some had hidden or blank administrator accounts. Open ports and unneeded services are extra doors, so disable what you do not use.

### Key Terms
- Default settings: the factory configuration of a system.
- Root account: an account with unrestricted access to a system.

### Think About This
1. Which defaults should you change on a new device?
2. Why should every root account use be verified?

**Source:** https://www.cisecurity.org/cis-benchmarks

---

## Slide 27: Weak Encryption, Protocols and Errors

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Weak Encryption, Protocols and Errors"
- `subhead`: "Protection that fails"
- `section_kicker`: "VULNERABILITIES"
- `card_heading`: "Weak crypto, plain protocols and bad errors."
- `lead`: "Each one quietly exposes data or behavior."

### Bullets
- Trusted algorithms survive years of scrutiny.
- Secret or proprietary algorithms fail to protect.
- HTTP is unsecure, so enforce HTTPS everywhere.
- Unhandled errors leak information or cause failure.

### Video Script
Three weaknesses involve protection that fails. Weak encryption: cryptographic algorithms become trusted only after years of scrutiny, so a new or secret algorithm is a gamble, and proprietary secret algorithms have never provided lasting protection. Unsecure protocols: HTTP is unsecure by nature, and adding T L S to make H T T P S is a simple change that should be enforced everywhere. The same logic applies to other plaintext protocols, which should be replaced with secure versions. Errors: every system will have errors, and the key is establishing error trapping and responses. How a system handles errors is everything, because unhandled errors are eventually handled at some level, and the handling may leak information to an attacker or crash the service.

### Key Terms
- Plaintext protocol: a protocol that sends data without encryption.

### Think About This
1. Why is a secret algorithm a poor choice?
2. What could an error message reveal to an attacker?

**Source:** https://csrc.nist.gov/projects/cryptographic-standards-and-guidelines

---

## Slide 28: Patch Management and Legacy Platforms

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch16"
- `title`: "Patch Management and Legacy Platforms"
- `subhead`: "Keeping up"
- `section_kicker`: "VULNERABILITIES"
- `card_heading`: "Unpatched systems are the open door."
- `lead`: "Firmware, operating system and applications all need patches."

### Bullets
- Vendors issue fixes as flaws are found.
- Attackers reverse engineer patches quickly.
- Firmware is software stored in hardware.
- Legacy platforms are no longer supported.

### Video Script
All systems need patches as errors and vulnerabilities are found and vendors release fixes. An important point is that once a supplier releases a patch, attackers can reverse engineer it to learn the flaw, so the window between a patch and its installation is a window of risk. Patch management has to cover firmware, which is software stored in hardware, with all the bugs and patch needs of software. It has to cover operating systems, which today can largely patch themselves, and applications, which often need more effort. Legacy platforms are systems that are no longer marketed or supported. Legacy systems are a special vulnerability because no patches will come, so they need to be isolated, protected, or replaced.

### Key Terms
- Patch management: tracking and applying software and firmware updates.
- Legacy platform: a system no longer supported by its vendor.

### Think About This
1. Why does publishing a patch also help attackers?
2. How would you protect a system that cannot be patched?

**Source:** https://csrc.nist.gov/pubs/sp/800/40/r4/final

---

## Slide 29: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch16"
- `title`: "How It Comes Together"
- `subhead`: "Discover, test, fix"
- `lead`: "Tools, tests and weaknesses fit one repeating cycle."

### Cards (label, heading, body)
1. `DISCOVER` | Find it | Recon and scanning tools reveal systems, services and likely weaknesses.
2. `TEST` | Prove it | Penetration and credentialed testing show which weaknesses are real.
3. `FIX` | Close it | Patch, reconfigure, replace or monitor, then discover again.

### Video Script
Here is the chapter in three words. Discover: recon tools and scanners reveal the systems, services, and likely weaknesses. Test: penetration testing and credentialed scans show which of those weaknesses are real and how far each one goes. Fix: patch, reconfigure, replace, or monitor, and then discover again, because the environment keeps changing. Every tool in this deck belongs in one of those three phases, and every vulnerability type belongs to a fix. Notice, too, that attackers use the same cycle against you, with the same tools. The difference is permission, documentation, and what happens after the finding. A tester writes it down so someone can fix it.

### Key Terms
- Remediation: fixing or reducing a discovered weakness.

### Think About This
1. Which phase would an attacker skip, and which could they not?
2. What makes a tester different from an attacker?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 30: Into the Lab

**Layout:** support
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch16"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Labs 4.1 and 4.2 are password cracking labs."
- `philo_body`: "Lab 4.1 covers Windows password cracking and Lab 4.2 covers Linux password cracking. This chapter supplies the testing process and vocabulary around them."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 16
- `DISCORD` | Post in #module-4-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 4.1 you will work on Windows password cracking, and in Lab 4.2 you will do the same for Linux. Each lab walks you through setting up a hash file, running attacks, and analyzing and documenting what you find. Be clear about what this chapter gives you. It does not teach those cracking tools by name. It gives you the testing process, the idea of authorization and scope, the difference between finding a weakness and proving it, and the habit of documenting findings so someone can fix them. That is the frame around the work you are about to do. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. The reading is chapter sixteen of the textbook. If you get stuck, post in the module four help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which findings from a password attack would you want documented?
2. How does authorization apply to a lab environment?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---
