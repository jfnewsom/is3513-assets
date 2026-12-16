# M1-L2 Slide Guide: Lab 1.2 Reconnaissance Tool Exploration

**Deck ID:** M1-L2
**Title:** Module 1 • Lab 1.2: Reconnaissance Tool Exploration
**Source structure:** Outline approved 2026-12-02 (warning slide kept per John; Required Screenshots table slide added to match the Lab 1.1 shape, so 12 slides, one video)
**Source content:** pages/labs/json/lab1_2_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 8 minutes narrated (the lab's own time guide is 90 to 120 minutes of student work)
**Last updated:** 2026-12-02

**Conventions.** Kicker on every slide is `lab 1.2`. Professor voice, no character or client named, no em-dashes. Commands are never read aloud and none appears on a slide: the assignment sheet owns them. Acronyms and IDs are spelled with spaces in the Video Script (S M B, H T T P, A B C one two three) so ElevenLabs reads the letters; on-slide text collapses them. Tool names are spoken as words; `pronunciation.json` already covers nmap, dirb, nikto and enum4linux, and does NOT yet cover netcat, searchsploit or SMB, so check those three in the pronunciation test before the narration run. The title slide's notes are only the opening line. Slide 10 uses the table layout. Sources live only in this guide, as a Source line under each slide. Nothing is printed on the slides and nothing goes in the speaker notes. Where an outside page backs the slide the Source is that page, otherwise it is this lab's own page on the course site. Outside links were opened and checked on 12-02.

**Screenshot count.** Seven captures (08 to 14), per the lab JSON screenshot table and each checkpoint. Eight figures are filed: `fig-04b-dirb-finished.png` is the optional second image for the dirb slide. Step slides (4 to 9) use real screenshots, not clipart.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 1 • Lab 1.2: Reconnaissance Tool Exploration"

### Video Script
Welcome to Lab 1.2. In this lab you will work through six tools that nearly every security assessment starts with, and learn what each one tells you about a target.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_2_Reconnaissance_Tool_Exploration.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab12-02-recon-toolbox.png (see M1-L2_image_prompts.md)

### Card content
- `kicker`: "lab 1.2"
- `title`: "What This Deck Covers"
- `subhead`: "Six tools, one workflow"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Discover, identify, research."
- `lead`: "Attackers use these tools to map a target. Defenders use the same tools to audit their own exposure."
- (bullets below)

### Bullets
- Scan a target and read what its services announce.
- Find hidden web content and scan for known weaknesses.
- Understand SMB enumeration and research public exploits.
- Document each tool so another analyst could repeat your steps.

### Video Script
This lab is reconnaissance training. You will use six tools, and together they follow one workflow: discover what is there, identify what it is, and research what is known about it. The important point is that both sides use these tools the same way. A red team runs them to map a target, and a blue team runs them against its own systems to see what an attacker would see. The difference is authorization and intent, not the tools. The lab's own time guide runs from ninety to one hundred twenty minutes. Document as you go, because in Engagement Packet one you will apply these skills on a real client engagement, and your notes should be good enough that someone else could reproduce what you did.

### Key Terms
- Reconnaissance: gathering information about a target before doing anything to it.
- Attack surface: everything about a system that an attacker can reach or learn.

### Think About This
1. Why would a defender run an attacker's tools against their own network?
2. What makes your notes good enough for someone else to repeat them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_2_Reconnaissance_Tool_Exploration.html

---

## Slide 3: Your Authorized Targets

**Layout:** warning
**Image:** none

### Card content
- `kicker`: "lab 1.2"
- `title`: "Your Authorized Targets"
- `subhead`: "Two targets, nothing else"
- `banner`: "AUTHORIZED TARGETS ONLY"
- `banner_line`: "Learning is not a legal defense."
- `rule_kicker`: "THE RULE"
- `rule_oneliner`: "Permission makes a scan legal, not good intentions."
- `rule_body`: "The Computer Fraud and Abuse Act does not care that you were learning. If a system is not on the list, you do not have permission, and asking first costs about five minutes."

### Bullets
- The Nmap project's own practice target, scanme.nmap.org.
- The NEXUS training range, a server you run on your own VM.
- Anything else: ask first.

### Video Script
Before the first scan, one rule. Scanning a system you have no permission to scan can be a federal crime, and the Computer Fraud and Abuse Act does not make an exception for students. This lab gives you exactly two authorized targets. The first is the practice machine the Nmap project publishes for exactly this purpose. The second is the NEXUS training range, a practice web server that you run yourself on your own virtual machine. Nothing else. Not a roommate's laptop, not your employer's network, not a site that looked interesting. If you want to test something that is not on the list, ask first. Asking takes about five minutes, and it is the habit that separates a professional from a defendant.

### Key Terms
- Authorization: explicit permission to test a specific system.
- Computer Fraud and Abuse Act: the main federal law covering unauthorized access to computers.

### Think About This
1. What is the cheapest way to confirm you are allowed to scan something?
2. Why does intent not change the answer?

**Source:** https://www.law.cornell.edu/uscode/text/18/1030

---

## Slide 4: nmap: Network Scanning

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-nmap-version.png (fig-02-nmap-scripts.png available as the second)

### Card content
- `kicker`: "lab 1.2"
- `title`: "nmap: Network Scanning"
- `subhead`: "See what a target is running"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "A version scan names what is listening."
- `lead`: "Nmap is the industry-standard scanner, used by attackers to map networks and by defenders to see what attackers see."

### Bullets
- Version detection names the software behind each open port.
- Default scripts add detail a plain scan leaves out.
- Compare the two outputs and note what the scripts added.
- Two screenshots come out of this checkpoint.

### Video Script
Checkpoint one is nmap. A port scan tells you that something is listening. A version scan tells you what that something is, down to the software and version, and that is the detail that makes vulnerability research possible. You will run a version scan, then a default script scan, and compare them. The scripts extend nmap from a port scanner into an information gathering tool, so look for what the second scan shows that the first one did not. Type each command exactly as it appears in the assignment sheet, or copy and paste it. One check before you trust your results: read the address at the very top of the report. If it begins with one twenty seven, your network's name lookup sent you back to your own machine, and you scanned yourself instead of the target. The sheet explains the fix.

### Key Terms
- Port: a numbered doorway a service listens on.
- Version detection: probing a service to learn its software and version.

### Think About This
1. Why does a version string matter more than an open port alone?
2. What would a defender see in their logs from this scan?

**Source:** https://nmap.org/book/man-version-detection.html

---

## Slide 5: netcat: Banner Grabbing

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-03-netcat-banner.png

### Card content
- `kicker`: "lab 1.2"
- `title`: "netcat: Banner Grabbing"
- `subhead`: "Ask the service directly"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "A banner is what a service says about itself."
- `lead`: "Connecting by hand confirms your scanner's results and shows details automated tools can miss."

### Bullets
- Connect straight to a service port and read what it announces.
- Banners often include the software name and version.
- Some services stay silent until you send them something.
- One screenshot of the banner.

### Video Script
Checkpoint two is netcat, often called the Swiss Army knife of networking. Here you skip the scanner and connect to a service yourself. Many services introduce themselves the moment you connect, and that introduction, the banner, can include the software and its version. You will read one from the secure shell service, then try a web server, which will not say anything until you send it a request. That is normal: some services wait for you to speak first. This is a manual way to confirm what nmap told you, and sometimes it shows details the automated scan missed. On Kali, the command may actually be ncat. Both work the same way here, and the sheet says so.

### Key Terms
- Banner: the text a service shows when you connect to it.
- Information disclosure: a system revealing more about itself than it needs to.

### Think About This
1. How could an administrator hide or change a banner?
2. Why confirm a scanner's result by hand?

**Source:** https://nmap.org/ncat/guide/ncat-usage.html

---

## Slide 6: dirb: Directory Discovery

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-04-dirb-results.png (fig-04b-dirb-finished.png optional second)

### Card content
- `kicker`: "lab 1.2"
- `title`: "dirb: Directory Discovery"
- `subhead`: "Not linked does not mean not there"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Unlinked pages can still be reachable."
- `lead`: "Dirb tries thousands of common names to find content a site never links to."

### Bullets
- Your target is the NEXUS training range, running on your own VM.
- Found, forbidden and missing pages answer differently.
- A forbidden response is a finding, not a failure.
- Stop it after several results and capture the output.

### Video Script
Checkpoint three is dirb. Web applications often have admin panels, backup files, or development folders that no page links to. Dirb finds them by brute force: it tries thousands of common names from a word list and reports which ones the server answers for. This is your first checkpoint on the NEXUS training range, which you start on your own virtual machine using the Docker you installed in Lab 1.1. Pay attention to the different response codes. A page that exists, a page that is forbidden, and a page that is missing all answer differently, and a forbidden response is still useful, because it proves the path is really there, which a missing one never does. Dirb tests a great many names, so you do not have to wait for it to finish. Let it show several results, stop it, and capture the output.

### Key Terms
- Brute force: trying many possibilities until something works.
- Response code: the number a web server returns to say what happened to your request.

### Think About This
1. Why is a forbidden response more informative than a missing one?
2. What could a defender do to make this scan less useful?

**Source:** https://www.kali.org/tools/dirb/

---

## Slide 7: nikto: Vulnerability Scanning

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-05-nikto-results.png

### Card content
- `kicker`: "lab 1.2"
- `title`: "nikto: Vulnerability Scanning"
- `subhead`: "Candidates, not confirmed findings"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "A scanner finds candidates. You confirm them."
- `lead`: "Nikto checks a web server against known dangerous files and outdated versions."

### Bullets
- It scans the same range you started in the last checkpoint.
- Findings arrive as it works: server details, old software, risky files.
- It is loud: every request is logged and easy to detect.
- Verify by hand, then stop and remove the range.

### Video Script
Checkpoint four is nikto, a web server scanner that checks for known dangerous files, misconfigurations, and outdated software. It is quick at finding the low hanging fruit that attackers look for first. You will point it at the same training range you started for dirb, so you do not need to set anything new up. Two habits matter here. First, nikto is not stealthy. Every request it makes is logged and easy to spot, so on a real engagement you would only run it with permission and with the client expecting it. Second, nikto reports potential issues, not confirmed vulnerabilities, so you verify what it flags before you believe it. When the scan finishes, the sheet tells you how to stop and remove the range.

### Key Terms
- Vulnerability scanner: a tool that checks a system against a database of known weaknesses.
- False positive: a reported problem that is not actually there.

### Think About This
1. What is the difference between a scanner finding a possible issue and an issue being real?
2. Why does scan noise matter to a tester and to a defender?

**Source:** https://www.kali.org/tools/nikto/

---

## Slide 8: enum4linux: SMB Enumeration

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-06-enum4linux-help.png

### Card content
- `kicker`: "lab 1.2"
- `title`: "enum4linux: SMB Enumeration"
- `subhead`: "Learn the tool before you need it"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Windows networks run on SMB, and SMB talks."
- `lead`: "This checkpoint is documentation only. You will use the tool on a real target in EP 1."

### Bullets
- SMB is how Windows systems share files and printers.
- The tool can pull users, shares, groups and password policy.
- Review its help output and note what each option enumerates.
- One screenshot of the help output.

### Video Script
Checkpoint five is different, because this lab has no live S M B target. S M B, Server Message Block, is the protocol Windows networks use to share files and printers, and it is everywhere. Enum4linux asks an S M B server about itself and can return user names, shares, group memberships, and the password policy, which is exactly the information an attacker or an assessor wants. Today you will not run it against anything. You review the help output, learn what each option collects, and capture it for your runbook. In Engagement Packet one you will use it against a real target, so take the time to understand what each option does now.

### Key Terms
- SMB: Server Message Block, the protocol Windows uses for file and printer sharing.
- Enumeration: listing what a system exposes, such as users and shares.

### Think About This
1. Why would a user list be valuable to an attacker?
2. What does a password policy tell you about a target?

**Source:** https://www.kali.org/tools/enum4linux/

---

## Slide 9: searchsploit: Exploit Research

**Layout:** concept
**Image:** NEW: lab12-09-version-to-exploit.png (see M1-L2_image_prompts.md); REAL SCREENSHOT fig-07-searchsploit-apache.png goes in the lab sheet, not here

### Card content
- `kicker`: "lab 1.2"
- `title`: "searchsploit: Exploit Research"
- `subhead`: "From a version to a research list"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "A version number becomes a list of known problems."
- `lead`: "Searchsploit searches a local copy of the Exploit Database, so it works without a connection."

### Bullets
- Update the local database before you search.
- Search by software and version to narrow thousands of results.
- Note the exploit titles, types and file paths.
- A listing is not a guarantee: many exploits need specific conditions.

### Video Script
Checkpoint six closes the workflow. Once you know what software a target runs, you need to learn whether public exploits exist for it. Searchsploit searches a local copy of the Exploit Database, the largest public archive of exploits and vulnerable software, so it works even offline. Update the database first. A search for just the software name returns thousands of results, so add the version to narrow it, which is why the version strings from the earlier checkpoints matter. Read the titles, types and paths, and remember that a result is a lead, not a guarantee. Many exploits only work under specific conditions, and you should read the code before you ever try one.

### Key Terms
- Exploit: code or a technique that takes advantage of a vulnerability.
- Exploit Database: a public archive of exploits and vulnerable software.

### Think About This
1. Why does the version number change your search results so much?
2. Why read an exploit's code before running it?

**Source:** https://www.exploit-db.com/searchsploit

---

## Slide 10: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 1.2"
- `title`: "Required Screenshots"
- `subhead`: "Your hostname visible in every terminal one"
- `columns`: "File | What it shows"

### Rows
1. `08-nmap-version.png` | nmap version scan results
2. `09-nmap-scripts.png` | nmap default script scan results
3. `10-netcat-banner.png` | netcat SSH banner
4. `11-dirb-results.png` | dirb discovered directories
5. `12-nikto-results.png` | nikto scan output
6. `13-enum4linux-help.png` | enum4linux help
7. `14-searchsploit-apache.png` | searchsploit results

### Video Script
Here is the evidence list for Lab 1.2. Seven captures, numbered eight through fourteen, named exactly as shown, one or two for each checkpoint. Your hostname has to be visible in the terminal ones. These go directly into your Engagement Packet, so save each one as you go instead of hunting for them later.

### Key Terms
- None.

### Think About This
1. Which capture is easiest to forget at the time?
2. Where will you save them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_2_Reconnaissance_Tool_Exploration.html

---

## Slide 11: Submitting Lab 1.2

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "lab 1.2"
- `title`: "Submitting Lab 1.2"
- `subhead`: "Check the captures, then take the quiz"

### Callouts
1. `CAPTURES` | Check every screenshot | Your hostname is visible in the terminal ones, and each image is clear and readable.
2. `EVIDENCE` | Keep them together | Save all seven in your Module 1 screenshots folder. They go into your Engagement Packet.
3. `QUIZ` | Keep the VM running | Take the Lab 1.2 Quiz in Canvas. Questions ask about specific outputs you should have seen.

### Video Script
Three things to confirm before you finish. First, check each screenshot: your hostname is visible in the terminal ones, and every image is clear enough to read. Second, keep all seven together in your Module 1 screenshots folder, because they go into your Engagement Packet. Third, take the quiz in Canvas, and keep your virtual machine running while you do, because the questions ask about specific outputs you should have seen.

### Key Terms
- None.

### Think About This
1. Which capture would you re-check first?
2. How will you know you have all seven?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_2_Reconnaissance_Tool_Exploration.html

---

## Slide 12: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 1.2"
- `title`: "What's Next"
- `subhead`: "EP 1 puts these tools to work"
- `philo_kicker`: "PRACTICE, THEN APPLY"
- `philo_heading`: "The next step is a real client engagement."
- `philo_body`: "Use what these six tools taught you, and keep your notes good enough for someone else to follow."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-1-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Engagement Packet one, where you apply these tools on a real client engagement. The skills from this lab are the first phase of that work, and so are the notes you keep. The module one help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What will you review before you start the engagement?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_2_Reconnaissance_Tool_Exploration.html
