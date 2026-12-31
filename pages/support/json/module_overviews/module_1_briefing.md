## The client

Brazos Financial Group is a wealth management firm in Dallas. They manage 2.8 billion dollars and employ about 450 people. In six months the SEC examines their cybersecurity.

Our contact is Ray Jimenez, their Chief Technology Officer.

@ray-jimenez|Ray Jimenez|CTO, Brazos Financial Group|I need ammunition for my budget presentation to the board. Find what an attacker could discover about us without insider access. The more concerning, the stronger my case.

@ray-jimenez|Ray Jimenez|CTO, Brazos Financial Group|I've got a list of 50 things to fix and budget for 10. Help me pick the right 10.

Listen to that second one. Ray doesn't need the longest list you can produce. He needs you to tell him what matters and why.

## What we owe him

An external reconnaissance assessment. Reconnaissance means finding out what is exposed: which services are listening, what software and versions they run, what folders and file shares answer to a stranger, and which known vulnerabilities go with what you found.

You deliver it as one Word document called an Engagement Packet. You have three jobs to get through before you write it.

## Ground rules before you touch anything

You scan only what you're authorized to scan. In this module that is scanme.nmap.org, a practice range on your own virtual machine, and the Brazos container on your own computer. Nothing else. Not your roommate, not the campus network, not a website you're curious about. The same command is a job or a crime depending on permission.

## Lab 1.0: Document Standards (about 55 to 85 minutes)

@maya-rodriguez|Maya Rodriguez|Senior Penetration Tester, NEXUS Security|Nobody outside this building sees your terminal. They see the report.

You start by checking that your computer can carry this course: memory, free disk, processor type, and on Windows, whether virtualization is turned on. Do that first. If there's a problem, you want to know while there is time to fix it.

Then you practice on a sandbox document: heading styles and the Table of Contents, automatic captions, cross-references, Word's citation manager, and document properties. You'll repair five planted faults. Use desktop Word, not Word for the web or Google Docs.

The sandbox is never submitted. The grade is the Canvas quiz, with unlimited attempts, so take the 100.

## Lab 1.1: Kali Environment Setup (about 85 to 140 minutes)

This builds the workstation you'll use all term. Kali Linux, running in a virtual machine.

You choose the hypervisor that fits your computer, with help from an AI assistant. No preference? VirtualBox is free. Whatever you pick, the machine needs:

- the installer that matches your processor: amd64 for Intel or AMD, arm64 for Apple silicon
- at least 4 gigabytes of memory, 8 if you can spare it
- 2 or more processor cores
- an 80 gigabyte disk that grows as it fills
- NAT networking, which some hypervisors call Shared Network
- your abc123 as both the VM name and the hostname

Give the download room. It's large. Then you install Kali, install Docker, and verify your tools.

Your abc123 matters more than anything else on that list. It shows in your terminal prompt, and it is how a screenshot proves the work is yours.

This lab is screenshots 01 through 07. Save them in one folder, Module1_Screenshots. There is a Canvas quiz that asks about your own output, so keep the VM running while you take it.

## Lab 1.2: Reconnaissance Tool Exploration (about 90 to 120 minutes)

Six tools. Learn what question each one answers.

- **nmap:** what ports are open, and what is running on them? You'll run a version scan and a default script scan.
- **netcat:** what does the service say about itself when you connect? That's banner grabbing.
- **dirb:** what directories does the web server have that nobody linked to?
- **nikto:** what is misconfigured or out of date on that web server?
- **enum4linux:** what will the file sharing service tell a stranger about users and shares?
- **searchsploit:** is there a public exploit for that version?

You practice on scanme.nmap.org and on the NEXUS training range, a small web server you start with Docker inside your own VM. Some scans take several minutes. Let them finish.

This lab is screenshots 08 through 14, and it has its own Canvas quiz. As you go, write yourself notes on each tool: the flags you used, why, and what came back. That becomes your Runbook.

## EP 1: the engagement (about 4 to 5 hours)

Now we work for Ray.

**Set up the document first.** Download the Engagement Packet template from the EP 1 page. Open it in desktop Word, turn on the Navigation Pane, set your name and your abc123 in the document properties, and fill in the cover page.

**Stand up the target.** You'll pull the Docker image jfnewsom/brazos-financial and run it on your own machine with the ports mapped: web on 80 and 443, SSH on 22, file sharing on 139, 445 and 137, and an alternate web port on 8443. Copy the run command from the page exactly. Then give it about 30 seconds before you scan, or everything will look closed.

**Run all six tools.** Start with a full nmap scan of localhost and let the results steer the rest. Grab a banner. Run dirb and nikto against the web service and enum4linux against the file sharing. Search the versions you found. Don't stop at the obvious: check the odd port and read the page source. These are screenshots 15 through 21.

If you find sensitive files, prove you could reach them and leave them where they are. A directory listing is evidence. A copy of the client's data is a problem.

## The packet

One .docx file, two parts.

**Part I is for us, and it's 40 percent.** A timesheet with Labs 1.1 and 1.2 logged as internal training and EP 1 as billable to Brazos. A Runbook with an entry for every tool. An honest Analyst Reflection, including how you used AI.

**Part II is for Ray, and it's 60 percent.** Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

- The **Executive Summary** is one page at most, written for a board member. No command output.
- Each **Finding** gets a number, a title, a severity, the affected service, and evidence.
- **Risk Analysis** weighs likelihood against impact for a financial firm. Answer "so what?" for every finding.
- **Recommendations** separate what Ray fixes Monday morning from what he budgets for next quarter.

## Where people lose points

- Fewer than 20 qualifying screenshots. Qualifying means readable, from this module, showing your abc123, and placed next to the text that mentions it. Labs 1.1 and 1.2 and EP 1 give you 21 between them, so you have one to spare.
- Fewer than 10 references, in APA format, each one cited in the text. The textbook doesn't count.
- A leftover duck. The template marks its placeholders with ducks, and one survivor costs 10 percent.
- A hand-typed Table of Contents, figure numbers or reference list. Let Word build them, then update every field before you submit.
- A PDF. Word format only, or it earns zero.

After you upload, open the file in Canvas and make sure it's the right one. Submit early. You can replace it until the deadline, and late work is not accepted.

This first packet is the only one you can revise and resubmit, as long as your first try was complete. Use that. It's how you learn what I'm looking for.

## AI, and help

AI can explain a flag, troubleshoot an error or proofread. It does not write your report or fake your evidence. It's a tutor, not a ghostwriter.

When you're stuck: post in #module-1-help on Discord, email me for anything private, book a one-on-one, or come to the Tuesday drop-in at 6:00 p.m. Central.

## Your first move

Open Lab 1.0 and check your computer. The assignment pages have every command, and the walkthrough videos go step by step if you want more help.

## Action items

1. **Check your computer:** memory, free disk, processor type, and virtualization on Windows.
2. **Lab 1.0:** practice on the sandbox document, then take the Canvas quiz.
3. **Lab 1.1:** build your Kali VM, install Docker, capture screenshots 01 through 07, and take the Canvas quiz.
4. **Lab 1.2:** run the six tools on authorized targets, capture screenshots 08 through 14, write your tool notes, and take the Canvas quiz.
5. **EP 1 setup:** download the template, set the document properties, and fill in the cover page.
6. **EP 1 engagement:** start the Brazos container, run all six tools, and capture screenshots 15 through 21.
7. **Write the packet:** internal section for us, client deliverable for Ray.
8. **Check and submit:** 20 screenshots, 10 references, no ducks, fields updated, Word format. Upload early, then open the file in Canvas to confirm it.

Log your hours as you go. They all land on the EP 1 timesheet.
