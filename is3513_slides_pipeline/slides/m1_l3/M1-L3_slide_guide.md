# M1-L3 Slide Guide: Engagement Packet 1 (Brazos Financial Reconnaissance Engagement)

**Deck ID:** M1-L3 (the folder, script and Video/ID stay M1-L3 per the locked "IDs and URLs do not change" rule; the on-slide name is Engagement Packet 1 / EP 1, never "Lab 1.3")
**Title:** Module 1 • Engagement Packet 1: Brazos Financial
**Source structure:** The approved 2026-05 outline (12 slides) reconciled to the current 6-checkpoint JSON. John chose 15 slides, one per checkpoint with CP4 split into Part I and Part II, on 2026-12-02. John also ruled 2026-12-02 that this deck MAY name Brazos Financial Group and its contact.
**Source content:** pages/labs/json/lab1_3_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 10 minutes narrated (the packet's own time guide is 4 to 5 hours of student work)
**Last updated:** 2026-12-02

**Conventions.** Kicker on every slide is `ep 1`. Professor voice. The client, Brazos Financial Group, and its technology executive Ray Jimenez may be named (ruled 2026-12-02); no mentor or other character is named. No em-dashes. Commands are never read aloud and none appears on a slide: the assignment sheet owns them. Acronyms and IDs are spelled with spaces in the Video Script (S M B, abc one two three) so ElevenLabs reads the letters; on-slide text collapses them. netcat, searchsploit and SMB are not yet in `pronunciation.json`: test them before narration. Raw point values are not on slides (percent weights and counts of deductions are left to the sheet). The title slide's notes are only the opening line. Slide 14 uses the table layout. Sources live only in this guide. Outside links were opened and checked on 12-02.

**Screenshot count.** Module 1 asks for 21 captures in all (01 to 21, per the JSON screenshot table). This packet's are 15 to 21: the Brazos container (15) and one capture per tool against the Brazos target (16 to 21).

**Duck hunt framing (John, 2026-12-03).** The clean-up checkpoint has its own Go Duck Hunting slide, per John's ruling that EP slides use the whole framing from the 2026-11-29 template work: ducks mark every spot to clear, "replace it if you need it, delete it if you do not", search for the duck until none remain, and delete the instruction box too. Square brackets are retired: the deck says nothing about brackets or a leftover-placeholder penalty, and the template and sheet wording is expected to follow the duck framing.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 1 • Engagement Packet 1: Brazos Financial"

### Video Script
Welcome to Engagement Packet one. This is your first piece of real client work: you assess a client's outside exposure, then deliver a professional report on what you found.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: ep1-02-packet-pipeline.png (see M1-L3_image_prompts.md)

### Card content
- `kicker`: "ep 1"
- `title`: "What This Deck Covers"
- `subhead`: "From scan to deliverable"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Find it, document it, deliver it."
- `lead`: "The work is half reconnaissance and half communication, and the report is what the client keeps."

### Bullets
- Set up your document before you write a word.
- Deploy your authorized target and run all six tools.
- Assemble one packet with two parts.
- Finish the mechanics, clean up and submit.

### Video Script
This packet is the first time the course asks you to do a whole engagement. You will set up your document, deploy a target, and run the six tools from training against it. Then you assemble everything into one packet with two parts, one for your own firm and one for the client, and you finish by cleaning it up for delivery. The packet's own time guide runs from four to five hours, and about half of that is assembling and polishing the document, not scanning. That is realistic. A finding the client cannot read, or cannot trust, is a finding that did not happen.

### Key Terms
- Engagement: a defined piece of security work for a specific client.
- Deliverable: the finished work product handed to the client.

### Think About This
1. Why would half the time on a security job go to documentation?
2. What makes a finding useful to someone who did not run the scan?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 3: Welcome to Brazos Financial Group

**Layout:** concept
**Image:** NEW: ep1-03-client-building.png (see M1-L3_image_prompts.md)

### Card content
- `kicker`: "ep 1"
- `title`: "Welcome to Brazos Financial Group"
- `subhead`: "Your first client"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "The client needs the outside view."
- `lead`: "Brazos Financial Group wants an external attack surface assessment, and its technology executive will read your report."

### Bullets
- The client is Brazos Financial Group.
- Its Chief Technology Officer, Ray Jimenez, is your reader.
- Your target is a simulated copy of its external systems.
- Show exactly what an attacker would see from outside.

### Video Script
Your client is Brazos Financial Group. They have asked for an external attack surface assessment, which means they want to know what an attacker sees when they look at the company from the outside. The person who reads your report is their Chief Technology Officer, Ray Jimenez. He is technical, but he is not reading your command output. He is deciding what to fix first and what to put in front of the board, so write for that decision. Your target is a simulated copy of their outside systems, running on your own machine. Treat it the way you would treat the real one: stay inside the scope you were given, and document everything.

### Key Terms
- External attack surface: the systems and services reachable from outside an organization.
- Scope: the targets and activities a client has authorized.

### Think About This
1. How does writing for a decision-maker differ from writing for another analyst?
2. What belongs in scope, and who decides?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 4: The Engagement Packet

**Layout:** concept
**Image:** NEW: ep1-04-two-part-packet.png (see M1-L3_image_prompts.md)

### Card content
- `kicker`: "ep 1"
- `title`: "The Engagement Packet"
- `subhead`: "One document, two parts"
- `section_kicker`: "THE DELIVERABLE"
- `card_heading`: "Part I is for your firm. Part II is for the client."
- `lead`: "Both parts live in one Word file, in that order, built from the template."

### Bullets
- Part I: your timesheet, runbook and analyst reflection.
- Part II: the report the client reads.
- Start from the template, never a blank page.
- Submit one .docx file, not a PDF and not two files.

### Video Script
The Engagement Packet is one Word document with two parts, always in the same order. Part one is internal. It holds your timesheet, your runbook, and your analyst reflection, and it justifies your time and lets someone else reproduce your work. Part two is the client deliverable, the report the client actually reads. You do not build this from a blank page. The course provides a template with the cover page, both parts, every section heading, and an automatic table of contents already in place, and the Engagement Packet Guide explains how to fill it in. Submit one Word file. A PDF will not be accepted, and neither will two separate files.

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
- `kicker`: "ep 1"
- `title`: "Integrity"
- `subhead`: "What will zero your packet"
- `banner`: "THIS IS YOUR NAME ON IT"
- `banner_line`: "Your first client deliverable. Set the standard now."
- `rule_kicker`: "AUTOMATIC ZERO"
- `rule_oneliner`: "Fabricated evidence, AI-written work, shared work, a PDF."
- `rule_body`: "AI can help you understand and improve your work, but the work itself must be yours: a tutor, not a ghostwriter. If you used AI, say where and how you checked it in your analyst reflection."

### Bullets
- A fabricated screenshot earns zero.
- AI-generated content or shared work earns zero.
- A wrong format, such as a PDF, earns zero.

### Video Script
This slide gets the warning because your name goes on this document. The packet's own grading rules list what earns an automatic zero: no submission, AI generated content, fabricated screenshots, shared work, the wrong file format, or any academic integrity violation. Notice the line the course draws on AI. Using it as a tutor, to understand a command or to improve your own writing, is allowed. Having it write your work is not. The work itself has to be yours. When you did use AI, say so in your analyst reflection: where you used it and how you checked it. That is honest professional practice. And a fabricated screenshot is not just a grade problem. If a client acts on a finding that never happened, your name is on it.

### Key Terms
- Academic integrity: submitting your own work and being honest about any help you used.
- Fabricated evidence: output or an image showing something that did not actually happen on your system.

### Think About This
1. Where in the packet do you disclose AI use?
2. What is the difference between AI as a tutor and AI as a ghostwriter?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 6: Set Up Your Document

**Layout:** concept
**Image:** REAL SCREENSHOT: none in Screenshots/ for EP 1 yet (use a concept image or none; confirm at build)

### Card content
- `kicker`: "ep 1"
- `title`: "Set Up Your Document"
- `subhead`: "Five minutes, before you write a word"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Set it up right once and it stays right."
- `lead`: "Document mistakes were the largest avoidable point loss last term, and none of them was about security."

### Bullets
- Download the template and open it in desktop Word.
- Turn on the Navigation Pane to see your structure.
- Set the author and your abc123 document properties.
- Fill in the cover by hand and save as you go.

### Video Script
Checkpoint one takes five minutes and saves you hours. Download the template and open it in the desktop version of Word, not Word for the web and not a different word processor, because the features this packet depends on are only reliable in the desktop app. Turn on the Navigation Pane so you can see your document's structure as it grows. Set the author property and your own A B C one two three as a custom property, and fill in the cover page by hand. Then save, and keep saving. Last term the biggest avoidable point loss was document mechanics, nothing to do with security knowledge, and nearly all of it traced back to a document set up wrong on day one. Do this first and it stays done.

### Key Terms
- Navigation Pane: a Word panel that shows your headings as an outline you can jump around.
- Document property: information stored inside the file, such as its author.

### Think About This
1. Which setup step would be hardest to fix at the end?
2. Why does the course make you use desktop Word?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 7: Deploy the Brazos Container

**Layout:** concept
**Image:** NEW: ep1-07-target-container.png (see M1-L3_image_prompts.md); REAL SCREENSHOT fig for 15-brazos-container.png is on the sheet

### Card content
- `kicker`: "ep 1"
- `title`: "Deploy the Brazos Container"
- `subhead`: "Your authorized target"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "A real test starts with a defined target."
- `lead`: "The container simulates the services Brazos exposes to the outside, and it is the only target you scan."

### Bullets
- Pull the target image and run it with its required ports.
- Confirm it is running before you do anything else.
- Port conflicts and a stopped Docker daemon are the usual snags.
- One screenshot of the running container.

### Video Script
Checkpoint two is deployment. Every authorized test begins with a defined target, and here the target is a container that simulates the services Brazos Financial exposes to the outside. You pull the image, run it with the ports it needs, and confirm it is up before you scan. Type each command exactly as it appears in the assignment sheet, or copy and paste it. If something goes wrong, the sheet lists the usual causes: a port already in use by another container, or Docker itself not running. Notice what this checkpoint documents: your target, and that it is in scope. That is the first line of your methodology. When you finish the whole packet, the sheet also tells you how to stop and remove the container so it does not hold its ports for the next lab.

### Key Terms
- Container: a lightweight, isolated environment that runs one application and its dependencies.
- Port: a numbered doorway a service listens on.

### Think About This
1. Why confirm the target is running before you scan?
2. What does this checkpoint contribute to your methodology?

**Source:** https://docs.docker.com/reference/cli/docker/container/run/

---

## Slide 8: Full Reconnaissance Workflow

**Layout:** concept
**Image:** REAL SCREENSHOT: none in Screenshots/ for EP 1 yet (confirm at build)

### Card content
- `kicker`: "ep 1"
- `title`: "Full Reconnaissance Workflow"
- `subhead`: "All six tools, no shortcuts"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "A thorough scan is the core of the engagement."
- `lead`: "Everything in the report comes from what you find here, so coverage matters more than speed."

### Bullets
- Run all six tools from training against the target.
- Go beyond the obvious: unusual ports, page source, every service version.
- Document services too, not only vulnerabilities.
- Prove you could reach sensitive data, but do not take it.

### Video Script
Checkpoint three is the core of the engagement, and the six tools are the ones you already know. Run all of them, because skipping a tool means skipping findings, and some scans take several minutes, so let them finish. Look past the obvious. Check ports that are not the standard ones, read page source, and investigate every service version. Document services as well as vulnerabilities, because the client wants the full picture of what is exposed. There is one rule to be careful about. If you find sensitive data, prove you could reach it, but do not take it. Unless the client has authorized it in writing, record that it exists, where it lives, and how you reached it, and leave it there. Copying it off the client's system means your firm is now holding data it was never supposed to have. Exposed sensitive data is a finding, and on a real engagement it usually earns a same day call to the client.

### Key Terms
- Evidence: the output or image that proves a finding is real.
- Redact: remove or black out sensitive details in a piece of evidence.

### Think About This
1. Why is documenting the services as important as documenting vulnerabilities?
2. What would you record instead of copying a sensitive file?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 9: Part I, the Internal Packet

**Layout:** concept
**Image:** none (concept image optional; confirm at build)

### Card content
- `kicker`: "ep 1"
- `title`: "Part I: The Internal Packet"
- `subhead`: "Justify your time, enable your work to be repeated"
- `section_kicker`: "CHECKPOINT 4A"
- `card_heading`: "Part I proves the work happened and can be repeated."
- `lead`: "It stays inside your firm: your hours, your methods, and an honest look at what you learned."

### Bullets
- Timesheet: all three assignments, split training and client work.
- Runbook: one man-page style entry per tool you used.
- Each entry names the tool, its switches and what came back.
- Reflection: honest answers, and AI use disclosed here.

### Video Script
Checkpoint four is assembling the packet, and it starts with Part one. The timesheet covers all three assignments in the module: the first two labs are logged as internal training, and this packet is logged as client billable time, with a subtotal for each. The runbook is a record of your tools in the style of a manual page. Each entry names the tool, describes what it does and when you would reach for it, lists the switches you actually used and why, and shows what came back, with the screenshot under it. The analyst reflection is the third piece, and the course wants honesty, not performance. Graders can tell when reflection is filler. If you used AI, this is where you describe where and how you validated it, and if you did not, you say not applicable.

### Key Terms
- Timesheet: a record of hours worked, separated by billable and non-billable time.
- Man page: a tool's reference manual page, the model for your runbook entries.

### Think About This
1. Why separate training hours from client billable hours?
2. What would make a runbook entry reusable by someone else?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 10: Part II, the Client Deliverable

**Layout:** concept
**Image:** none (concept image optional; confirm at build)

### Card content
- `kicker`: "ep 1"
- `title`: "Part II: The Client Deliverable"
- `subhead`: "Written for the person who decides"
- `section_kicker`: "CHECKPOINT 4B"
- `card_heading`: "Part II communicates risk to a non-technical reader."
- `lead`: "The executive summary is the page a busy executive reads first, and it has a one page limit."

### Bullets
- Executive summary: one page, risk posture, findings by severity, top recommendations.
- Findings: numbered, severity-ordered, with evidence and business impact.
- Recommendations: prioritized, from what to do Monday to what can wait.
- At least ten references, each cited in the text.

### Video Script
Part two is the client deliverable, and it is written for a different reader than your runbook. The executive summary is the page the client reads first, and it has a hard limit of one page: the overall risk posture, a count of findings by severity, and the top two or three recommendations framed in business terms, with no first person and no command output. The methodology tells the client how you worked and what was and was not in scope. Findings are numbered and ordered with the most severe first, each with a title, a severity, the affected service, the evidence, and the impact in business terms. Risk analysis adds the business context, and recommendations are prioritized, from what to fix right away to what can wait. You also need at least ten references, and each must be cited in the body. The textbook does not count as a reference. It points you to sources, but it is not itself one.

### Key Terms
- Severity: a rating of how serious a finding is, from critical down to informational.
- Reference: an outside source cited in your text that supports a claim.

### Think About This
1. How would you explain one finding to a reader who does not know the tool?
2. Why does a prioritized recommendation list help the client?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 11: Document Mechanics

**Layout:** concept
**Image:** none (concept image optional; confirm at build)

### Card content
- `kicker`: "ep 1"
- `title`: "Document Mechanics"
- `subhead`: "Do them as you build, not afterwards"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Let Word keep track, and the report survives edits."
- `lead`: "These mechanics are the easiest points in the course to keep and the hardest to retrofit."

### Bullets
- Word owns your numbering, not you.
- Caption every figure with Word's caption tool.
- Refer to figures with cross-references, not typed numbers.
- Add sources with the citation tool and let Word build the reference list.

### Video Script
Checkpoint five is the four document mechanics from Lab 1.0, done for real this time. Let Word own your numbering. Caption every figure with Word's caption tool. When your text points at a figure, insert a cross reference rather than typing the number. Add every source through the citation tool, cite it where you use it, and let Word build the reference list. Do them as you go, on your first figure and your first source, rather than after the document is finished. They are worth real points on every packet for the rest of the term, and they are the only way a report survives being reordered. If you type a figure number by hand and then move a section, the number is wrong and nothing tells you.

### Key Terms
- Caption: a numbered label Word attaches to a figure.
- Cross-reference: a live link to a figure or heading that updates when things move.

### Think About This
1. What breaks if you type a figure number by hand?
2. Which of the four would be hardest to add at the end?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 12: Go Duck Hunting

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 1"
- `title`: "Go Duck Hunting"
- `subhead`: "Clear every duck before you submit"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "Every duck is a spot you must clear."
- `lead`: "Replace it if you need it. Delete it if you do not."
- (bullets below)

### Bullets
- Search the document for the duck and take them one at a time.
- Replace each with your real work, or delete it if it does not apply.
- Delete the duck hunt box itself, between the table of contents and Part I.
- When the search finds no more ducks, you are done.

### Video Script
Checkpoint six starts with a duck hunt. Every duck in your template marks a spot you have to clear before you submit. Replace it if you need it. Delete it if you do not. Search the document for the duck, and take them one at a time. For each one, either replace the duck and the placeholder text or image beside it with your real work, or delete it, like an unused timesheet row or an optional item. The box of instructions between the table of contents and Part one is itself scaffolding, so it has a duck too, and you delete the whole box before you submit. When the search finds no more ducks, you are done. A duck left in a submitted packet means that part was not finished, and a client would read it the same way.

### Key Terms
- Placeholder: template text or an image meant to be replaced or removed before submission.
- Scaffolding: material that helped you build the packet and does not belong in the final one.

### Think About This
1. Which ducks will you replace, and which will you delete?
2. Why does the instruction box get deleted too?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 13: Clean Up and Submit

**Layout:** concept
**Image:** none (concept image optional; confirm at build)

### Card content
- `kicker`: "ep 1"
- `title`: "Clean Up and Submit"
- `subhead`: "Then refresh everything Word computes"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "Strip out the scaffolding and refresh the machinery."
- `lead`: "After the duck hunt, make Word refresh what it computes for you."

### Bullets
- Refresh every field, then rebuild the whole table of contents.
- Check your abc123 survived in the document properties.
- Check that the table of contents matches the Navigation Pane.
- Look at every screenshot at full size.

### Video Script
After the duck hunt, refresh every field in the document, then rebuild the entire table of contents, not just the page numbers, because updating only the page numbers leaves a section list that describes a document you no longer have. Read the Navigation Pane top to bottom and compare it with the table of contents. They should agree. Click through your figure references to make sure they point at the right picture, and look at every screenshot at full size to make sure it is readable. Every one of these problems is avoidable, and none of them is about security. They are about whether anyone read the document before it went to the client.

### Key Terms
- Field: a piece of content Word computes for you, such as a table of contents or a figure number.
- Placeholder: template text meant to be replaced before submission.

### Think About This
1. Which leftover would a client notice first?
2. Why update the whole table of contents instead of page numbers only?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 14: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "ep 1"
- `title`: "Required Screenshots"
- `subhead`: "Your hostname visible in every terminal one"
- `columns`: "File | What it shows"

### Rows
1. `15-brazos-container.png` | The running Brazos container
2. `16-brazos-nmap-full.png` | Full nmap scan of the Brazos target
3. `17-brazos-netcat-banner.png` | A readable service banner from netcat
4. `18-brazos-dirb.png` | dirb directories and response codes
5. `19-brazos-nikto.png` | nikto findings list
6. `20-brazos-enum4linux.png` | enum4linux SMB enumeration output
7. `21-brazos-searchsploit.png` | searchsploit query and results

### Video Script
Here is this packet's evidence list. Seven captures, numbered fifteen through twenty one, named exactly as shown: one for the container and one for each of the six tools against the Brazos target. They continue the numbering from the two training labs, so the whole module runs from one to twenty one. Put each one inline in your document, next to the text that refers to it, and make sure your hostname shows in the terminal ones. Screenshots uploaded separately in Canvas, or posted as a comment, are not in your packet and do not count.

### Key Terms
- None.

### Think About This
1. Which capture would you forget until the end?
2. Where in the packet does each one go?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 15: Submitting EP 1

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "ep 1"
- `title`: "Submitting EP 1"
- `subhead`: "One file, the right file, in time"
- (callouts below)

### Callouts
1. `ONE FILE` | A single Word document | Part I then Part II in one .docx. No PDF, and no separate files.
2. `RIGHT FILE` | Open what you submitted | Check it in Canvas: your finished packet, not the assignment sheet, the blank template or an earlier lab.
3. `CLEAN UP` | Stop the container | After submitting, stop and remove the Brazos container so it releases its ports.

### Video Script
Three things before you finish. First, submit a single Word document with Part one and Part two in it, in that order. A PDF will not be accepted, and neither will separate files. Second, after you submit, open what you submitted in Canvas and confirm that it is the right file: your finished packet, not the assignment sheet, the blank template, or an earlier lab's packet. If you upload the wrong file, you will not get a chance to fix it after the due date. And submit at least ten minutes early, even if it is not perfect, because submissions are unlimited and a seventy beats a zero. Third, stop and remove the Brazos container, so it is not still holding its ports for the next lab.

### Key Terms
- None.

### Think About This
1. What would you check first in Canvas?
2. Why submit before the last few minutes?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html

---

## Slide 16: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ep 1"
- `title`: "What's Next"
- `subhead`: "Module 2 builds on this foundation"
- `philo_kicker`: "FIRST ONE DONE"
- `philo_heading`: "You have delivered your first client packet."
- `philo_body`: "Keep your notes and your document habits. You will use both in every packet that follows."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-1-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
After this packet you have completed Module one, and delivered your first client packet. The habits from it, careful notes, a clean document, and honest reporting, carry into every packet that follows. If you get stuck along the way, the module one help channel on Discord is the main place to ask. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which habit from this packet will you keep?
2. Which help channel will you try first?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_3_Brazos_Financial_Reconnaissance_Engagement.html
