# SHOT Slide Guide: Screenshot Requirements: Evidence Standards

**Deck ID:** SHOT
**Title:** Screenshot Requirements: Evidence Standards
**Source structure:** Draft outline, one video. A page video: it narrates a course support page, not a lab or a chapter.
**Source content:** screenshot_requirements.json (spring-2027 branch, 2026-12-12). Nothing here comes from memory.
**Target length:** about 5 minutes
**Last updated:** 2026-12-12

**Conventions.** Professor voice, no character or client contact named, no em-dashes, no command read aloud, no dates (the page carries those), no raw point values (percentages and weights only). Kicker on every slide is the lowercase deck kicker `screenshot requirements`. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Sources live only in this guide. Spoken as A B C one two three, C V S S, C V E, N I S T, F E R P A.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Screenshot Requirements • Evidence Standards"

### Video Script
This video covers the Screenshot Requirements page: what counts as evidence, how your A B C one two three proves the work is yours, where screenshots go, and how to name and organize them.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Screenshot_Requirements.html

---

## Slide 2: Screenshots Are Evidence

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "screenshot requirements"
- `title`: "Screenshots Are Evidence"
- `subhead`: "Undocumented claims do not exist"
- `section_kicker`: "THE RULE"
- `card_heading`: "Every screenshot must prove you did the work."
- `lead`: "On your system."

### Bullets
- Readable and from this module.
- Shows your A B C one two three.
- Inline next to the text that references it.
- Duplicates count once.

### Video Script
Screenshots are evidence. In professional security work, an undocumented claim does not exist. A qualifying screenshot is readable, comes from this module's labs, shows your A B C one two three, and sits inline in the Word document next to the text that references it. Duplicates count once. A documented failure that you captured and explained does count. Twenty qualifying screenshots earns full credit, and each one short costs two and a half percent.

### Key Terms
- Qualifying screenshot: Meets all four tests: readable, this module, A B C one two three visible, inline.

### Think About This
1. What will you do differently after this?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Screenshot_Requirements.html

---

## Slide 3: Verifiable or Not

**Layout:** two_column
**Image:** NEW

### Card content
- `kicker`: "screenshot requirements"
- `title`: "Verifiable or Not"
- `subhead`: "Can anyone tell it is yours?"
- `left_kicker`: "VERIFIABLE"
- `left_heading`: "Your name shows"
- `right_kicker`: "UNVERIFIABLE"
- `right_heading`: "Anyone's machine"

### Left bullets
- A B C one two three in the terminal prompt.
- Or in the title bar of the full Kali window.
- Or a hostname visible in command output.

### Right bullets
- The default Kali prompt.
- Cropped to hide the hostname.
- A browser with no V M context.

### Video Script
A verifiable screenshot shows your A B C one two three in the terminal prompt, or in the title bar of the full Kali window, or a hostname visible in command output. An unverifiable one shows the default Kali at Kali prompt because the hostname was never changed, or it is cropped to hide the hostname, or it is a web browser with no virtual machine context, which could be anyone's machine. Partial screenshots are rejected.

### Key Terms
- None.

### Think About This
1. Does your last screenshot pass?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Screenshot_Requirements.html

---

## Slide 4: Your Name Is the Proof

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "screenshot requirements"
- `title`: "Your Name Is the Proof"
- `subhead`: "VM name visibility"
- `section_kicker`: "CRITICAL"
- `card_heading`: "Name the V M and the hostname your A B C one two three."
- `lead`: "It is your Canvas login ID, not your Banner number."

### Bullets
- It shows in the prompt and the title bar.
- Where the prompt cannot show it, capture the whole V M window.
- Without it, nothing can be verified.
- Screenshots without identification can be copied from anywhere.

### Video Script
Name your virtual machine your A B C one two three, and give Kali the same hostname. That is the I D you use to log into Canvas, for example three letters and three digits, not your Banner I D number. It then shows in your terminal prompt and in the V M window's title bar. When the prompt cannot show it, like inside a container session, a browser, or a G U I tool, capture the entire Kali window so the title bar is visible. Without your V M name there is no way to verify you ran the commands, and screenshots without identification can be copied from anywhere, and occasionally are.

### Key Terms
- Hostname: The name your machine reports about itself.

### Think About This
1. What will you do differently after this?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Screenshot_Requirements.html

---

## Slide 5: Where Screenshots Go

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "screenshot requirements"
- `title`: "Where Screenshots Go"
- `subhead`: "Inline, in the Word document"
- `section_kicker`: "PLACEMENT"
- `card_heading`: "A separate file does not count."
- `lead`: "The packet is the only thing graded."

### Bullets
- Training Lab work goes in the runbook.
- Client work goes in Part II.
- Cross-reference rather than paste twice.
- Not attached in Canvas, not a comment.

### Video Script
Screenshots go inline in the Word document, next to the text that references them. Training Lab work goes in the runbook, under the entry for the tool that produced it. Client work goes in part two, with the finding, methodology step, or appendix item it supports. If a runbook entry needs a client screenshot, point to it by figure number instead of pasting it twice. A screenshot uploaded as a separate file, attached in Canvas, or posted as a Canvas comment is not in the packet and does not count.

### Key Terms
- None.

### Think About This
1. What will you do differently after this?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Screenshot_Requirements.html

---

## Slide 6: Name and Organize Them

**Layout:** stats
**Image:** NEW

### Card content
- `kicker`: "screenshot requirements"
- `title`: "Name and Organize Them"
- `subhead`: "Two digits, then a description"
- `lead`: "Sorted by default."

### Stats (label | value)
- PATTERN | ##-description
- FIRST | 01
- NEXT | 02
- TENTH | 10

### Bullets
- Zero-pad: 01, 02, not 1, 2, 10.
- Keep a folder per lab.
- Names say what the screenshot proves.
- It matters when compiling twenty or more.

### Video Script
Name every screenshot with two digits, a dash, and a short description, like zero one, dash, hypervisor recommendation, dot P N G. Two-digit numbers keep the files sorted correctly, so you do not get one, two, ten, eleven in the wrong order, and that matters when you are compiling twenty or more into a report. Keep your screenshots organized by lab in a folder on your Kali machine, one folder for each lab, so you can find them at write-up time.

### Key Terms
- Zero-padded: Numbered with a leading zero so sorting works.

### Think About This
1. Which number surprises you?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Screenshot_Requirements.html

---

## Slide 7: What to Capture

**Layout:** two_column
**Image:** NEW

### Card content
- `kicker`: "screenshot requirements"
- `title`: "What to Capture"
- `subhead`: "Always, and when instructed"
- `left_kicker`: "ALWAYS"
- `left_heading`: "Capture these"
- `right_kicker`: "WHEN INSTRUCTED"
- `right_heading`: "Capture these too"

### Left bullets
- The command you ran.
- The output or results.
- Your V M name visible.
- Relevant context, like I P and tool version.

### Right bullets
- Error messages. Document failures.
- Configuration screens.
- Before and after comparisons.
- Specific interface elements.

### Video Script
Always capture the command you ran, the output, your V M name, and the relevant context, like an I P address or a tool version. When instructed, also capture error messages, because documenting a failure counts, plus configuration screens, before and after comparisons, and specific interface elements. The pro tip is to screenshot as you go. Do not try to recreate screenshots after the fact. Missing one means redoing the work or taking the deduction.

### Key Terms
- None.

### Think About This
1. What will you capture before you move to the next step?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Screenshot_Requirements.html

---

## Slide 8: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "screenshot requirements"
- `title`: "What's Next"
- `subhead`: "Evidence is the job"
- `philo_kicker`: "CAPTURE AS YOU GO"
- `philo_heading`: "Every screenshot is evidence. Make it count."
- `philo_body`: "Take them in real time."

### Channels (label | value; four distinct labels, in this order)
- DISCORD | Post in #module-N-help
- EMAIL | john.newsom@utsa.edu, private matters only
- ONE-ON-ONE | Calendly, online or in person
- DROP-IN | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Remember, every screenshot is evidence, so make it count. The module help channel on Discord is the main place to ask, and the N is whichever module you are in. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Screenshot_Requirements.html

---
