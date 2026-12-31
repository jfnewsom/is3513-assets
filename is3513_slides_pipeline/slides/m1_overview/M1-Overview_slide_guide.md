# Module 1 Overview (video briefing)

Source: pages/support/json/module_overviews/module_1_briefing.md

## Slide 1: Module 1
**Layout:** title
### Card content
- `course_id`: "IS3513"
- `course_name`: "Module 1 Overview"
- `subtitle`: "Threat Intelligence and Reconnaissance for Brazos Financial Group"
### Video Script
Welcome to Module 1. This is your kickoff briefing. We have a new client, and by the end of this video you'll know what they need, what we owe them, and how you're going to get ready. There's a list of action items at the end.

## Slide 2: The client
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "Brazos Financial Group"
- `subhead`: "Wealth management in Dallas"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "Who we're working for"
- `lead`: "An SEC cybersecurity examination is six months out."
- `art`: "art/web/pg-module-1.webp"
### Bullets
- Manages $2.8 billion
- About 450 employees
- Contact: Ray Jimenez
- Chief Technology Officer
### Video Script
Brazos Financial Group is a wealth management firm in Dallas. They manage 2.8 billion dollars and employ about 450 people. In six months the S E C examines their cybersecurity. Our contact is Ray Jimenez, their Chief Technology Officer.

## Slide 3: In Ray's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Ray's words"
- `subhead`: "Ray Jimenez, CTO, Brazos Financial Group"
- `section_kicker`: "WHAT HE NEEDS"
- `card_heading`: "Ammunition for the board"
- `lead`: "“I've got a list of 50 things to fix and budget for 10. Help me pick the right 10.”"
- `art`: "headshots/ray-jimenez.png"
### Bullets
- He is asking the board for budget
- He wants the view from outside
- What matters, and why
### Video Script
Here's Ray. [ray] I need ammunition for my budget presentation to the board. Find what an attacker could discover about us without insider access. The more concerning, the stronger my case. [john] And then this. [ray] I've got a list of 50 things to fix and budget for 10. Help me pick the right 10. [john] Listen to that second one. Ray doesn't need the longest list you can produce. He needs you to tell him what matters, and why.

## Slide 4: What we owe him
**Layout:** concept
### Card content
- `kicker`: "scope"
- `title`: "What we owe him"
- `subhead`: "An external reconnaissance assessment"
- `section_kicker`: "THE DELIVERABLE"
- `card_heading`: "What is exposed?"
- `lead`: "Delivered as one Word document: the Engagement Packet."
### Bullets
- Which services are listening
- What software and versions they run
- What folders and file shares answer a stranger
- Which known vulnerabilities go with them
### Video Script
What we owe him is an external reconnaissance assessment. Reconnaissance means finding out what is exposed: which services are listening, what software and versions they run, what folders and file shares answer to a stranger, and which known vulnerabilities go with what you found. You deliver it as one Word document called an Engagement Packet. You have three jobs to get through before you write it.

## Slide 5: Ground rules
**Layout:** concept
### Card content
- `kicker`: "rules"
- `title`: "Authorized targets only"
- `subhead`: "Permission is the difference between a job and a crime"
- `section_kicker`: "GROUND RULES"
- `card_heading`: "You may scan these"
- `lead`: "Before you touch anything."
### Bullets
- scanme.nmap.org
- The practice range on your own virtual machine
- The Brazos container on your own computer
- Nothing else
### Video Script
Ground rules before you touch anything. You scan only what you're authorized to scan. In this module that is scanme.nmap.org, a practice range on your own virtual machine, and the Brazos container on your own computer. Nothing else. Not your roommate, not the campus network, not a website you're curious about. The same command is a job or a crime, depending on permission.

## Slide 6: Lab 1.0
**Layout:** concept
### Card content
- `kicker`: "lab 1.0"
- `title`: "Document Standards"
- `subhead`: "About 55 to 85 minutes"
- `section_kicker`: "MAYA RODRIGUEZ, SENIOR PENETRATION TESTER"
- `card_heading`: "“They see the report.”"
- `lead`: "Check your computer first, then practice in desktop Word."
- `art`: "headshots/maya-rodriguez.png"
### Bullets
- Memory, disk, processor, virtualization
- Headings, captions, cross-references
- Citations and document properties
- Graded by the Canvas quiz
### Video Script
Lab 1.0 is Document Standards, about 55 to 85 minutes. Maya Rodriguez, our senior penetration tester, puts it this way: [maya] Nobody outside this building sees your terminal. They see the report. [john] You start by checking that your computer can carry this course: memory, free disk, processor type, and on Windows, whether virtualization is turned on. Do that first. If there's a problem, you want to know while there is time to fix it. Then you practice on a sandbox document: heading styles and the Table of Contents, automatic captions, cross-references, Word's citation manager, and document properties. You'll repair five planted faults. Use desktop Word, not Word for the web or Google Docs. The sandbox is never submitted. The grade is the Canvas quiz, with unlimited attempts, so take the 100.

## Slide 7: Lab 1.1
**Layout:** concept
### Card content
- `kicker`: "lab 1.1"
- `title`: "Kali Environment Setup"
- `subhead`: "About 85 to 140 minutes"
- `section_kicker`: "YOUR WORKSTATION"
- `card_heading`: "Kali Linux in a virtual machine"
- `lead`: "You choose the hypervisor. No preference? VirtualBox is free."
### Bullets
- amd64 for Intel or AMD, arm64 for Apple silicon
- 4 GB memory (8 if you can), 2 or more cores
- 80 GB disk that grows, NAT or Shared Network
- abc123 as both VM name and hostname
### Video Script
Lab 1.1 builds the workstation you'll use all term: Kali Linux, running in a virtual machine. It takes about 85 to 140 minutes. You choose the hypervisor that fits your computer, with help from an AI assistant. No preference? VirtualBox is free. Whatever you pick, the machine needs the installer that matches your processor, at least 4 gigabytes of memory, 8 if you can spare it, 2 or more processor cores, an 80 gigabyte disk that grows as it fills, and N A T networking, which some hypervisors call Shared Network. And your A B C one two three is both the VM name and the hostname.

## Slide 8: Lab 1.1 evidence
**Layout:** concept
### Card content
- `kicker`: "lab 1.1"
- `title`: "Build it, then prove it"
- `subhead`: "Screenshots 01 through 07"
- `section_kicker`: "YOUR EVIDENCE"
- `card_heading`: "Your abc123 is your proof"
- `lead`: "It shows in your terminal prompt."
### Bullets
- Install Kali, then Docker
- Verify your tools
- Save captures in Module1_Screenshots
- Keep the VM running for the quiz
### Video Script
Give the download room, because it's large. Then you install Kali, install Docker, and verify your tools. Your A B C one two three matters more than anything else on that list. It shows in your terminal prompt, and it is how a screenshot proves the work is yours. This lab is screenshots 01 through 07. Save them in one folder, Module1_Screenshots. There is a Canvas quiz that asks about your own output, so keep the VM running while you take it.

## Slide 9: Lab 1.2
**Layout:** two_column
### Card content
- `kicker`: "lab 1.2"
- `title`: "Six reconnaissance tools"
- `subhead`: "About 90 to 120 minutes, screenshots 08 through 14"
- `left_kicker`: "THE NETWORK"
- `left_heading`: "Ports and services"
- `right_kicker`: "THE DETAILS"
- `right_heading`: "Weak points"
### Left bullets
- nmap: what is open and running?
- netcat: what does the service say?
- dirb: what directories are unlinked?
### Right bullets
- nikto: what is misconfigured or old?
- enum4linux: which users and shares show?
- searchsploit: is there a public exploit?
### Video Script
Lab 1.2 is six tools, about 90 to 120 minutes. Learn what question each one answers. nmap asks what ports are open and what is running on them. You'll run a version scan and a default script scan. netcat asks what the service says about itself when you connect. That's banner grabbing. dirb finds directories on the web server that nobody linked to. nikto looks for what is misconfigured or out of date on that web server. enum4linux asks what the file sharing service will tell a stranger about users and shares. And searchsploit asks whether there is a public exploit for that version.

## Slide 10: Lab 1.2 practice
**Layout:** concept
### Card content
- `kicker`: "lab 1.2"
- `title`: "Practice before it counts"
- `subhead`: "Your notes become your Runbook"
- `section_kicker`: "WHERE YOU PRACTICE"
- `card_heading`: "Authorized training targets"
- `lead`: "Some scans take several minutes. Let them finish."
### Bullets
- scanme.nmap.org
- The NEXUS training range in your VM
- Note the flags, why, and what came back
- It has its own Canvas quiz
### Video Script
You practice on scanme.nmap.org and on the NEXUS training range, a small web server you start with Docker inside your own VM. Some scans take several minutes. Let them finish. This lab is screenshots 08 through 14, and it has its own Canvas quiz. As you go, write yourself notes on each tool: the flags you used, why, and what came back. That becomes your Runbook.

## Slide 11: EP 1 setup
**Layout:** structure
### Card content
- `kicker`: "ep 1"
- `title`: "The engagement"
- `subhead`: "About 4 to 5 hours, and now it's billable"
- `lead`: "Three moves, in this order."
### Cards
- FIRST | Set up the document | Template, desktop Word, Navigation Pane, properties, cover page
- THEN | Stand up the target | Run the Brazos container, then wait about 30 seconds
- THEN | Run all six tools | Screenshots 15 through 21
### Video Script
E P 1 is the engagement, about 4 to 5 hours. Now we work for Ray. Set up the document first. Download the Engagement Packet template from the E P 1 page, open it in desktop Word, turn on the Navigation Pane, set your name and your A B C one two three in the document properties, and fill in the cover page. Then stand up the target. You'll pull the Brazos container and run it on your own machine with its web, S S H and file sharing ports mapped. Copy the run command from the page exactly. Then give it about 30 seconds before you scan, or everything will look closed.

## Slide 12: EP 1 reconnaissance
**Layout:** concept
### Card content
- `kicker`: "ep 1"
- `title`: "Follow the evidence"
- `subhead`: "Let the results steer the next tool"
- `section_kicker`: "ON THE BRAZOS CONTAINER"
- `card_heading`: "Don't stop at the obvious"
- `lead`: "Start with a full nmap scan of localhost."
### Bullets
- Grab a banner; run dirb, nikto, enum4linux
- Search the versions you found
- Check the odd port and read the page source
- Prove access, and leave the data where it is
### Video Script
Run all six tools. Start with a full nmap scan of localhost and let the results steer the rest. Grab a banner. Run dirb and nikto against the web service and enum4linux against the file sharing. Search the versions you found. Don't stop at the obvious: check the odd port and read the page source. These are screenshots 15 through 21. If you find sensitive files, prove you could reach them and leave them where they are. A directory listing is evidence. A copy of the client's data is a problem.

## Slide 13: The packet
**Layout:** two_column
### Card content
- `kicker`: "packet"
- `title`: "One .docx, two parts"
- `subhead`: "40 percent for us, 60 percent for Ray"
- `left_kicker`: "PART I, 40%"
- `left_heading`: "Internal"
- `right_kicker`: "PART II, 60%"
- `right_heading`: "Client deliverable"
### Left bullets
- Timesheet: labs internal, EP 1 billable
- Runbook: an entry for every tool
- Analyst Reflection, including AI use
### Right bullets
- Executive Summary and Methodology
- Findings and Risk Analysis
- Recommendations and Appendix
### Video Script
The packet is one Word file in two parts. Part one is for us, and it's 40 percent: a timesheet with Labs 1.1 and 1.2 logged as internal training and E P 1 as billable to Brazos, a Runbook with an entry for every tool, and an honest Analyst Reflection, including how you used AI. Part two is for Ray, and it's 60 percent: Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

## Slide 14: Writing for Ray
**Layout:** policy
### Card content
- `kicker`: "packet"
- `title`: "Writing for Ray"
- `subhead`: "A board member has to follow it"
- `rules_kicker`: "PART II"
### Rules
- Executive Summary | One page at most, no command output
- Findings | Number, title, severity, service and evidence
- Risk Analysis | Likelihood against impact; answer "so what?"
- Recommendations | Monday morning versus next quarter
### Video Script
The Executive Summary is one page at most, written for a board member, with no command output. Each Finding gets a number, a title, a severity, the affected service, and evidence. Risk Analysis weighs likelihood against impact for a financial firm. Answer "so what?" for every finding. And Recommendations separate what Ray fixes Monday morning from what he budgets for next quarter.

## Slide 15: Where people lose points
**Layout:** policy
### Card content
- `kicker`: "points"
- `title`: "Where people lose points"
- `subhead`: "All of it is avoidable"
- `rules_kicker`: "CHECK BEFORE YOU SUBMIT"
### Rules
- 20 screenshots | Readable, your abc123, beside the text
- 10 references | APA, each cited; textbook does not count
- No ducks | One leftover duck costs 10 percent
- Let Word build it | Contents, figures, references, then update fields
- Word only | A PDF earns zero
### Video Script
Here's where people lose points. Fewer than 20 qualifying screenshots. Qualifying means readable, from this module, showing your A B C one two three, and placed next to the text that mentions it. The two labs and E P 1 give you 21 between them, so you have one to spare. Fewer than 10 references, in A P A format, each one cited in the text. The textbook doesn't count. A leftover duck. The template marks its placeholders with ducks, and one survivor costs 10 percent. A hand-typed Table of Contents, figure numbers or reference list. Let Word build them, then update every field before you submit. And a PDF. Word format only, or it earns zero.

## Slide 16: Submitting
**Layout:** concept
### Card content
- `kicker`: "submit"
- `title`: "Submit early, then check"
- `subhead`: "Late work is not accepted"
- `section_kicker`: "BEFORE THE DEADLINE"
- `card_heading`: "Open the file in Canvas"
- `lead`: "Confirm it is the right one."
### Bullets
- Replace it as often as you need until the deadline
- This packet alone can be revised and resubmitted
- Only if your first try was complete
### Video Script
After you upload, open the file in Canvas and make sure it's the right one. Submit early. You can replace it until the deadline, and late work is not accepted. This first packet is the only one you can revise and resubmit, as long as your first try was complete. Use that. It's how you learn what I'm looking for.

## Slide 17: Help
**Layout:** support
### Card content
- `kicker`: "help"
- `title`: "AI, and help"
- `subhead`: "A tutor, not a ghostwriter"
- `philo_kicker`: "AI"
- `philo_heading`: "Ask it to explain"
- `philo_body`: "Flags, errors and proofreading. Never your report or your evidence."
### Channels
- Discord | #module-1-help
- Email | Private matters only
- One-on-one | Book a time
- Drop-in | Tuesdays, 6:00 p.m. Central
### Video Script
Use AI to explain a flag, troubleshoot an error or proofread. It does not write your report or fake your evidence. It's a tutor, not a ghostwriter. When you're stuck, post in the module 1 help channel on Discord, email me for anything private, book a one-on-one, or come to the Tuesday drop-in at 6 p.m. Central. The assignment pages have every command, and the walkthrough videos go step by step if you want more help.

## Slide 18: Action items
**Layout:** two_column
### Card content
- `kicker`: "actions"
- `title`: "Your action items"
- `subhead`: "Log your hours as you go"
- `left_kicker`: "GET READY"
- `left_heading`: "Labs"
- `right_kicker`: "THEN DELIVER"
- `right_heading`: "EP 1"
### Left bullets
- Check your computer
- Lab 1.0, then the quiz
- Lab 1.1: screenshots 01 to 07, quiz
- Lab 1.2: screenshots 08 to 14, quiz
### Right bullets
- Set up the template
- Recon on Brazos: screenshots 15 to 21
- Write both parts of the packet
- Check, upload, confirm in Canvas
### Video Script
Your action items. Check your computer. Do Lab 1.0 and take its quiz. Build your Kali machine in Lab 1.1, with screenshots 01 through 07, and take the quiz. Run the six tools in Lab 1.2, with screenshots 08 through 14, write your tool notes, and take that quiz. Then set up your template, run your reconnaissance on Brazos with screenshots 15 through 21, write both parts of the packet, check it, upload it, and open it in Canvas to confirm. Log your hours as you go. They all land on the E P 1 timesheet. Your first move is Lab 1.0. Go check your computer.
