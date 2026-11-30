# M4-CH15 Slide Guide: Types of Attacks and Malicious Software

**Deck ID:** M4-CH15
**Title:** Module 4 • Chapter 15: Types of Attacks and Malicious Software
**Source structure:** Approved outline (39 slides, one video, merged); content from the 2022 CH15 deck
**Target length:** about 24 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch15`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Source URLs are unverified from the build container and need a check before release.

---


## Slide 1: Types of Attacks and Malicious Software

**Layout:** title
**Image:** none (this layout has no image slot)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 4 • Chapter 15: Attacks and Malware"

### Video Script
Welcome to Module 4. For three modules you have been learning how things work and how to watch them. Now we look at how they are attacked. This chapter is a tour of the attacker's toolbox: malicious software that spreads and hides, attacks that knock a service offline, attacks that trick people, attacks that sit in the middle of a conversation, and attacks on passwords. Do not read it as a list to memorize. Read it as a set of patterns. Every attack here depends on some trust that was placed where it should not have been, and every defense is a way of removing that trust. In Labs 4.1 and 4.2 you will attack password hashes yourself, so the password sections are the ones to read twice.

### Key Terms
- None.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "What This Deck Covers"
- `subhead`: "The attacker's toolbox"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Malware, network attacks, people and passwords."
- `lead`: "A tour of attack patterns, and what defends against each."

### Bullets
- Malicious software and how it hides.
- Attacks that deny, deceive and intercept.
- Attacks on people, passwords and software.
- Auditing, which is how you catch them.

### Video Script
This deck moves through the chapter in order. We begin with why a system gets attacked and how to shrink the avenues of attack. Then comes malicious software, from viruses and worms to ransomware. After that, attacks on the network and its protocols: denial of service, sniffing, spoofing, and interception. Then attacks on people, including social engineering and phishing, followed by attacks on addresses, encryption, passwords, and software. We finish with advanced persistent threats and the role of auditing. As you go, ask the same two questions about every attack: what trust does it abuse, and what removes that trust?

### Key Terms
- Attack vector: the path an attacker uses to reach a target.

### Think About This
1. Which attack on this list have you heard about in the news?
2. Why group attacks by the trust they abuse?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 3: Avenues of Attack

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Avenues of Attack"
- `subhead`: "Where attackers get in"
- `section_kicker`: "FOUNDATIONS"
- `card_heading`: "Systems are attacked for one of two reasons."
- `lead`: "Either you were chosen, or you were convenient."

### Bullets
- Targeted: chosen for who or what you are.
- Opportunity: you had a known weakness.
- Targets are picked on motivation, not hardware.
- Opportunity attacks look for a specific flaw.

### Video Script
A computer system is attacked for one of two general reasons. It may be specifically targeted, chosen because of what the attacker wants, whether that is a political motive or some other personal reason, and in that case your hardware and software matter less than who you are. Or it may be a target of opportunity: it happens to run software with a vulnerability that a specific exploit can use. Attackers sweep the Internet looking for exactly that weakness. The distinction matters for defense. You cannot control whether someone decides to target you, but you can control whether you are an easy opportunity. Most compromises start with an opportunity, which is good news, because opportunities can be closed.

### Key Terms
- Target of opportunity: a system attacked because it has a known weakness.

### Think About This
1. Which kind of attack is easier to defend against, and why?
2. What makes an organization a likely targeted victim?

**Source:** https://attack.mitre.org/

---

## Slide 4: Minimizing Avenues of Attack

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Minimizing Avenues of Attack"
- `subhead`: "Shrinking exposure"
- `section_kicker`: "FOUNDATIONS"
- `card_heading`: "Fewer ways in means fewer ways to be attacked."
- `lead`: "Three simple steps remove most opportunity."

### Bullets
- Install all operating system and app patches.
- Limit the services running on each system.
- Limit public disclosure about your organization.
- Each step removes a way in.

### Video Script
You can reduce the avenues of attack with a few steps. First, make sure every patch for the operating system and the applications is installed, because a patch closes a hole that attackers already know about. Second, limit the services that run on the system. Every running service is a door, and a door you do not need is a risk with no benefit. Third, limit public disclosure of private information about your organization and its computing resources. What attackers can learn about you tells them what to try. None of these is exciting, and all of them work. A great deal of this chapter describes attacks that simply fail against a patched, minimal, quiet system.

### Key Terms
- Attack surface: the total set of ways an attacker could reach a system.

### Think About This
1. Which service on your own computer could you turn off today?
2. Why is information about your organization a security issue?

**Source:** https://attack.mitre.org/

---

## Slide 5: Malicious Code

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Malicious Code"
- `subhead`: "The family"
- `section_kicker`: "MALWARE"
- `card_heading`: "Malware is software built for a nefarious purpose."
- `lead`: "Many types, and the complex ones combine tricks."

### Bullets
- Viruses, worms, Trojans and logic bombs.
- Spyware and other hidden watchers.
- Patching closes the entry point for most of it.
- Complex malware mixes several techniques.

### Video Script
Malicious code, or malware, is software designed for some nefarious purpose. The family includes viruses, Trojan horses, logic bombs, spyware, and worms, and we will take them one at a time. Malware can also be quite complex in its construction. You will see terms such as multipartite, which attacks in more than one way, polymorphic, which changes its form, and metamorphic, which rewrites itself. One fact is worth remembering before we go on. Patching vulnerabilities closes the point of entry for most malware, so the most effective malware defense is often the least glamorous: keep the software up to date.

### Key Terms
- Malware: software designed for a malicious purpose.

### Think About This
1. Why do most malware infections depend on a vulnerability or a user action?
2. What is the single most effective general defense?

**Source:** https://attack.mitre.org/

---

## Slide 6: Viruses

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Viruses"
- `subhead`: "How they work"
- `section_kicker`: "MALWARE"
- `card_heading`: "A virus must attach itself to something else."
- `lead`: "It runs when the file it hides in runs."

### Bullets
- Replicates by attaching to executable code.
- Runs when the host program runs.
- Boot sector, program and macro types.
- Defend with antivirus and caution.

### Video Script
The best-known malware is the virus. A virus is a piece of malicious code that replicates by attaching itself to another piece of executable code. When that other code runs, the virus runs too, and it can infect other files and carry out whatever else it was built to do. Early types included the boot sector virus, which infects the part of a disk used to start the machine, and the program virus, which attaches to executable files. A macro virus uses the macro language inside documents, which is why unexpected attachments are dangerous. Defenses are to be cautious about running programs or opening documents, to run antivirus software, and to keep its signatures current.

### Key Terms
- Virus: malicious code that spreads by attaching itself to other code.
- Macro virus: a virus written in a document's macro language.

### Think About This
1. Why can a document carry a virus?
2. What does antivirus need to stay effective?

**Source:** https://attack.mitre.org/

---

## Slide 7: Worms

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Worms"
- `subhead`: "How they differ"
- `section_kicker`: "MALWARE"
- `card_heading`: "A worm spreads by itself."
- `lead`: "The key difference from a virus is independence."

### Bullets
- A worm copies itself after penetrating a system.
- It does not need to attach to a file.
- Virus code attaches. Worm code survives alone.
- Patching and firewalls limit its spread.

### Video Script
A worm is code that attempts to penetrate networks and computer systems, and once it succeeds, it creates a new copy of itself on the system it penetrated. That is the important distinction. A virus has to attach itself to something else. A worm can survive on its own. Because it does not depend on a user running an infected file, a worm can spread very quickly across a network. Protection depends on the type of worm. Avoid opening attachments you are not sure about. Secure systems and networks against penetration by installing patches, removing unused services, enforcing good password security, and using firewalls and intrusion detection. Be honest about the limits: very sophisticated attacks are almost impossible to avoid entirely.

### Key Terms
- Worm: self-replicating code that spreads without attaching to another file.

### Think About This
1. Why can a worm spread faster than a virus?
2. Which defense would limit a worm inside a network?

**Source:** https://attack.mitre.org/

---

## Slide 8: Polymorphic Malware

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Polymorphic Malware"
- `subhead`: "Changing shape"
- `section_kicker`: "MALWARE"
- `card_heading`: "Polymorphic malware changes to dodge detection."
- `lead`: "The function stays the same, but the signature does not."

### Bullets
- Code that changes on a regular basis.
- Changes mask the signature from detection.
- Each copy can look different to a scanner.
- Behavior-based detection helps against it.

### Video Script
One of the primary ways malware avoids sensors is polymorphic code, which is code that changes on a regular basis. These changes, or mutations, are designed not to affect what the code does but to mask any signature from detection. A polymorphic program can change its coding after each use, so every copy looks different from a detection point of view. This is a direct response to signature-based defenses. If a scanner looks for a fixed pattern, and the pattern keeps changing, the scanner misses it. That is why modern defenses also watch behavior, asking what a program does rather than only what it looks like. You may also see stealth and armored viruses, which hide from scanners or resist being reverse-engineered.

### Key Terms
- Polymorphic code: code that changes itself to avoid signature detection.

### Think About This
1. Why does polymorphism defeat a signature-only scanner?
2. What does a behavior-based tool look at instead?

**Source:** https://attack.mitre.org/

---

## Slide 9: Trojan Horses and RATs

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Trojan Horses and RATs"
- `subhead`: "Tricks and remote control"
- `section_kicker`: "MALWARE"
- `card_heading`: "A Trojan looks useful and hides something else."
- `lead`: "A remote-access Trojan hands over control."

### Bullets
- A Trojan appears to do one thing, hides another.
- It is standalone and must be installed by a user.
- A RAT gives covert access and surveillance.
- RATs beacon out to the attacker periodically.

### Video Script
A Trojan horse is software that appears to do one thing, and may even do it, but hides other functionality. It is a standalone program that has to be copied and installed by the user, which means someone chose to run it. Never run software if you are unsure of its origin, security, and integrity. A remote-access Trojan, or R A T, is a toolkit designed to provide covert surveillance or unauthorized access to a target system. It can act like a keylogger or a packet sniffer. R A Ts are common among more skilled threat actors because they provide a way back into a system, and a key function is a periodic beacon out to the attacker. That beacon is also something a defender can look for.

### Key Terms
- Trojan horse: software that hides malicious functionality behind a useful appearance.
- RAT: remote-access Trojan, used for covert control of a system.

### Think About This
1. How could you tell a network is carrying a R A T beacon?
2. Why must a user be tricked into installing a Trojan?

**Source:** https://attack.mitre.org/

---

## Slide 10: Rootkits and Backdoors

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Rootkits and Backdoors"
- `subhead`: "Hiding and persistence"
- `section_kicker`: "MALWARE"
- `card_heading`: "Rootkits hide. Backdoors keep the door open."
- `lead`: "Both exist to preserve access without being noticed."

### Bullets
- A rootkit modifies how the operating system works.
- It can load before the operating system.
- Backdoors were once a developer's safety net.
- Attackers install them to return later.

### Video Script
A rootkit is malware designed to modify the operation of the operating system to provide nonstandard functionality. It can do virtually anything the operating system does, and it is designed to avoid the operating system's own security functions and detection through subversion and evasion. Some load before the operating system does, and they can live in firmware or in loadable modules. A backdoor was originally a method developers built so they could always get into an application even if normal access broke. More commonly now it means a program an attacker installs after getting in, so they can continue to have unrestricted access even if the first way in is closed. Both exist to give an attacker lasting access, and both are hard to see.

### Key Terms
- Rootkit: malware that modifies the operating system to hide itself and provide access.
- Backdoor: a hidden way to access a system that bypasses normal controls.

### Think About This
1. Why can a rootkit hide from tools that run on the infected system?
2. How could an attacker use a backdoor after you patch the original hole?

**Source:** https://attack.mitre.org/

---

## Slide 11: Logic Bombs

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Logic Bombs"
- `subhead`: "Triggered code"
- `section_kicker`: "MALWARE"
- `card_heading`: "A logic bomb waits for its trigger."
- `lead`: "It is deliberately installed, often by someone trusted."

### Bullets
- Code that sits dormant until an event occurs.
- Generally installed by an authorized user.
- Difficult to detect before it fires.
- Separation of duties and backups limit harm.

### Video Script
A logic bomb is a piece of code that sits dormant for a period of time until some event invokes its malicious payload. It is deliberately installed, generally by an authorized user, and that is what makes it unusual: it is often an insider threat. Because it does nothing until triggered, it is difficult to detect. Logic bombs show why organizations need separation of duties, so no single person can deploy code unreviewed, and periodic review of all programs and services running on a system. They also reinforce the need for active, tested backups, because if one fires, the way to recover is to restore.

### Key Terms
- Logic bomb: dormant malicious code triggered by a specific event.
- Separation of duties: splitting a task so one person cannot complete it alone.

### Think About This
1. What kind of event might trigger a logic bomb?
2. Why is an insider a likely source?

**Source:** https://attack.mitre.org/

---

## Slide 12: Spyware and Adware

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Spyware and Adware"
- `subhead`: "Watching and nagging"
- `section_kicker`: "MALWARE"
- `card_heading`: "Spyware watches you. Adware advertises at you."
- `lead`: "One steals information, the other sells attention."

### Bullets
- Spyware records and reports user activity.
- It is typically installed without your knowledge.
- Keylogging captures what you type.
- Adware can be legitimate or unwanted.

### Video Script
Spyware is software that spies on users, recording and reporting on their activities. It is typically installed without the user's knowledge, and it can do a wide range of things, such as record keystrokes when you log in to a website, a behavior called keylogging, or monitor how you use specific software. Adware is software supported by advertising. It comes in different forms. Legitimate adware is where the user knows about the ads and agrees to them in return for free use of the software. Adware as malware presents unwanted ads. The line between them is consent. If the user did not agree, and the software acts against the user's interest, you should treat it as malware.

### Key Terms
- Spyware: software that secretly records and reports user activity.
- Keylogging: recording a user's keystrokes.

### Think About This
1. What is the difference between legitimate adware and malware?
2. What information could a keylogger capture?

**Source:** https://attack.mitre.org/

---

## Slide 13: Botnets

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Botnets"
- `subhead`: "Armies of machines"
- `section_kicker`: "MALWARE"
- `card_heading`: "A botnet is an army of compromised machines."
- `lead`: "Each infected machine becomes a zombie."

### Bullets
- Malware agents turn machines into zombies.
- The collection is called a botnet.
- Used for further attacks, spam and malware.
- Some have grown past a million nodes.

### Video Script
A botnet is a collection of machines that an attacker has taken over by installing malware agents on them. Each compromised machine is called a zombie, and the collection is the botnet. The malware is often seemingly benign to the user: the computer still works, and the owner does not know. The attacker uses the zombies to conduct other attacks, such as denial of service, and to spread spam and more malware. Botnets have grown to over a million nodes and sent tens of millions of spam messages a day. For you as a defender, this is why an unpatched home computer is not only its owner's problem. It can become a weapon aimed at someone else.

### Key Terms
- Botnet: a network of compromised machines controlled by an attacker.
- Zombie: a machine controlled by an attacker without its owner's knowledge.

### Think About This
1. Why would an attacker want a million machines instead of one?
2. How might you notice your own machine is part of a botnet?

**Source:** https://attack.mitre.org/

---

## Slide 14: Crypto-Malware and Ransomware

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Crypto-Malware and Ransomware"
- `subhead`: "Extortion"
- `section_kicker`: "MALWARE"
- `card_heading`: "Ransomware locks your data and demands payment."
- `lead`: "Encryption is turned against its owner."

### Bullets
- Crypto-malware encrypts files to deny their use.
- It acts as a denial of service.
- Ransomware demands payment for release.
- Payment is usually requested in untraceable form.

### Video Script
Crypto-malware is an early name for malware that encrypts files on a system and leaves them unusable, so it works as a denial of service. It is typically completely automated. When it is used to deny service, the only repair may be to rebuild the system, which can take a long time and in some cases is impractical, making the attack close to the physical destruction of assets. This is the technology behind ransomware, a form of malware that performs some action and then extracts ransom from the user. The most common form encrypts a key file or set of files, and the attacker releases it after being paid, typically in a way that is hard to trace. The best defense is tested, offline backups, because they give you a way to recover without paying.

### Key Terms
- Ransomware: malware that makes data unavailable until a ransom is paid.
- Crypto-malware: malware that encrypts files to deny their use.

### Think About This
1. Why are offline backups so important against ransomware?
2. What would you do first if you saw the ransom message?

**Source:** https://www.cisa.gov/stopransomware

---

## Slide 15: Malware Defenses

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Malware Defenses"
- `subhead`: "Layered defense"
- `section_kicker`: "MALWARE"
- `card_heading`: "Two habits stop most malware."
- `lead`: "Run antivirus, and keep everything updated."

### Bullets
- Use antivirus and keep its signatures current.
- Patch the operating system and applications.
- Track the software on every system.
- Back up so you can recover.

### Video Script
Malware can be defended against with a couple of simple steps. First, use an antivirus program. Most major-vendor suites are designed to catch most widespread forms of malware. Second, keep your software up to date, because many forms of malware reach their objectives by exploiting vulnerabilities in the operating system and applications. The challenge is practical: you have to know what software is on every system and keep track of every vendor update. Add to that careful behavior, such as not running software you are unsure of, and backups you have actually tested. No single layer is perfect, which is why several layers together work so much better than any one.

### Key Terms
- Defense in depth: layering several protections so one failure is not fatal.

### Think About This
1. Why does keeping an inventory of software help security?
2. Which layer would stop a worm, and which would stop a Trojan?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 16: Application-Level Attacks

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Application-Level Attacks"
- `subhead`: "Attacks on software"
- `section_kicker`: "APPLICATIONS"
- `card_heading`: "Attackers aim at the applications."
- `lead`: "That is where most of the valuable data lives."

### Bullets
- Attacks can occur at network, OS, app or user level.
- Most objectives live in the applications.
- Applications are large and complex.
- Users are slow to apply patches.

### Video Script
Application-level attacks can occur at the network level, the operating system level, the application level, or the user level, which is social engineering. Today's attacks are aimed primarily at applications, because that is where the objective of most attacks resides: the data. They take advantage of several facts about applications. Most are large programs, and large programs hide bugs. And end users are slow to apply patches, so known flaws stay open long after fixes exist. Attacks on computer systems fall into two broad categories. One is attacks on specific software, which exist because of an oversight in the code or testing, or a flaw. The other is attacks on a specific protocol or service, which use a feature in a way it was never intended.

### Key Terms
- Application-level attack: an attack that targets a software application.

### Think About This
1. Why are applications a better target than hardware?
2. What is the difference between a software flaw and a protocol weakness?

**Source:** https://owasp.org/www-community/attacks/

---

## Slide 17: Denial-of-Service

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Denial-of-Service"
- `subhead`: "The idea"
- `section_kicker`: "NETWORK"
- `card_heading`: "Denial of service stops legitimate use."
- `lead`: "The aim is to make a service unavailable."

### Bullets
- Prevents a system or service from functioning.
- Can exploit a flaw in an application or OS.
- Can abuse a feature of a protocol.
- A SYN flood abuses the three-way handshake.

### Video Script
A denial-of-service attack, or D o S, is designed to prevent a system or service from functioning normally. It may exploit a known vulnerability in a specific application or operating system, or it may attack features or weaknesses in specific protocols. The goal is to deny authorized users access to information, to the system, or to the network itself. The classic example is the SYN flood. Recall the T C P three-way handshake: one system sends a SYN, the other answers with SYN-ACK, and the first sends an ACK. In a SYN flood, the attacker sends a flood of faked connection requests and never completes the handshake. The target waits for responses that never come, and if requests arrive faster than they time out, its resources are exhausted.

### Key Terms
- Denial of service: an attack that makes a system or service unavailable.
- SYN flood: a D o S attack that floods a target with incomplete T C P handshakes.

### Think About This
1. Why does the half-open handshake consume resources?
2. Which availability goal does a D o S attack violate?

**Source:** https://owasp.org/www-community/attacks/

---

## Slide 18: DoS Types and Defenses

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "DoS Types and Defenses"
- `subhead`: "Variants and responses"
- `section_kicker`: "NETWORK"
- `card_heading`: "Variants differ, and so do the defenses."
- `lead`: "Some target a flaw, some target a protocol, some use volume."

### Bullets
- Ping of death: an oversize ping crashes old systems.
- DDoS uses many systems as attack agents.
- Smurf: a spoofed packet to a broadcast address.
- Patch, tune time-outs and spread the load.

### Video Script
There are several variants. The ping of death targets a specific application or operating system: the attacker sends an I C M P ping equal to or larger than sixty-four kilobytes, and certain older systems cannot handle that size and hang or crash. Remember the contrast. A SYN flood targets a protocol. The ping of death targets an implementation. A distributed denial of service, or D D o S, uses many systems combined into an attack network, so even simple web traffic can overwhelm a large site. A smurf attack sends a spoofed packet to a network's broadcast address, so every system on the network answers the victim. Defenses include applying patches, changing the T C P time-out so a SYN flood is harder, and distributing your workload across several systems. Stopping a D D o S means intercepting the attack messages or preventing the attack network from forming.

### Key Terms
- DDoS: distributed denial of service, using many attacking systems.
- Smurf attack: a D o S that uses spoofed packets sent to a broadcast address.

### Think About This
1. Why is a D D o S harder to stop than a single-source attack?
2. How does spreading a workload across systems help?

**Source:** https://owasp.org/www-community/attacks/

---

## Slide 19: Social Engineering

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Social Engineering"
- `subhead`: "People as the target"
- `section_kicker`: "PEOPLE"
- `card_heading`: "Social engineering attacks the person."
- `lead`: "It relies on lies and misrepresentation."

### Bullets
- Tricks an authorized user into giving access.
- Pretending to be a user and asking for a reset.
- Posing as a vendor who needs emergency access.
- Training and procedure are the defenses.

### Video Script
Social engineering relies on lies and misrepresentation, which an attacker uses to trick an authorized user into providing information or access that the attacker would not normally be entitled to. Examples include contacting a system administrator and pretending to be an authorized user to ask for a password reset, or posing as a representative of a vendor who needs temporary access to do emergency maintenance. It works because it targets the part of the system that is hardest to patch: people, who want to be helpful. Defenses are training, so people recognize the patterns, and procedures that do not depend on trust, such as always verifying identity through a separate channel before a reset.

### Key Terms
- Social engineering: manipulating people into revealing information or granting access.

### Think About This
1. How would you verify a caller who asks for a password reset?
2. Why is helpfulness an attack surface?

**Source:** https://attack.mitre.org/

---

## Slide 20: Sniffing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Sniffing"
- `subhead`: "Capturing traffic"
- `section_kicker`: "NETWORK"
- `card_heading`: "A sniffer reads traffic meant for others."
- `lead`: "The same tool helps administrators and attackers."

### Bullets
- Examines all traffic that passes its network card.
- May be software or a hardware device.
- Can filter by protocol, service or string.
- Encryption defeats the useful part of it.

### Video Script
Sniffing is when someone examines all of the network traffic that passes their network interface, whether or not it is addressed to them. A sniffer can be software or a hardware device. It can show all of the traffic, or it can target a specific protocol, service, or even a string of characters, and some can modify traffic in transit. Network administrators use sniffers to monitor and troubleshoot performance, and you will use one in Lab 3.2, so the tool is not the problem. The use is. An attacker with a sniffer on a shared network can read any traffic sent in the clear, including passwords. The defense is encryption, which leaves the sniffer with nothing readable.

### Key Terms
- Sniffer: a tool that captures and examines network traffic.

### Think About This
1. What traffic is exposed when it is sent in the clear?
2. How does the same tool serve both attackers and defenders?

**Source:** https://www.wireshark.org/docs/

---

## Slide 21: Spoofing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Spoofing"
- `subhead`: "Faking identity"
- `section_kicker`: "NETWORK"
- `card_heading`: "Spoofing fakes where data came from."
- `lead`: "The protocols were built on friendly assumptions."

### Bullets
- Data is made to look like it has a different source.
- E-mail spoofing forges the From address.
- IP spoofing puts a different address in a packet.
- Trusted relationships make it dangerous.

### Video Script
Spoofing is nothing more than making data look as if it came from a different source. It is possible in T C P I P because of the friendly assumptions behind the protocols, which assumed that anyone with access to the network layer would be a trusted, privileged user. E-mail spoofing is sending a message with a From address that differs from the real sender. A variation uses a look-alike domain so mail seems to come from the official site. I P address spoofing puts a different address in the source field of a packet. It becomes especially dangerous with trusted relationships, where two systems accept each other's authentication. An attacker who sends a packet that appears to come from the trusted system may get the target to perform a task without further checks.

### Key Terms
- Spoofing: making data appear to come from a different source.
- Trusted relationship: a setup where one system accepts another's authentication.

### Think About This
1. Why can anyone forge the From line of an e-mail?
2. How does a trusted relationship raise the risk of spoofing?

**Source:** https://owasp.org/www-community/attacks/

---

## Slide 22: MAC Spoofing and TCP/IP Hijacking

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "MAC Spoofing and TCP/IP Hijacking"
- `subhead`: "Link and session layers"
- `section_kicker`: "NETWORK"
- `card_heading`: "Attackers can fake addresses and steal sessions."
- `lead`: "One changes who you appear to be, the other takes over a conversation."

### Bullets
- MAC spoofing changes a hardware address.
- It can bypass checks based on MAC address.
- Hijacking takes over an existing session.
- Hijacking skips authentication entirely.

### Video Script
MAC spoofing is changing a MAC address to bypass security checks that rely on it. It can work when return packets are routed by I P address and can be correctly linked to the right MAC. Not all MAC spoofing is an attack. Small firewall routers often have a MAC clone function, so the device can copy a MAC and appear transparent to something like a cable modem. T C P I P hijacking, also called session hijacking, is taking control of an already existing session between a client and a server. The attacker does not have to defeat any authentication, because the user already did that. The attack can be disguised with a denial of service, and hijacks are generally used against web and Telnet sessions. Encryption and short session lifetimes are the defense.

### Key Terms
- Session hijacking: taking control of an established session.
- MAC address: the hardware address used on a local network.

### Think About This
1. Why does session hijacking not need the password?
2. Why is a MAC address a weak form of identity?

**Source:** https://owasp.org/www-community/attacks/

---

## Slide 23: Man-in-the-Middle

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Man-in-the-Middle"
- `subhead`: "Sitting in the path"
- `section_kicker`: "NETWORK"
- `card_heading`: "A man in the middle sits between two hosts."
- `lead`: "Both sides think they are talking to each other."

### Bullets
- The attacker places himself between two systems.
- Often done by compromising a router.
- Session hijacking can start the attack.
- Mutual authentication defeats it.

### Video Script
A man-in-the-middle attack happens when an attacker places themselves between two hosts that are communicating, so that traffic passes through the attacker. It is typically accomplished by compromising a router to change the path of the traffic. A common way to start it is session hijacking, when something like a cookie is stolen and the attacker impersonates the legitimate session. The term is also used for a more specific attack on encrypted traffic: the attacker intercepts a request for your friend's public key and sends their own in its place, so they can read and relay everything. Well-designed cryptographic products use techniques such as mutual authentication to avoid this, because each side proves who it is. That ties straight back to what we covered on certificates and keys.

### Key Terms
- Man-in-the-middle attack: an attack where the attacker intercepts and relays communication between two parties.

### Think About This
1. How does a stolen cookie help an attacker?
2. Which defense proves who is at the other end?

**Source:** https://owasp.org/www-community/attacks/

---

## Slide 24: Man-in-the-Browser and Replay

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Man-in-the-Browser and Replay"
- `subhead`: "Other interception"
- `section_kicker`: "NETWORK"
- `card_heading`: "Malware in the browser, or a replayed message."
- `lead`: "Two more ways to turn a legitimate session against you."

### Bullets
- Man-in-the-browser: a Trojan acts as a proxy.
- It changes browser behavior through extensions.
- Replay: capture a message, send it again later.
- Encryption and time stamps defeat replay.

### Video Script
The man-in-the-browser attack is a variant of the man-in-the-middle. A Trojan is first placed on the target machine, where it acts as a proxy, and it changes the behavior of the browser through helper objects or extensions. The attacker is then literally inside the user's session. A replay attack happens when an attacker captures part of a communication between two parties and retransmits it later. Replay attacks are associated with trying to get around authentication: if the attacker records a valid login exchange, they may be able to send it again. The best ways to prevent replay are encryption, cryptographic authentication, and time stamps, so that an old message is recognized as old and rejected.

### Key Terms
- Man-in-the-browser: a Trojan that changes browser behavior to intercept a session.
- Replay attack: retransmitting a captured message to gain access.

### Think About This
1. Why does a time stamp stop a replayed message?
2. Why is a compromised browser difficult to defend against?

**Source:** https://owasp.org/www-community/attacks/

---

## Slide 25: Transitive Access

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Transitive Access"
- `subhead`: "Borrowed trust"
- `section_kicker`: "NETWORK"
- `card_heading`: "Attackers go through the weaker friend."
- `lead`: "Trust relationships can be followed, in both directions."

### Bullets
- Attacks a system by violating machine trust.
- Strong servers may trust weak clients.
- Compromise the client, then reach the server.
- Trust should be minimal and reviewed.

### Video Script
Transitive access is a way of attacking a system by violating the trust relationship between machines. A simple example is a network where the servers are well protected and the clients are not, and the servers trust the clients. An attacker does not bother with the hardened server. They attack a client instead, and the trust the server places in that client gives them access to the server. The defense is to treat trust as something you grant carefully and review regularly. Ask of every trust relationship whether it is really needed, and remember that your security is only as strong as the weakest system your important systems trust.

### Key Terms
- Transitive access: reaching a system through another system that it trusts.

### Think About This
1. Which trust relationships in a company could be abused this way?
2. Why is the weakest trusted system the one that matters?

**Source:** https://attack.mitre.org/

---

## Slide 26: Spam, Spim, Phishing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Spam, Spim, Phishing"
- `subhead`: "Message abuse"
- `section_kicker`: "PEOPLE"
- `card_heading`: "Bulk messages are a delivery vehicle."
- `lead`: "Phishing is a message designed to trick."

### Bullets
- Spam is bulk unsolicited e-mail.
- Spim is spam sent over instant messaging.
- Spam can carry malware or a bad link.
- Phishing fakes a genuine message to get data.

### Video Script
Spam is bulk unsolicited e-mail. It is not always malicious, since some is just advertising, but it can also carry an attachment with malicious software or a link to a malicious website that tries to get personal information. A variation, spim, is spam delivered through an instant messaging application, with the same purpose of delivering malicious content or links. Phishing goes a step further. It is the use of fraudulent e-mails or instant messages that appear genuine but are designed to trick users. The goal is to get information the attacker can use, such as login credentials. A message that creates urgency, asks for credentials, or comes from an address that is slightly off deserves suspicion before it deserves a click.

### Key Terms
- Phishing: fraudulent messages designed to trick users into giving up information.

### Think About This
1. What signs would make you doubt an e-mail from your bank?
2. Why does urgency appear in so many phishing messages?

**Source:** https://www.cisa.gov/secure-our-world/recognize-and-report-phishing

---

## Slide 27: Spear Phishing, Vishing, Pharming

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Spear Phishing, Vishing, Pharming"
- `subhead`: "Targeted variants"
- `section_kicker`: "PEOPLE"
- `card_heading`: "The same trick, aimed more carefully."
- `lead`: "Targeting, voice and fake sites raise success rates."

### Bullets
- Spear phishing targets a specific group.
- Vishing uses voice calls and VoIP spoofing.
- Pharming sends users to a fake site.
- DNS poisoning or host changes enable pharming.

### Video Script
Spear phishing is phishing aimed at a specific group with something in common. Because the message is more plausible, the ratio of successful responses to messages sent usually goes up. Vishing is a variation that uses voice communication. It takes advantage of the trust people place in the telephone network, and attackers can spoof calls from legitimate entities using voice over I P. Their usual goal is information for identity theft. Pharming misdirects users to fake websites made to look official, using something like D N S poisoning or modification of a local hosts file. Once at the fake site, the user supplies personal information believing it is the real one. The common defense is to verify through a separate, trusted channel.

### Key Terms
- Spear phishing: phishing aimed at a specific group.
- Vishing: phishing by voice communication.
- Pharming: redirecting users to a fake website.

### Think About This
1. Why does targeting make a phishing message more convincing?
2. How can you verify a caller who says they are from your bank?

**Source:** https://www.cisa.gov/secure-our-world/recognize-and-report-phishing

---

## Slide 28: Scanning Attacks

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Scanning Attacks"
- `subhead`: "Finding doors"
- `section_kicker`: "NETWORK"
- `card_heading`: "Scans map the doors before the attack."
- `lead`: "Crafted packets reveal which ports are open."

### Bullets
- Scanners send crafted packets to test ports.
- An XMAS scan sets URG, PSH and FIN flags.
- A closed port answers with a reset.
- Advanced firewalls can detect these scans.

### Video Script
Scanning is how an attacker finds out which doors exist. Scanners send specially crafted packets to determine the status of T C P and U D P ports. An example is the XMAS scan, which sets the URG, PSH and FIN flags on a packet. If the port is closed, the target returns a reset, and if the port is open, there is typically no return. By watching the responses, the attacker learns which services are running. Advanced firewalls can detect these odd packets and alert people to the scanning, which is the point of the detection tools from the last chapter. You will use scanners yourself, in the defender's role, to find out what an attacker would see.

### Key Terms
- Port scan: probing a system to find which ports are open.

### Think About This
1. What does a reset response tell a scanner?
2. Why is detecting a scan useful even before an attack?

**Source:** https://nmap.org/book/

---

## Slide 29: Attacks on Encryption

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Attacks on Encryption"
- `subhead`: "Ties to Chapter 6"
- `section_kicker`: "CRYPTOGRAPHY"
- `card_heading`: "Attackers go after the weakest part."
- `lead`: "Often that is the implementation, not the algorithm."

### Bullets
- Cryptanalysis tries to break the method.
- An exhaustive search tries every possible key.
- Strength relates to the size of the keyspace.
- Real attacks often target the surroundings.

### Video Script
Encryption transforms plaintext into unreadable ciphertext using an algorithm and usually a key. Cryptanalysis is the process of attempting to break a cryptographic system, which is an attack on the specific method used. Some algorithms have particular keys that produce weak ciphertext. An exhaustive search of the keyspace will eventually decrypt a message, so strength is related to the sheer size of the keyspace, though you cannot simply compare key lengths between different algorithms and assume the same strength. But the most common attack is not on the math. It is on the mechanisms around it: the implementation, the key storage, the real-world setup. Go back to the applied cryptography chapter and notice how often the advice is about using it correctly.

### Key Terms
- Cryptanalysis: the study of breaking cryptographic systems.
- Keyspace: the set of all possible keys.

### Think About This
1. Why do attackers prefer to attack the implementation?
2. Why can you not compare key lengths across different algorithms?

**Source:** https://csrc.nist.gov/projects/cryptographic-standards-and-guidelines

---

## Slide 30: Address System Attacks

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Address System Attacks"
- `subhead`: "DNS and ARP poisoning"
- `section_kicker`: "NETWORK"
- `card_heading`: "Poison the address book and traffic goes astray."
- `lead`: "Caches that map names and addresses can be corrupted."

### Bullets
- DNS poisoning changes the answer to a lookup.
- It is a form of DNS spoofing.
- ARP poisoning corrupts the ARP table.
- It can place an attacker in the middle.

### Video Script
Addresses can be manipulated too. A cache can be poisoned, which sends incorrect information to the end user's application, redirects traffic, and changes system behavior. D N S poisoning occurs when network connections are changed, resulting in different D N S lookups. It can occur at any level, and it is a variant of a larger class called D N S spoofing, where an attacker changes a D N S record by any of many means. ARP poisoning is the local equivalent: the attacker sends messages that corrupt the ARP table, so packets are misrouted. That can inject the attacker into the middle of a conversation between two machines. There are also economic address attacks, such as domain hijacking, which changes the registration of a domain without the owner's permission.

### Key Terms
- DNS poisoning: corrupting a D N S cache so lookups return false answers.
- ARP poisoning: corrupting the ARP cache to misdirect local traffic.

### Think About This
1. What does a victim see when D N S is poisoned?
2. Why does ARP poisoning put an attacker in the middle?

**Source:** https://www.cisa.gov/news-events/news/understanding-denial-service-attacks

---

## Slide 31: Password Guessing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Password Guessing"
- `subhead`: "Online and offline"
- `section_kicker`: "PASSWORDS"
- `card_heading`: "Most password attacks exploit people, not math."
- `lead`: "A user ID and password is not a weak scheme by itself."

### Bullets
- Dictionary attacks try lists of common words.
- Brute force tries every combination.
- Online guesses hit a login prompt.
- Offline guesses attack a stolen hash file.

### Video Script
The most common form of authentication is the user I D and password. It is not inherently a poor mechanism, but it can be attacked in several ways, and attacks usually succeed because users do not follow good password practice. People pick simple passwords they can remember. A dictionary attack uses a list of words, sometimes with rules that substitute symbols for letters. In a brute-force attack, a program tries all possible character combinations. There are two levels: guessing at a login prompt, which is online, and stealing a password file and attacking the hashes on your own machine, which is offline and is far faster because nothing stops you. A hybrid attack combines dictionary and brute force. You will do the offline version yourself in Labs 4.1 and 4.2. Pay attention to what makes some hashes fall in seconds and others hold.

### Key Terms
- Dictionary attack: guessing passwords from a list of words.
- Brute-force attack: trying every possible combination.
- Hybrid attack: combining dictionary and brute-force methods.

### Think About This
1. Why is an offline attack faster than an online one?
2. What makes a password hold up against a dictionary attack?

**Source:** https://pages.nist.gov/800-63-3/sp800-63b.html

---

## Slide 32: Pass-the-Hash

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Pass-the-Hash"
- `subhead`: "Using the hash itself"
- `section_kicker`: "PASSWORDS"
- `card_heading`: "Sometimes the hash is as good as the password."
- `lead`: "The attacker never needs to know the password."

### Bullets
- Captures the hash used to authenticate.
- Injects the hash in place of the password.
- Targets the Windows authentication process.
- A highly technical attack.

### Video Script
Pass the hash is a technique where the attacker captures the hash used to authenticate a process, and then uses that hash directly by injecting it into a process in place of the password. It is a highly technical attack that targets the Windows authentication process. The attacker does not need to know the password at all. This is worth pausing on, because it changes how you think about password hashes. A hash is not only something to crack. If the system accepts the hash as proof of identity, then stealing the hash is as good as stealing the password. That is one reason to protect hash storage and to limit who can reach it, and it connects directly to what you will see about Windows password hashes in Lab 4.1.

### Key Terms
- Pass the hash: authenticating with a captured password hash instead of the password.

### Think About This
1. Why does stealing a hash matter even if it cannot be cracked?
2. Which systems store hashes that an attacker might reach?

**Source:** https://attack.mitre.org/

---

## Slide 33: Software Exploitation

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Software Exploitation"
- `subhead`: "Bugs as doors"
- `section_kicker`: "SOFTWARE"
- `card_heading`: "A bug can be a door."
- `lead`: "Software exploitation turns flaws into access."

### Bullets
- Takes advantage of bugs or weaknesses.
- Poor design, testing or coding are the causes.
- Fuzzing feeds large sets of inputs to find them.
- A zero day has no known defense.

### Video Script
Software exploitation is an attack that takes advantage of bugs or weaknesses in software. It can result from poor design, poor testing, or poor coding practices, and sometimes from what are called features. The point is that it is a preventable problem. Fuzzing is the automated process of applying large sets of inputs to a system and analyzing the output to find exploitable weaknesses. A zero-day attack is one for which there is no known defense yet. A common weakness is the buffer overflow, which occurs when a program is given more data than it was designed to handle, and the extra data spills into memory it should not touch. An integer overflow is a related error, where a number is stored in a variable too small to hold it.

### Key Terms
- Fuzzing: automated testing that feeds large sets of inputs to find weaknesses.
- Buffer overflow: input that exceeds a buffer and overwrites adjacent memory.

### Think About This
1. Why is software exploitation called preventable?
2. What does a fuzzer look for in the output?

**Source:** https://owasp.org/www-community/attacks/

---

## Slide 34: Client-Side Attacks

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Client-Side Attacks"
- `subhead`: "The browser and the user"
- `section_kicker`: "SOFTWARE"
- `card_heading`: "The browser is a prime target."
- `lead`: "Unvalidated input opens the way to many attacks."

### Bullets
- The browser is the major way users reach the Web.
- Unvalidated input leads to injection attacks.
- Typosquatting capitalizes on common typing errors.
- Watering holes infect sites users visit.

### Video Script
The web browser has become the major application users use to reach resources, which makes it a prime target. A wide variety of attacks occur through it, typically because input was not validated properly before it was used. Unvalidated input can lead to injection attacks such as SQL injection and command injection, which can give attackers unauthorized access, and to header manipulation. Typosquatting capitalizes on common typing mistakes by registering look-alike addresses. A drive-by download automatically downloads malware in the browser, whether or not the user clicks. A watering hole attack infects a website that a target group is known to visit. These are complex attacks, but they can be very effective. Validating input and keeping browsers updated are the core defenses.

### Key Terms
- Injection attack: supplying input that is interpreted as commands.
- Typosquatting: registering a look-alike address to catch typing mistakes.

### Think About This
1. Why should every program validate input?
2. How is a watering hole different from phishing?

**Source:** https://owasp.org/www-project-top-ten/

---

## Slide 35: Driver Manipulation

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Driver Manipulation"
- `subhead`: "Trust in the kernel"
- `section_kicker`: "SOFTWARE"
- `card_heading`: "Drivers run with deep trust."
- `lead`: "A manipulated driver gets that trust too."

### Bullets
- Drivers sit between the OS and a device.
- Shimming puts a layer between driver and OS.
- Refactoring restructures code, keeping behavior.
- Attackers use both to hide changes.

### Video Script
Drivers are pieces of software that sit between the operating system and a peripheral device. Because they run with deep trust, a manipulated driver is a powerful place to hide. Two techniques are worth knowing by name. Shimming is putting a layer of code between the driver and the operating system, so calls pass through the attacker's code first. Refactoring is restructuring existing code without changing its external behavior, which an attacker can use to change what the code does inside while it appears the same from outside. The defense is to install drivers only from trusted sources and to rely on signed drivers, so the system can check where the code came from and whether it has been changed.

### Key Terms
- Shimming: inserting a layer of code between a driver and the operating system.
- Refactoring: restructuring code without changing its outward behavior.

### Think About This
1. Why is a driver a good place to hide?
2. What does a signed driver let the system verify?

**Source:** https://attack.mitre.org/

---

## Slide 36: Advanced Persistent Threats

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Advanced Persistent Threats"
- `subhead`: "The long game"
- `section_kicker`: "ADVANCED"
- `card_heading`: "An APT wants to stay, quietly, for a long time."
- `lead`: "Stealth and continuous presence define it."

### Bullets
- Focused on stealth and continuous presence.
- Usually a team targeting high-value targets.
- Often begins with spear phishing.
- Builds backdoors and multiple access routes.

### Video Script
An advanced persistent threat, or A P T, is a method of attack that focuses primarily on stealth and continuous presence on a system. It is a very advanced method, requiring a team to keep up access, and it usually involves high-value targets. It typically involves specially crafted attack vectors, coupled with phishing or spear phishing for the initial entry. After that, techniques are used to build backdoors and multiple routes of access so that closing one does not end the attack. An A P T is patient. It is designed so that defenders do not notice it, and it succeeds by being there for months. This is also why the tools in this module look for patterns over time, not just single alerts.

### Key Terms
- APT: advanced persistent threat; a stealthy, long-term attack by a skilled team.

### Think About This
1. Why do multiple backdoors make an A P T hard to remove?
2. What would signs of a long-term intrusion look like in logs?

**Source:** https://attack.mitre.org/

---

## Slide 37: Auditing and Routine Review

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch15"
- `title`: "Auditing and Routine Review"
- `subhead`: "Catching it"
- `section_kicker`: "DEFENSE"
- `card_heading`: "Auditing compares your state to a standard."
- `lead`: "Regular review finds what prevention missed."

### Bullets
- Assess the security state against a standard.
- Conduct audits on a regular basis.
- Audits differ from vulnerability assessments.
- Review access, rights, storage and firewall rules.

### Video Script
Auditing, in the computer security world, is a process of assessing the security state of an organization against an established standard. It should be conducted on a regular basis, and it differs from a security or vulnerability assessment. It can also be contracted out to another party. An audit should look at the security perimeter, the policies, procedures and guidelines that govern security, and employee training. Items that should be audited routinely include user access, user rights, storage, retention, and firewall rules. Auditing matters in this chapter because many of the attacks we have seen, from logic bombs to advanced persistent threats, are found by someone noticing that something does not match the standard.

### Key Terms
- Auditing: assessing the security state of an organization against a standard.

### Think About This
1. What would an audit of user rights find in a large organization?
2. Why must audits be repeated on a schedule?

**Source:** https://csrc.nist.gov/glossary/term/audit

---

## Slide 38: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch15"
- `title`: "How It Comes Together"
- `subhead`: "Deliver, persist, impact"
- `lead`: "Most attacks in this chapter follow the same three phases."

### Cards (label, heading, body)
1. `DELIVER` | Get in | Phishing, exploits, malware, spoofing and interception create the first foothold.
2. `PERSIST` | Stay in | Backdoors, rootkits and stolen credentials keep access alive.
3. `IMPACT` | Do the damage | Steal, encrypt, disrupt or watch, which is what the attacker came for.

### Video Script
Here is the chapter in three words. Deliver: how the attacker gets a first foothold, through phishing, an exploit, malware, spoofing, or interception. Persist: how they stay, with backdoors, rootkits, stolen credentials, or a beacon that phones home. Impact: what they came for, whether that is stealing data, encrypting it for ransom, taking a service down, or just watching. Every attack in this deck fits somewhere in those three phases, and every defense interrupts one of them. Patching and training interrupt delivery. Monitoring and auditing interrupt persistence. Backups and segmentation limit impact. When you meet an attack you have never seen, place it in the three phases first.

### Key Terms
- Kill chain: the sequence of phases of an attack.

### Think About This
1. Which phase is the cheapest to defend, and which is the most expensive?
2. Where would you place ransomware in the three phases?

**Source:** https://attack.mitre.org/

---

## Slide 39: Into the Lab

**Layout:** support
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch15"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Labs 4.1 and 4.2 put password attacks in your hands."
- `philo_body`: "Labs 4.1 and 4.2 have you crack Windows and Linux password hashes with John the Ripper and Hashcat, then compare what you find."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 15
- `DISCORD` | Post in #module-4-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 4.1 you will work with Windows password hashes, and in Lab 4.2 you will work with Linux password hashes, using John the Ripper and Hashcat. You will see the dictionary and brute-force ideas from this chapter in action, and you will compare how the two platforms store passwords. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. The reading is chapter fifteen of the textbook, and the password guessing and pass-the-hash sections are the ones to read twice. If you get stuck, post in the module four help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which password will you expect to crack first, and why?
2. What will you document so someone else could repeat your work?

**Source:** https://pages.nist.gov/800-63-3/sp800-63b.html

---
