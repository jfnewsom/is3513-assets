# M3-CH13 Slide Guide: IDS and Network Security

**Deck ID:** M3-CH13
**Title:** Module 3 • Chapter 13: IDS and Network Security
**Source structure:** Approved outline (22 slides, one video); content from the 2022 CH13 deck, introductory sections only
**Target length:** about 11 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch13`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Source URLs are unverified from the build container and need a check before release.

---


## Slide 1: IDS and Network Security

**Layout:** title
**Image:** none (this layout has no image slot)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 3 • Chapter 13: IDS and Network Security"

### Video Script
Welcome back to Module 3. In the last chapter we built a picture of how a network works and how to divide it into zones. This chapter asks what happens when something gets past those boundaries. How would you know? That is the job of intrusion detection. We will look at how these systems came about, how they decide that something is wrong, the difference between watching a network and watching a single machine, and how detection grew into prevention. You will use this thinking directly in Lab 3.2, when you open a packet capture and look for what an alert would point to.

### Key Terms
- None.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "What This Deck Covers"
- `subhead`: "Detect, then prevent"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "From watching traffic to stopping it."
- `lead`: "Detection basics, two kinds of system, then prevention and tuning."

### Bullets
- How detection systems work and where they sit.
- Signature and anomaly models.
- Network-based and host-based systems.
- Prevention, monitoring and decoys.

### Video Script
This deck covers the introductory sections of the intrusion detection chapter. We start with why detection exists and a short history, then the parts every detection system shares and the two models they use to decide that something is wrong. Next come the two main kinds of system: network-based, which watch traffic on a link, and host-based, which watch a single machine. After that we look at prevention, which can block traffic and not just report it, then monitoring, decoys, and the practical work of reading an alert and tuning a system. The more advanced tools that build on this, such as log correlation platforms, belong to a later course.

### Key Terms
- Intrusion detection system: a security system that detects inappropriate or malicious activity on a computer or network.

### Think About This
1. Where in your own digital life would you want an alarm that tells you something got in?
2. Why might one tool not be enough to watch everything?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 3: Why Detect

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Why Detect"
- `subhead`: "The case for detection"
- `section_kicker`: "FOUNDATIONS"
- `card_heading`: "Prevention fails sometimes, so we also watch."
- `lead`: "An IDS detects inappropriate or malicious activity."

### Bullets
- Layered security starts with well-secured systems.
- Firewalls and hardening cannot block everything.
- Detection tells you something got through.
- An alert starts the response process.

### Video Script
A layered defense usually starts with a well-secured system: patched, hardened, and sitting behind a firewall. That is necessary, but it is never perfect. Something will get through, whether it is a new attack, a stolen password, or a misconfiguration nobody noticed. An intrusion detection system, or I D S, is the layer that notices. It is a security system that detects inappropriate or malicious activity on a computer or on a network. Think of locks and alarms on a building. The lock keeps most people out, and the alarm tells you about the one who found a way in. Without the alarm, you may not learn about a break-in until much later.

### Key Terms
- Layered security: using several overlapping protections so one failure is not fatal.

### Think About This
1. What is the difference between a lock and an alarm?
2. What might you lose if you only had prevention and no detection?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 4: A Short History of IDS

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "A Short History of IDS"
- `subhead`: "Where detection came from"
- `section_kicker`: "FOUNDATIONS"
- `card_heading`: "Detection began in defense research."
- `lead`: "The ideas are old, and they shaped how tools work today."

### Bullets
- Born in U.S. defense research in the 1970s.
- Early commercial systems were host-based.
- Network-based products arrived in the 1990s.
- By 1998 IDS was part of the security core.

### Video Script
The idea of intrusion detection came out of research sponsored by the U.S. Department of Defense. In the early nineteen seventies, the government and military realized that the electronic networks they depended on needed protection, and research projects followed. The first commercial I D S, called Stalker, appeared in 1989, and like its early rivals it was host-based, meaning it watched individual machines. That took a lot of time and money to run well. As networks grew, attention shifted to network-based products. In 1995 the first commercial network-based system, NetRanger, appeared, and by the late nineties these systems were recognized as a vital part of any security infrastructure. You do not need the dates. You need the pattern: watch hosts first, then networks.

### Key Terms
- Host-based: watching a single system.
- Network-based: watching traffic on a network link.

### Think About This
1. Why did the focus shift from hosts to networks as networks grew?
2. What advantage would a defense research origin give early systems?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 5: IDS Overview

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "IDS Overview"
- `subhead`: "Two kinds, shared parts"
- `section_kicker`: "FOUNDATIONS"
- `card_heading`: "An IDS collects, compares and reports."
- `lead`: "Two categories, built from the same logical parts."

### Bullets
- Host-based watches one system.
- Network-based watches traffic on a link.
- A sensor collects the activity.
- An analysis engine compares it to patterns.

### Video Script
Intrusion detection systems fall into two main categories based on what they monitor. A host-based I D S, or H I D S, examines activity on an individual system. A network-based I D S, or N I D S, examines activity on the network itself, and it can see only the traffic crossing the link it is watching. Under the hood they share the same logical parts. A traffic collector, also called a sensor, gathers the activity. An analysis engine compares what was collected against known patterns of suspicious or malicious activity. A signature database holds those patterns. And a user interface and reporting component tells a person what was found. Keep those four parts in mind. We will see them again.

### Key Terms
- Sensor: the component that collects activity for the IDS to examine.
- Analysis engine: the component that compares activity to known patterns.

### Think About This
1. Which category would see a login to a single laptop at three in the morning?
2. Which parts of an I D S need to be updated most often?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 6: IDS Models

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch13"
- `title`: "IDS Models"
- `subhead`: "How it decides something is wrong"
- `left_kicker`: "KNOWN PATTERNS"
- `left_heading`: "Misuse (signature) detection"
- `right_kicker`: "NORMAL BEHAVIOR"
- `right_heading`: "Anomaly detection"

### Left bullets
- Looks for activity that matches known bad patterns.
- Simpler to build and the more popular model.
- Relies on a predefined signature base.
- Cannot flag what no signature describes.

### Right bullets
- Learns what normal looks like first.
- Flags deviations from that profile.
- More complicated of the two models.
- Can flag activity no signature describes.

### Video Script
Detection systems decide that something is wrong in one of two ways. The misuse model, also called signature-based, looks for activity that matches known patterns or violates specific policies, and then reacts as programmed, by sounding an alarm, sending an e-mail, reconfiguring a router, or sending a T C P reset. It is simpler to build, which is why it is more popular, and its drawback is that it relies on a predefined signature base, so it only knows what it has been told. The anomaly model works the other way. It builds a profile of normal behavior, then flags deviations from the norm and looks closer to decide if they are malicious. It is more complicated, but it does not need a signature for every attack. You may also see four labels: behavior-based, signature-based, anomaly-based, and heuristic, which uses artificial intelligence to spot intrusions.

### Key Terms
- Misuse detection: matching activity against known bad patterns.
- Anomaly detection: flagging deviations from a profile of normal behavior.

### Think About This
1. Which model would catch a brand-new attack, and what is the cost of using it?
2. Why is the signature approach so popular despite its limit?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 7: Signatures

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Signatures"
- `subhead`: "What they match"
- `section_kicker`: "DETECTION"
- `card_heading`: "Signatures are the patterns an IDS matches."
- `lead`: "The signature database is central to any good IDS."

### Bullets
- Content-based: a string or flag in a packet.
- Context-based: a larger pattern of activity.
- Content signatures are simple and easy to build.
- Context signatures are complicated and powerful.

### Video Script
A signature is a pattern the I D S uses to decide whether activity is potentially hostile, and the signature database is one of the most critical parts of any good system. Signatures come in two main groups. Content-based signatures are generally simple. They examine the content of network packets or log entries, looking for something like a certain string of characters or a particular flag set in a T C P packet. They are easy to build. Context-based signatures are generally complicated. They are designed to match large patterns of activity and to look at how one kind of activity fits with the others happening around it. A single odd packet may mean nothing, but a sequence of them tells a story.

### Key Terms
- Content-based signature: a pattern in the contents of packets or log entries.
- Context-based signature: a pattern across a larger body of activity.

### Think About This
1. Which kind of signature would catch a port scan, and why?
2. What is the risk of an out-of-date signature database?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 8: False Positives and False Negatives

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "False Positives and False Negatives"
- `subhead`: "The two errors"
- `section_kicker`: "DETECTION"
- `card_heading`: "Every detector makes two kinds of mistake."
- `lead`: "Neither error can be driven to zero at the same time."

### Bullets
- False positive: an alarm on harmless traffic.
- False negative: hostile activity goes unseen.
- Too many false alarms bury the real ones.
- Tuning trades one error against the other.

### Video Script
No detection system is perfect, and its mistakes come in two kinds. A false positive is when the system matches a pattern and raises an alarm for traffic that was actually benign, not hostile and not a threat. It cried wolf. A false negative is the opposite: hostile activity that does not match any signature and so goes undetected. That one is dangerous because nothing tells you it happened. The two are linked. If you tighten a system to catch more attacks, you usually get more false positives. If you loosen it to quiet the noise, you risk more false negatives. Analysts spend a good part of their time managing that balance.

### Key Terms
- False positive: an alert raised for activity that is not a threat.
- False negative: a threat that is not detected.

### Think About This
1. Which error would you rather have in a hospital network, and why?
2. How can too many false positives become a security problem on their own?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 9: Network-Based IDS

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Network-Based IDS"
- `subhead`: "What it sees"
- `section_kicker`: "NETWORK-BASED"
- `card_heading`: "A NIDS watches the traffic crossing a link."
- `lead`: "It fits the perimeter idea: guard the ways in and out."

### Bullets
- Sits at the perimeter like guards at a gate.
- Examines traffic by protocol, source and content.
- Must keep up with the speed of the network.
- Looks for scans, floods, malware and tunnels.

### Video Script
Network-based systems came a few years after host-based ones, and they fit nicely into the idea of perimeter security, where you concentrate on controlling the ways in and out. A N I D S must examine traffic as it passes by and analyze it according to protocol, type, amount, source, destination, content, and traffic it has already seen. That analysis has to happen quickly, at whatever speed the network runs. It looks for activity that typifies hostile actions: denial of service attacks, port scans or sweeps, malicious content in packet payloads, vulnerability scanning, trojans, viruses, worms, tunneling, and brute-force attacks. In larger designs, the collector, analysis engine and signatures are bundled into a sensor that reports to a central console.

### Key Terms
- Perimeter: the boundary where a network meets an untrusted network.

### Think About This
1. Why does a N I D S need to keep up with network speed?
2. Where would you place a sensor relative to a firewall, and why?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 10: NIDS Strengths

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "NIDS Strengths"
- `subhead`: "What it does well"
- `section_kicker`: "NETWORK-BASED"
- `card_heading`: "One sensor can cover many systems."
- `lead`: "Network-wide visibility is its main advantage."

### Bullets
- Fewer systems are needed to provide coverage.
- Deployment and upkeep usually cost less.
- Sees all traffic on the link it watches.
- Can correlate an attack across many systems.

### Video Script
The strengths of a network-based system follow from where it sits. Because it watches the network, providing coverage takes fewer systems than putting software on every machine. Deployment, maintenance and upgrade costs are usually lower. It has visibility into all of the traffic crossing the link, so it can correlate an attack that touches several systems, something no single host could see on its own. And with encrypted channels between sensors and a central console, sensors can be placed around both local and remote perimeters and still be managed from one place. That is a good return for a small number of devices.

### Key Terms
- Correlation: connecting events from different sources that belong together.

### Think About This
1. What can a N I D S see that a single host cannot?
2. Why does lower cost matter for security coverage?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 11: NIDS Limits

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "NIDS Limits"
- `subhead`: "Where it falls short"
- `section_kicker`: "NETWORK-BASED"
- `card_heading`: "What a NIDS cannot see matters just as much."
- `lead`: "Its blind spots are the reasons we add other tools."

### Bullets
- It is ineffective when traffic is encrypted.
- It cannot see traffic that never crosses it.
- High traffic volume can overwhelm it.
- It does not know what happens on the hosts.

### Video Script
The same placement that gives a network-based system its strengths creates its weaknesses. If traffic is encrypted, it generally cannot read the contents. If traffic never crosses the link it is watching, it cannot see it at all, which is why sensor placement matters so much, and why a sensor in front of a firewall sees different traffic than one behind it. It has to handle high volumes of traffic without dropping packets. And because it watches the network, it has no idea what is actually happening on the hosts themselves. Every one of those gaps is a reason to pair it with something else, and the next few slides show what.

### Key Terms
- Blind spot: activity a monitoring tool cannot observe.

### Think About This
1. How would an attacker use encryption to hide from a N I D S?
2. What does a sensor behind the firewall see that one in front of it does not?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 12: Active vs Passive NIDS

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch13"
- `title`: "Active vs Passive NIDS"
- `subhead`: "Respond or just watch"
- `left_kicker`: "WATCH"
- `left_heading`: "Passive NIDS"
- `right_kicker`: "ACT"
- `right_heading`: "Active NIDS"

### Left bullets
- Watches traffic, analyzes it and raises alarms.
- Does not interact with the traffic itself.
- Does not change the defensive posture.
- A person decides what to do next.

### Right bullets
- Has every capability of a passive system.
- Can react to the traffic it analyzes.
- Reactions can include resets and rule changes.
- Faster, but a wrong call disrupts real traffic.

### Video Script
Network-based systems come in two flavors. A passive N I D S simply watches traffic, analyzes it, and generates alarms. It does not interact with the traffic, and it does not change the defensive posture of the system in response. A person has to read the alert and decide what to do. An active N I D S has everything a passive one has, and it can also react to the traffic it is analyzing, for example by sending a reset to end a connection or by changing a rule on another device. The trade is speed against risk. An automatic response is faster than any human, but a wrong response, a false positive acted on automatically, can interrupt legitimate traffic. Hold on to that tension, because it comes back when we talk about prevention.

### Key Terms
- Passive system: one that observes and alerts without acting.
- Active system: one that can respond to what it detects.

### Think About This
1. When is it acceptable to let a system respond without a human?
2. What could go wrong if an active system acts on a false positive?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 13: Host-Based IDS

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Host-Based IDS"
- `subhead`: "What it sees"
- `section_kicker`: "HOST-BASED"
- `card_heading`: "A HIDS watches one system from the inside."
- `lead`: "It reads logs, audit trails and the host's own traffic."

### Bullets
- Examines logs, audit trails and host traffic.
- Runs in real time or in periodic batches.
- Uses the local system's own resources.
- Looks for odd logins and file changes.

### Video Script
A host-based I D S watches a single system from the inside. It examines log files, audit trails, and the network traffic coming into and leaving that specific host. It can operate in real time, watching activity as it happens, or in batch mode, looking for activity on a periodic basis. It is typically self-contained and uses the local system's resources to operate. Within the logs it is looking for the signs of hostile activity or misuse: logins at odd hours, repeated authentication failures, new user accounts being added, changes to critical system files, binaries being modified or removed, processes starting or stopping, and privilege escalation. Those are details only a view from inside the machine can provide.

### Key Terms
- Audit trail: a record of the activity on a system.
- Privilege escalation: gaining a higher level of access than intended.

### Think About This
1. Which of those warning signs would you check first on a server you manage?
2. Why can a host see things a network sensor cannot?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 14: HIDS Strengths and Limits

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "HIDS Strengths and Limits"
- `subhead`: "Detail versus reach"
- `section_kicker`: "HOST-BASED"
- `card_heading`: "A HIDS sees deeply, but only one system."
- `lead`: "Its strengths and weaknesses mirror those of a NIDS."

### Bullets
- Strength: sees data after it is decrypted.
- Strength: tuned to the system and its apps.
- Limit: needs an agent on every system.
- Limit: local logs can be tampered with.

### Video Script
The strengths of a host-based system are the mirror image of a network-based one. It is very specific to the operating system and applications, so it can use more detailed signatures and tends to have fewer false positives. It examines data after it has been decrypted, so encryption does not blind it. And it can tell whether an alert actually matters to that specific system. The limits are just as clear. It needs a process running on every system you want to watch, which raises the cost of ownership and maintenance, and it uses the system's own resources. Its view is very focused, so it cannot relate what it sees to activity elsewhere. And if it logs only locally, an attacker who compromises the host may be able to disable it or erase the evidence.

### Key Terms
- Agent: software installed on a system to collect or enforce.

### Think About This
1. Why does a H I D S produce fewer false positives?
2. How could you protect H I D S logs from an attacker on the host?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 15: Host-Based Intrusion Prevention

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Host-Based Intrusion Prevention"
- `subhead`: "The modern form"
- `section_kicker`: "PREVENTION"
- `card_heading`: "Modern host systems try to stop the attack."
- `lead`: "Host-based prevention blocks, not just reports."

### Bullets
- Has seen a strong resurgence in recent years.
- Aims to stop attacks before they execute.
- Does not depend on a signature for known attacks.
- Bundles a firewall, controls and malware defense.

### Video Script
Host-based systems have seen a strong resurgence, because the latest generation adds new capabilities designed to stop an attack from ever executing or touching protected files, and that approach does not rely only on a set of signatures that match known attacks. This modern form is often called a host-based intrusion prevention system, or H I P S. It combines several components: an integrated system firewall, behavioral and signature-based detection, application control, enterprise management, and malware detection and prevention. If that list sounds like what you already expect from a good endpoint protection product, that is no accident. The line between detection and prevention on the host has largely disappeared.

### Key Terms
- HIPS: host-based intrusion prevention system; a host system that can block as well as detect.
- Application control: limiting which programs may run.

### Think About This
1. What does a H I P S do that a plain H I D S does not?
2. Why might application control stop an attack that signatures miss?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 16: Intrusion Prevention Systems

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Intrusion Prevention Systems"
- `subhead`: "Stop, not just see"
- `section_kicker`: "PREVENTION"
- `card_heading`: "An IPS can block traffic as it passes."
- `lead`: "It must sit in line to act on what it sees."

### Bullets
- Monitors traffic and can block, reject or redirect.
- Compares traffic to known bad patterns.
- Can inspect content and protocols.
- Weak against encrypted traffic, like an IDS.

### Video Script
An intrusion prevention system, or I P S, monitors network traffic for malicious or unwanted behavior and can block, reject, or redirect that traffic in real time. It has an internal signature database to compare traffic against known bad patterns, it can perform content-based inspection, and some can do protocol inspection as well. The important difference from a traditional I D S is placement. To interact effectively with traffic, an I P S must sit in line, in the actual flow of the traffic, rather than off to the side watching a copy. That means it can stop an attack, and it also means a failure or a false positive can stop good traffic. It shares the I D S weakness with encrypted traffic, and these devices are often marketed by how much traffic they can handle without dropping packets.

### Key Terms
- IPS: a system that monitors traffic and can block unwanted traffic in real time.
- Inline: placed in the direct path of traffic.

### Think About This
1. Why must an I P S sit in line, and what risk does that create?
2. How is an I P S different from an active N I D S?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 17: Network Security Monitoring

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Network Security Monitoring"
- `subhead`: "Continuous watching"
- `section_kicker`: "MONITORING"
- `card_heading`: "Monitoring combines many small clues."
- `lead`: "One alert is a data point. A pattern is a story."

### Bullets
- Collects, analyzes and escalates warnings.
- An IDS gives one indication that a rule matched.
- Monitoring adds context from many sources.
- Security Onion is a distribution built for it.

### Video Script
Network security monitoring, or N S M, is the collection, analysis, and escalation of indications and warnings to detect and respond to intrusions. An I D S gives you an indication that a rule was met or some other aspect was observed. Monitoring is the process of collecting many different indications and then using those data points, along with the context in which they are examined, to build a more complete understanding of what is happening. A Linux distribution specifically aimed at this work is Security Onion, which comes with many tools already configured. The point to remember is that an I D S is an important element in detecting bad activity, but it is a source of evidence for an analyst, not the whole investigation.

### Key Terms
- Network security monitoring: collecting, analyzing and escalating indications and warnings to detect intrusions.

### Think About This
1. Why is one alert rarely enough to conclude an attack happened?
2. What extra context would help you judge an alert?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 18: Honeypots and Honeynets

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Honeypots and Honeynets"
- `subhead`: "Decoys"
- `section_kicker`: "MONITORING"
- `card_heading`: "A honeypot is bait that records what touches it."
- `lead`: "An artificial environment attackers can be watched in."

### Bullets
- Looks like a real system or network.
- Contains attackers away from real systems.
- Records activity for later analysis.
- A honeynet is a collection of honeypots.

### Video Script
A honeypot, sometimes called a digital sandbox, is an artificial environment where attackers can be contained and observed without putting real systems at risk. It appears to an attacker to be a real system, and everything done to it is recorded for later analysis. Because no legitimate user has a reason to touch it, any activity at all is suspicious. A honeynet is a collection of honeypots, a whole decoy network. They give you information and additional security, but they take significant time, cost and effort to maintain, and they have to be isolated carefully so an attacker cannot use them as a stepping stone. We saw the idea in the zones chapter. Here you can see it as another detection tool.

### Key Terms
- Honeypot: a decoy system designed to attract and record attackers.
- Honeynet: a collection of honeypots.

### Think About This
1. Why is any traffic to a honeypot worth investigating?
2. What would you do to keep a honeypot from becoming a way in?

**Source:** https://csrc.nist.gov/glossary/term/honeypot

---

## Slide 19: Reading an Alert

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Reading an Alert"
- `subhead`: "From alert to packets"
- `section_kicker`: "PRACTICE"
- `card_heading`: "An alert is a question, not an answer."
- `lead`: "Check the alert against the packets behind it."

### Bullets
- Note the source, destination and protocol.
- Open the matching packets in a capture.
- Ask if the payload fits the alert.
- Decide: real threat or false positive.

### Video Script
An alert is a question, not an answer. When one fires, an analyst works through a short routine. First, note who the alert says was involved: the source, the destination, and the protocol. Second, find the matching packets in a capture, where you can see what was actually sent. Third, ask whether the content fits what the alert claims. A port scan alert should have a pattern of connection attempts across many ports. A malicious payload alert should contain something that looks malicious. Finally, decide whether you have a real threat or a false positive, and write down why. This is the skill Lab 3.2 builds, using a packet capture tool, and it is why that lab sits right next to this chapter.

### Key Terms
- Triage: sorting alerts by whether and how quickly they need action.

### Think About This
1. What would you look for in the packets of a port scan alert?
2. Why should you record why you called an alert a false positive?

**Source:** https://www.wireshark.org/docs/

---

## Slide 20: Tuning for Fewer False Alarms

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch13"
- `title`: "Tuning for Fewer False Alarms"
- `subhead`: "The practical balance"
- `section_kicker`: "PRACTICE"
- `card_heading`: "A tuned system raises fewer, better alerts."
- `lead`: "Tuning is ongoing work, not a one-time setup."

### Bullets
- Place sensors where they see the right traffic.
- Adjust rules to fit your own network.
- Review alerts regularly and retire noisy ones.
- Keep signatures and software up to date.

### Video Script
Out of the box, a detection system does not know your network. It will raise alerts for things that are perfectly normal in your environment, and that noise can bury the alerts that matter. Tuning is the work of fixing that. Place sensors where they will see the right traffic. Adjust the rules to fit how your own network behaves. Review the alerts on a regular schedule, and retire or rewrite the ones that are always wrong. And keep signatures and software current so you do not miss the new things. Remember the balance from earlier: every adjustment that reduces false positives risks adding false negatives, so make changes deliberately and note why you made them.

### Key Terms
- Tuning: adjusting a detection system so its alerts fit the environment.

### Think About This
1. How would you decide that a rule is too noisy to keep?
2. What should you record when you change a detection rule?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 21: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch13"
- `title`: "How It Comes Together"
- `subhead`: "See, decide, respond"
- `lead`: "Every detection system follows the same three steps."

### Cards (label, heading, body)
1. `SEE` | Collect the activity | Sensors and host agents watch traffic, logs and files.
2. `DECIDE` | Compare and judge | Signatures and normal profiles separate threats from noise.
3. `RESPOND` | Alert or act | Report it to a person, or let a prevention system block it.

### Video Script
Here is the chapter in three words. See: sensors and host agents collect traffic, logs, and file activity, from the network or from the machine. Decide: the analysis engine compares what it sees against signatures or a profile of normal behavior, and the tuning you do determines how often it is wrong. Respond: the system alerts a person, who investigates, or, if it is an inline prevention system, it blocks the traffic itself. Every tool in this chapter is one of those steps, or a combination of them. When you meet a new product, ask yourself which of the three it does, and what it cannot do.

### Key Terms
- Detection: noticing activity that may be hostile.

### Think About This
1. Which of the three steps is hardest to automate safely?
2. Where does a honeypot fit among the three?

**Source:** https://csrc.nist.gov/pubs/sp/800/94/final

---

## Slide 22: Into the Lab

**Layout:** support
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch13"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Lab 3.2 puts packet analysis in your hands."
- `philo_body`: "Lab 3.2, Protocol Analysis Tools, has you install Wireshark on your host and analyze training capture files for security findings."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 13, introductory sections
- `DISCORD` | Post in #module-3-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 3.2, Protocol Analysis Tools, you will install Wireshark on your host operating system, learn capture and display filters, and analyze training capture files for security findings. That is the hands-on version of what we just practiced on paper: reading what a detection system would point to, and deciding what is real. The reading is the introductory sections of chapter thirteen of the textbook. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. If you get stuck, post in the module three help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which alert type would you most like to find in a capture?
2. What will you check first if a capture shows nothing?

**Source:** https://www.wireshark.org/docs/

---
