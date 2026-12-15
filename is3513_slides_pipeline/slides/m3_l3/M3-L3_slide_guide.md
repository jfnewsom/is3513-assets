# M3-L3 Slide Guide: Engagement Packet 3 (Gulf Coast Network Analysis)

**Deck ID:** M3-L3 (the folder, script and Video/ID stay M3-L3 per the locked "IDs and URLs do not change" rule; the on-slide name is Engagement Packet 3 / EP 3, never "Lab 3.3")
**Title:** Module 3 • Engagement Packet 3: Gulf Coast Network Analysis
**Source structure:** DRAFT outline, 22 slides, built on the EP 1 and EP 2 shape (one slide per checkpoint step, CP4 split into Part I and Part II). Needs John's review.
**Source content:** pages/labs/json/lab3_3_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 13 minutes narrated (the packet's own time guide is 4 to 5.5 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `ep 3`. Professor voice. The client, Gulf Coast Healthcare Partners, and its Chief Information Security Officer, Jennifer Walsh, are named, extending John's 2026-12-02 ruling for EP 1. No mentor or other character is named; the JSON's reviewer reference in the reflection is left out. No em-dashes. Commands, the server address, the login and its password, filter strings and menu paths are never read aloud and none appears on a slide: the assignment sheet owns them. Acronyms are spelled with spaces in the Video Script (S S H, H T T P, H T T P S, T L S, A I, V M, A B C one two three; HIPAA and the Office for Civil Rights are spoken in plain words). Raw point values and deduction amounts are not on slides. The title slide's notes are only the opening line. Slide 20 uses the table layout with every entry listed, 11 rows. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says.

**Screenshot count.** This packet's captures are 20 to 30 (eleven), per the JSON, every one listed individually on slide 20. Module 3 runs 01 to 30 in all. Seven are filed under Screenshots/Lab 3.3 and are used where their slide shows the step: fig-01 is 20, fig-02 is 21, fig-03 is 22, fig-05 is 24 (the sheet lets it be reused as 25), fig-06 is 26, fig-08 is 28, fig-09 is 29. The mapping is by filename match, an assumption. Not filed yet: 23 (server configuration), 27 (TCP stream) and 30 (the notable finding), so those steps are text-only on the slides until they are captured.

**Hostname rule (John, 2026-12-03).** The VM hostname must be visible in every screenshot except where it cannot be included, such as Wireshark windows on the host and browser windows. This settles the Lab 3.2 versus EP 3 wording difference; the Lab 3.2 sheet and the EP 3 Minimum Requirements still read differently and may want aligning.

**Contradiction for John, not on any slide.** Lab 2.1's JSON and this packet say the ransomware incident was 18 months ago. EP 2's JSON says two years ago. The deck states no timing.

**Duck hunt framing (John, 2026-12-03).** The clean-up checkpoint has its own Go Duck Hunting slide, per John's ruling that EP slides use the whole framing from the 2026-11-29 template work: ducks mark every spot to clear, "replace it if you need it, delete it if you do not", search for the duck until none remain, and delete the instruction box too. Square brackets are retired: the deck says nothing about brackets or a leftover-placeholder penalty, and the template and sheet wording is expected to follow the duck framing.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 3 • Engagement Packet 3: Gulf Coast Network Analysis"

### Video Script
Welcome to Engagement Packet three. This is your first live client engagement against real cloud infrastructure, and everything from Labs 3.1 and 3.2 is about to be put to work.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab33-02-cloud-capture.png (see M3-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "ep 3"
- `title`: "What This Deck Covers"
- `subhead`: "Connect, capture, analyze, report"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Capture live traffic and tell the client what it means."
- `lead`: "This is the first engagement where your target is a real cloud server."
- (bullets below)

### Bullets
- Set up your document from the template.
- Connect to a cloud server and capture the traffic.
- Analyze the capture and classify what you find.
- Compile the packet and submit it.

### Video Script
This is it: your first live client engagement with real cloud infrastructure. In five checkpoints you set up your document, connect to the client's cloud server and capture live traffic from your own machine, analyze that traffic with every technique from Lab 3.2, compile the work from three assignments into a professional packet, and clean it up and submit. The packet's own time guide runs four to five and a half hours. This deck walks through the steps. Nothing in it replaces the assignment sheet, which owns every command, address and login.

### Key Terms
- Engagement: a scoped piece of work done for a client.
- Live capture: a recording of real traffic as it happens, not a prepared file.

### Think About This
1. What is different about analyzing live traffic instead of a training capture?
2. Which of the five checkpoints will take you longest?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 3: Welcome to Gulf Coast Healthcare

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Welcome to Gulf Coast Healthcare"
- `subhead`: "Your second billable engagement here"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "Is this traffic normal, or should she escalate?"
- `lead`: "Gulf Coast Healthcare Partners moved its patient portal to the cloud after a ransomware incident."
- (bullets below)

### Bullets
- The client is Gulf Coast Healthcare Partners.
- Its CISO, Jennifer Walsh, needs independent validation of its network traffic.
- An audit is coming, and her team flagged unusual traffic.
- Her question: escalate, or stand down?

### Video Script
Your client is Gulf Coast Healthcare Partners, the healthcare network you worked with in the last module. They moved their patient portal to Microsoft Azure after a ransomware incident, and a health privacy audit is coming. Their Chief Information Security Officer, Jennifer Walsh, needs independent validation of the network traffic patterns before it. Her team flagged some anomalous traffic, and she needs to know whether it is a genuine threat. Is this normal? Are there indicators of compromise? Should she escalate or stand down? Your analysis answers that. And she does not need raw data. She needs findings she can present to her board, who do not understand packet captures but do understand business risk. Checkpoints two, three and four are billable to the client.

### Key Terms
- Indicator of compromise: evidence that a system may have been attacked.
- Escalate: raise an issue to a higher level of response.

### Think About This
1. What does the CISO need from you that raw captures do not give her?
2. Why does independent validation matter before an audit?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 4: The Engagement Packet

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "The Engagement Packet"
- `subhead`: "One document, two parts"
- `section_kicker`: "THE DELIVERABLE"
- `card_heading`: "Part I is for your firm. Part II is for the client."
- `lead`: "Both parts live in one Word file, in that order, built from the template."
- (bullets below)

### Bullets
- Part I: your timesheet, runbook and analyst reflection.
- Part II: the report the client reads.
- Start from the template, never a blank page.
- Submit one .docx file, not a PDF and not two files.

### Video Script
The Engagement Packet is one Word document with two parts, always in the same order, the same structure you used in the last two packets. Part one is internal: your timesheet, your runbook and your analyst reflection. Part two is the client deliverable, the report the client reads. You do not build it from a blank page. The course provides a template for this packet with the cover page, both parts, every section heading and an automatic table of contents already in place, and the Engagement Packet Guide explains how to fill it in. Use the built in features of Word for the table of contents, page numbers and citations. Submit one Word file. A PDF will not be accepted, and neither will two separate files.

### Key Terms
- Runbook: a record of the tools and steps you used, detailed enough for someone else to repeat them.
- Internal packet: the part of the work product that stays inside your own firm.

### Think About This
1. Why keep internal and client-facing material in separate parts?
2. What would a colleague need from your runbook to repeat your work?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 5: Integrity

**Layout:** warning
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Integrity"
- `subhead`: "What will zero your packet"
- `banner`: "THIS IS YOUR NAME ON IT"
- `banner_line`: "A client will rely on this. Set the standard."
- `rule_kicker`: "AUTOMATIC ZERO"
- `rule_oneliner`: "Fabricated evidence, AI-written work, shared work, a PDF."
- `rule_body`: "AI can help you understand and improve your work, but the work itself must be yours: a tutor, not a ghostwriter. If you used AI, say where and how you checked it in your analyst reflection."

### Bullets
- A fabricated screenshot earns zero.
- AI-generated content or shared work earns zero.
- A wrong format, such as a PDF, earns zero.

### Video Script
This slide gets the warning because your name goes on this document, and in this scenario the document is evidence. The packet's grading rules list what earns an automatic zero: no submission, A I generated content, fabricated screenshots, shared work, the wrong file format, or any academic integrity violation. The line on A I is the same as before. Using it as a tutor, to understand a command or a traffic pattern or to improve your own writing, is allowed. Having it write your work is not. When you did use A I, say so in your analyst reflection, with where you used it and how you checked what it told you. And think about what a fabricated capture would mean here. The client's whole question is whether this traffic is real and normal. A made up screenshot destroys exactly the thing she is paying for.

### Key Terms
- Academic integrity: submitting your own work and being honest about any help you used.
- Fabricated evidence: output or an image showing something that did not actually happen on your system.

### Think About This
1. Where in the packet do you disclose A I use?
2. Why is fabricated evidence especially damaging when the question is about real traffic?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 6: Set Up Your Document

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Set Up Your Document"
- `subhead`: "Five minutes, before you write a word"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Set it up right on day one and it stays done."
- `lead`: "Most avoidable document problems trace back to a setup mistake nobody fixed."
- (bullets below)

### Bullets
- Download the template and open it in desktop Word.
- Keep the Navigation Pane open the whole time.
- Set the Author and abc123 document properties.
- Fill in the cover page by hand, and save often.

### Video Script
Checkpoint one is five minutes of setup before you write a word. Download the template and open it in desktop Microsoft Word, not Word for the web, not Google Docs, not a preview app, because those cannot create the captions, cross references and citation fields this packet is graded on. Turn on the Navigation Pane and leave it open for the whole engagement. It is how you catch a broken heading before it reaches the table of contents. Then set the two document properties that tie the file to you: the author, and a custom property holding your A B C one two three, which has to match the hostname in your screenshots. Fill in the cover page by hand, because nothing on it fills itself in. Then save, and keep saving as you go.

### Key Terms
- Navigation Pane: a Word sidebar listing your headings in order.
- Document property: information stored inside the file, such as the author.

### Think About This
1. Why can the web version of Word not be used for this packet?
2. How does the Navigation Pane catch a heading problem?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 7: Prepare Your Capture

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Prepare Your Capture"
- `subhead`: "Wireshark on the host, activity in the VM"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Capture where your traffic really leaves."
- `lead`: "Wireshark runs on your host. Everything else you do runs inside Kali."
- (bullets below)

### Bullets
- Open Wireshark on your host, not in the VM.
- Pick the adapter your traffic really leaves through.
- Look up the server's address from a host terminal.
- Start the capture with a capture filter for that address.

### Video Script
Checkpoint two is the live capture. The one rule to hold on to: Wireshark runs on your host machine, and every other activity, the browsing, the connection, the commands, happens inside your Kali virtual machine. Your host sees all of that traffic leaving. First, work out which adapter that traffic actually leaves through. The sheet has a short guide to it: your Kali address tells you whether your hypervisor is translating its traffic, and if so the packets leave through your real Wi-Fi or Ethernet adapter, not a virtual one. Then look up the server's address from a terminal on your host, and start the capture on the right adapter with a capture filter for that address. The filter goes in the box on the welcome screen, before you start. If your capture comes back empty, the sheet walks you through the likely causes in order.

### Key Terms
- Capture adapter: the network connection Wireshark records from.
- Capture filter: a rule that keeps only matching packets while recording.

### Think About This
1. Why capture on the host and not inside the VM?
2. What is the first thing you check if the capture is empty?

**Source:** https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html

---

## Slide 8: Connect to the Server

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-azure-ssh-connection.png

### Card content
- `kicker`: "ep 3"
- `title`: "Connect to the Server"
- `subhead`: "Your first remote session"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Reach the portal's server from your Kali VM."
- `lead`: "Unlike a training capture, this is a live connection to a real cloud environment."
- (bullets below)

### Bullets
- Open a terminal in Kali and connect over S S H.
- Use the account and password from the assignment sheet.
- Accept the host key when prompted.
- Capture the welcome banner with your VM name in the prompt.

### Video Script
Next, connect. From a terminal in your Kali V M, make an S S H connection to the Gulf Coast portal's server, using the account and password on the assignment sheet. Accept the host key when you are prompted. This is your first interaction with real cloud infrastructure, and it is the first thing Wireshark records. Capture the welcome banner with your V M name visible in the prompt. If you cannot connect, the sheet lists the usual causes: a V P N on your host, or a campus network that blocks outbound S S H, in which case try a mobile hotspot. Also double check the password, since it is case sensitive.

### Key Terms
- S S H: a protocol for secure remote access to another machine.
- Host key: a fingerprint that identifies the server you are connecting to.

### Think About This
1. Why might a campus network block this connection?
2. Why does the screenshot need your V M name in the prompt?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 9: Open Versus Sealed

**Layout:** concept
**Image:** NEW: lab33-05-open-vs-sealed.png (see M3-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "ep 3"
- `title`: "Open Versus Sealed"
- `subhead`: "Browse the portal two ways"
- `section_kicker`: "CONCEPT"
- `card_heading`: "Same site, in the open and encrypted."
- `lead`: "Watch what changes when you reach the portal over plain H T T P and over H T T P S."
- (bullets below)

### Bullets
- Browse the secure address first and note the certificate warning.
- Then browse the unencrypted address in the same browser.
- Document anything different about how the site responds.
- Encrypted traffic hides content. Plain traffic does not.

### Video Script
Here is the concept behind the browsing activities. You will reach the same portal two ways. Over H T T P S, the traffic is sealed in encryption, so a capture shows that an exchange happened but not what it said. Over plain H T T P, the traffic travels in the open, so anyone who can see it can read it. The picture shows the idea: one path wrapped and protected, one path exposed. Browse the secure address first, interact with the page, and accept the certificate warning only after you have captured it, because that warning is a finding you will document. Then browse the plain address in the same browser. Notice anything different about how the site responds, and write down what you see. Security guidance is consistent here: encrypt data in transit, and do not send sensitive data over older, unencrypted protocols.

### Key Terms
- H T T P S: web traffic protected by encryption.
- Self-signed certificate: a certificate a server signed for itself, which browsers do not trust by default.

### Think About This
1. What does an observer learn from each version of the traffic?
2. Why is a certificate warning a finding and not an annoyance?

**Source:** https://top10.owasp.org/2021/A02_2021-Cryptographic_Failures/

---

## Slide 10: Certificate Warning and Headers

**Layout:** concept
**Image:** REAL SCREENSHOTS: fig-02-certificate-warning.png, fig-03-curl-header-comparison.png

### Card content
- `kicker`: "ep 3"
- `title`: "Certificate Warning and Headers"
- `subhead`: "Two pieces of reconnaissance"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Capture the warning, then compare the two responses."
- `lead`: "What the server says about itself over each address is evidence."
- (bullets below)

### Bullets
- Capture the browser's certificate warning before you accept it.
- From a separate Kali terminal, request the response headers over both addresses.
- Capture both outputs and note how they differ.
- Keep the S S H session in its own terminal.

### Video Script
Two captures here. The first is the browser's certificate warning, taken before you accept it. The certificate is self signed, and that is a security finding. The second is a reconnaissance step from Kali. In a separate terminal from your S S H session, use the command line tool the sheet names to request the response headers over the plain address, then over the secure one, and capture both outputs together. Then compare the two responses and note the differences, because what a server reveals about itself, and how differently it behaves over each address, is information an attacker would use, and a defender should know about. Keep your S S H session untouched in its own terminal while you do this.

### Key Terms
- Response header: information a web server sends back about itself and the response.
- Reconnaissance: gathering information about a target.

### Think About This
1. What does a self-signed certificate tell a visitor?
2. Which differences in the two responses would interest an attacker?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 11: Explore the Server

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Explore the Server"
- `subhead`: "Prove you could reach it; don't take it"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Document what exists, not what is inside it."
- `lead`: "Without written authorization, you record that sensitive data exists. You do not copy it."
- (bullets below)

### Bullets
- In your S S H session, look at the web server's files and configuration.
- Capture the web server configuration output.
- A listing of names, sizes and dates is usually enough evidence.
- Redact any sensitive detail you show.

### Video Script
Now explore the server from inside your S S H session. List the web server's document root, look for the Gulf Coast application files, and examine the web server configuration. Capture the configuration output. One rule governs this whole step. Prove you could reach it, but do not take it. Unless the client has authorized it in writing, document that sensitive files exist, where they live, how you reached them and what they are. A directory listing with names, sizes and timestamps is usually enough evidence. Copying sensitive data off a client's system means your firm is now holding data it was never supposed to have. Exposed sensitive data is a finding, and on a real engagement it usually earns a same day call to the client. If you show any file contents as evidence, redact the sensitive details. If you already downloaded something, say so in your packet.

### Key Terms
- Authorization: the client's permission, in writing, for what you are allowed to do.
- Redaction: hiding sensitive details in evidence you show.

### Think About This
1. Why is copying client data a risk to your own firm?
2. What counts as enough evidence without taking the data?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 12: Verify Your Capture

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-05-protocol-hierarchy.png

### Card content
- `kicker`: "ep 3"
- `title`: "Verify Your Capture"
- `subhead`: "Check before you stop"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Confirm the capture holds what you need."
- `lead`: "A capture with one protocol in it means you skipped an activity."
- (bullets below)

### Bullets
- Open the protocol breakdown view.
- You need S S H, plain H T T P and T L S all present.
- If one is missing, go back and finish that activity.
- Then stop the capture and save it as a capture file.

### Video Script
Before you stop the capture, verify it. Open the protocol breakdown view in Wireshark. You need at least three things in there: S S H from your terminal session, H T T P from the unencrypted browsing, and T L S from the secure browsing. If you see only one protocol, you missed an activity, so go back and complete it before you stop. Once all three are present, stop the capture and save it as a capture file with the name the sheet gives. Capture this window as your verification. The sheet notes that the same view can be reused later as your protocol distribution capture if it shows enough detail.

### Key Terms
- Protocol hierarchy: a Wireshark view breaking a capture down by protocol.
- Capture file: a saved recording of traffic that can be reopened later.

### Think About This
1. Why verify before stopping the capture?
2. What does a missing protocol tell you?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 13: Apply Your Lab 3.2 Techniques

**Layout:** concept
**Image:** REAL SCREENSHOTS: fig-06-endpoints.png, fig-08-io-graph.png

### Card content
- `kicker`: "ep 3"
- `title`: "Apply Your Lab 3.2 Techniques"
- `subhead`: "Evidence after every technique"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Everything you practiced now applies to live data."
- `lead`: "Take a capture after each technique. They form the evidence section of your packet."
- (bullets below)

### Bullets
- Protocol breakdown, endpoint statistics, followed stream, I O graph, flow graph.
- Look for endpoints you do not expect.
- Look for spikes that suggest scanning or data leaving.
- Your Lab 3.2 runbook is the refresher.

### Video Script
Checkpoint three is the analysis. Apply every technique from Lab 3.2 to your live capture, and capture a screenshot after each one. The protocol breakdown shows what is in the capture and in what proportion. Endpoint statistics list every address and port that appeared, so look for ones you do not expect. Follow a stream on an H T T P packet to read the actual request and response in plain text. The I O graph shows traffic volume over time, where spikes can indicate automated scanning, data exfiltration or denial of service. And the flow graph shows the order of the packets. If you need a refresher on any technique, open the runbook you built in Lab 3.2. That is exactly what it is for. A good runbook means you never have to relearn a tool from scratch.

### Key Terms
- Data exfiltration: data leaving a network without permission.
- Anomaly: traffic that does not fit the established pattern.

### Think About This
1. Which technique would catch an unexpected host first?
2. Why does a spike on the I O graph need explaining?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 14: Flow Graph and the Big Question

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-09-flow-graph.png

### Card content
- `kicker`: "ep 3"
- `title`: "Flow Graph and the Big Question"
- `subhead`: "Sequence, then judgment"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "End with an answer for the client."
- `lead`: "The flow graph shows handshakes and timing. Your analysis has to answer her question."
- (bullets below)

### Bullets
- The flow graph is a ladder of packets between hosts.
- It shows handshakes, negotiations and timing.
- Pick your most significant finding and annotate it.
- Answer clearly: escalate, or stand down?

### Video Script
The flow graph draws the packets as a ladder between hosts. It is useful for understanding handshakes, encryption negotiations and the timing of a conversation. Capture it as your last technique. Then do the part that matters most. Choose the most significant security finding you discovered, capture it, and annotate what makes it a finding. Your analysis has to end in an answer to Jennifer's question: is this traffic normal, are there indicators of compromise, and should she escalate or stand down? A set of screenshots is not an answer. Your reasoning is.

### Key Terms
- Flow graph: a diagram of packets exchanged between hosts, in order.
- Annotation: a note marking what in a capture matters and why.

### Think About This
1. What would make you recommend escalating?
2. Why is a screenshot alone not an answer?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 15: Classify Your Findings

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Classify Your Findings"
- `subhead`: "A tiered discovery framework"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Rate every finding so the client can prioritize."
- `lead`: "Four tiers, from active compromise down to expected patterns."
- (bullets below)

### Bullets
- Critical: active compromise, data exfiltration or malware control.
- High: exposed credentials or unencrypted data.
- Medium: unusual patterns or misconfigurations.
- Low: expected patterns and baseline documentation.

### Video Script
Classify every finding with the tiered framework on the sheet. Critical means immediate action: active compromise, data exfiltration, or malware command and control. High means significant risk, such as exposed credentials or unencrypted data. Medium means a notable concern, such as unusual patterns or misconfigurations. Low is informational: expected patterns and baseline documentation. The point of a tier is to let the client prioritize. A finding with no tier, or every finding at the same tier with no reasoning, does not tell Jennifer where to spend her limited time. Carry the tiers straight into your report, where findings are ordered by severity, highest first.

### Key Terms
- Tier: a severity level used to rank findings.
- Command and control: the channel an attacker uses to direct compromised machines.

### Think About This
1. What distinguishes a High finding from a Medium one?
2. Why order findings by severity in the report?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 16: Part I, the Internal Packet

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Part I: The Internal Packet"
- `subhead`: "Justify your time, enable your work to be repeated"
- `section_kicker`: "CHECKPOINT 4A"
- `card_heading`: "Part I proves the work happened and can be repeated."
- `lead`: "It stays inside your firm: your hours, your methods, and an honest look at what you learned."
- (bullets below)

### Bullets
- Timesheet: Labs 3.1 and 3.2 as training, this packet as billable.
- Runbook: one man-page style entry per tool across all three assignments.
- Each entry shows what you ran, what came back and what you did next.
- Reflection: three honest parts, and A I use disclosed.

### Video Script
Checkpoint four is compiling the packet, starting with Part one. The timesheet covers all three assignments in the module. Labs 3.1 and 3.2 are logged as internal training, and this packet is client billable. Every line needs a date, a specific activity and hours, and "did lab" is not an entry. The runbook has one manual page style entry for each tool you used across the module, including the traffic analyzer, the name lookup, the remote connection tool, the header request tool and the online subnet calculator. Each entry says what the tool is for, which options you used, how you used it on this engagement, what came back with a screenshot reference, and what you did with the result. The test is whether a colleague could reproduce your engagement three months from now. The analyst reflection has three parts: a self audit of where your time went, a professional reflection on what you would do differently, and an A I methodology reflection. Be specific. Honest reflection earns credit. Filler does not.

### Key Terms
- Timesheet: a record of hours worked, separated by billable and non-billable time.
- Man page: a tool's reference manual page, the model for your runbook entries.

### Think About This
1. Why separate training hours from client billable hours?
2. What would you do differently next time, specifically?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 17: Part II, the Client Deliverable

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Part II: The Client Deliverable"
- `subhead`: "Written for the person who decides"
- `section_kicker`: "CHECKPOINT 4B"
- `card_heading`: "Part II ties every finding to business risk."
- `lead`: "The executive summary is the page the CISO reads first, and it has a one page limit."
- (bullets below)

### Bullets
- Executive summary: one page, risk posture, findings by severity, top recommendations.
- Findings: numbered, severity-ordered, with evidence and business impact.
- Risk analysis and prioritized, feasible recommendations.
- At least ten references, each cited in the text.

### Video Script
Part two is the client deliverable, and it is written for Jennifer Walsh, not for a technical peer. The executive summary has a hard limit of one page: the overall risk posture, a count of findings by severity, and the top two or three recommendations framed in business terms, with no first person and no command output. Every line should tie to patient trust, health privacy exposure, or keeping operations running. The methodology tells her how you worked and what was in scope. Findings are numbered, most severe first, each with a severity, the affected hosts, the packet evidence, and the impact in business terms. The risk analysis explains why each finding matters to this client, with real reasoning for each one. Recommendations are prioritized, from Monday morning fixes to next quarter's budget items, and they have to be realistic for a team with limited capacity. You also need at least ten references, and the textbook is not one of them. Standards documents, manual pages and vendor documentation all count.

### Key Terms
- Severity: a rating of how serious a finding is, from critical down to informational.
- Reference: an outside source cited in your text that supports a claim.

### Think About This
1. How would you explain one finding to a reader who does not know the tool?
2. Why must recommendations fit the client's capacity?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 18: Go Duck Hunting

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Go Duck Hunting"
- `subhead`: "Clear every duck before you submit"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Every duck is a spot you must clear."
- `lead`: "Replace it if you need it. Delete it if you do not."
- (bullets below)

### Bullets
- Search the document for the duck and take them one at a time.
- Replace each with your real work, or delete it if it does not apply.
- Delete the duck hunt box itself, between the table of contents and Part I.
- When the search finds no more ducks, you are done.

### Video Script
Checkpoint five starts with a duck hunt. Every duck in your template marks a spot you have to clear before you submit. Replace it if you need it. Delete it if you do not. Search the document for the duck, and take them one at a time. For each one, either replace the duck and the placeholder text or image beside it with your real work, or delete it, like an unused timesheet row or an optional item. The box of instructions between the table of contents and Part one is itself scaffolding, so it has a duck too, and you delete the whole box before you submit. When the search finds no more ducks, you are done. A duck left in a submitted packet means that part was not finished, and a client would read it the same way.

### Key Terms
- Placeholder: template text or an image meant to be replaced or removed before submission.
- Scaffolding: material that helped you build the packet and does not belong in the final one.

### Think About This
1. Which ducks will you replace, and which will you delete?
2. Why does the instruction box get deleted too?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 19: Clean Up and Submit

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Clean Up and Submit"
- `subhead`: "Then refresh everything Word computes"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Strip out the scaffolding and refresh the machinery."
- `lead`: "After the duck hunt, make Word refresh what it computes for you."
- (bullets below)

### Bullets
- Refresh every field, then rebuild the whole table of contents.
- Check your abc123 survived in the document properties.
- Check that the table of contents matches the Navigation Pane.
- Look at every screenshot at full size.

### Video Script
After the duck hunt, refresh every field in the document, then rebuild the entire table of contents, not just the page numbers, because updating only the page numbers leaves a section list that describes a document you no longer have. Read the Navigation Pane top to bottom and compare it with the table of contents. They should agree. Click through your figure references to make sure they point at the right picture, and look at every screenshot at full size to make sure it is readable. Check that your A B C one two three survived in the document properties. Make the field refresh the last thing you do before saving. Every one of these problems is avoidable, and none of them is about security.

### Key Terms
- Field: a piece of content Word computes for you, such as a table of contents or a figure number.
- Placeholder: template text meant to be replaced before submission.

### Think About This
1. Which leftover would a client notice first?
2. Why make the field refresh the last step?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 20: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Required Screenshots"
- `subhead`: "Hostname visible wherever it can be"
- `columns`: "File | What it shows"

### Rows
1. `20-azure-ssh-connection.png` | The S S H login, hostname in the prompt
2. `21-certificate-warning.png` | The browser warning, before you accept it
3. `22-curl-header-comparison.png` | The plain and secure responses compared
4. `23-nginx-server-config.png` | The web server configuration
5. `24-protocol-hierarchy-verification.png` | S S H, H T T P and T L S all present
6. `25-protocol-distribution.png` | The protocol breakdown with percentages
7. `26-endpoint-statistics.png` | Every address and port in the capture
8. `27-tcp-stream.png` | A followed H T T P stream, read in plain text
9. `28-io-graph.png` | Traffic volume over time
10. `29-flow-graph.png` | The packet ladder between hosts
11. `30-notable-finding.png` | Your most significant finding, annotated

### Video Script
Here is this packet's evidence list. Eleven captures, numbered twenty through thirty, and they continue the numbering from the two training labs, so your Module three folder should run from one to thirty. Every one is listed, so check yours against it for gaps. The connection, the header comparison and the server configuration are terminal captures, and they must show your hostname. The only captures that do not need it are the ones where it cannot appear, such as Wireshark windows on your host and browser windows. Twenty five through twenty nine are one capture for each Lab 3.2 technique, and the sheet lets you reuse your protocol breakdown for twenty five if it has enough detail. Thirty is your most significant finding, annotated. Put each capture inline in your document, next to the text that refers to it. The minimum requirements on the sheet list everything the packet must include, including the captures from Labs 3.1 and 3.2. Screenshots uploaded separately in Canvas are not in your packet and do not count.

### Key Terms
- None.

### Think About This
1. Which capture would you forget until the end?
2. Which capture is the one the whole report rests on?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 21: Submitting EP 3

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "Submitting EP 3"
- `subhead`: "One file, the right file, in time"

### Callouts
1. `ONE FILE` | A single Word document | Part I then Part II in one .docx. No PDF, and no separate files.
2. `RIGHT FILE` | Open what you submitted | Check it in Canvas: your finished packet, not the assignment sheet, the blank template or an earlier lab.
3. `EARLY` | Submit early | At least ten minutes before the deadline, even if it is not perfect. Submissions are unlimited.

### Video Script
Three things before you finish. First, submit a single Word document with Part one and Part two in it, in that order, to the Module 3 Engagement Packet assignment in Canvas. A PDF will not be accepted, and neither will separate files. Second, after you submit, open what you submitted in Canvas and confirm that it is the right file: your finished packet, not the assignment sheet, the blank template, or an earlier lab's packet. Third, submit at least ten minutes early, even if it is not perfect, because submissions are unlimited and a seventy beats a zero.

### Key Terms
- None.

### Think About This
1. What would you check first in Canvas?
2. Why submit before the last few minutes?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html

---

## Slide 22: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ep 3"
- `title`: "What's Next"
- `subhead`: "Module 4 changes client and focus"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you work with passwords."
- `philo_body`: "Module 4 turns to password security for a new client, with John the Ripper and Hashcat."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-3-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
After this packet you have finished Module three. Next is Module four, where you shift to password security with a different client. You will use John the Ripper and Hashcat to crack Windows and Linux password hashes, then document findings and remediation recommendations. The Gulf Coast work shows the purple team idea well: the same analysis tells an attacker what can be learned and tells a defender what to monitor. The module three help channel on Discord is the main place to ask for help until then. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What does the same traffic tell an attacker and a defender?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_3_Network_Analysis_Engagement.html
