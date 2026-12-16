# M4-L3 Slide Guide: Engagement Packet 4 (Password Security Assessment)

**Deck ID:** M4-L3 (the folder, script and Video/ID stay M4-L3 per the locked "IDs and URLs do not change" rule; the on-slide name is Engagement Packet 4 / EP 4, never "Lab 4.3")
**Title:** Module 4 • Engagement Packet 4: Password Security Assessment
**Source structure:** DRAFT outline, 21 slides, built on the EP 1 to EP 3 shape (one slide per checkpoint step, with Part I and Part II split out under the compile checkpoint). Needs John's review.
**Source content:** pages/labs/json/lab4_3_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 12 minutes narrated (the packet's own time guide is 3 to 4.5 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `ep 4`. Professor voice. The client, Alamo Industries, and its chief executive, Bobby Alamo III, are named, following the EP 1 and EP 3 ruling. The client's IT manager, who the JSON says the report is addressed to, is not named (the ruling covers the client and its executive only), and no mentor or other character is named. No em-dashes. Commands, hash modes, file names other than the required screenshot files, and menu paths are never read aloud and none appears on a slide: the assignment sheet owns them. No cracked password, no account name, no speed figure and no "times faster" ratio appears anywhere; students compute their own. Acronyms are spelled with spaces in the Video Script (C M M C, N T L M, SHA five twelve, M F A, A I, V M, A B C one two three); N I S T is spoken as the dictionary alias. Raw point values and deduction amounts are not on slides. The title slide's notes are only the opening line. Slides 18 and 19 use the table layout with every entry listed, 10 rows each. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says. SHA is the one exception to spelled acronyms: it is spoken as a word ("shah") and never spelled (John, 2026-12-03).

**Screenshot count.** This packet has no captures of its own. The JSON's screenshot table lists the twenty from the two labs (01 to 10 from Lab 4.1, 11 to 20 from Lab 4.2), and the packet must contain at least twenty qualifying ones. They are split across two table slides so every entry is listed individually. The filed set under Screenshots/Lab 4.1 and Lab 4.2 is partial (five and one), so the deck uses no screenshots as images; the tables are the slides' content.

**Hostname rule (John, 2026-12-03).** The VM hostname must be visible in every screenshot except where it cannot be included, such as Wireshark windows on the host and browser windows. This packet's Minimum Requirements say the hostname is visible "in every one", which already agrees for these terminal captures.

**Password policy wording (John, 2026-12-03).** The sheet's corporate recommendations say "Implement password complexity AND length requirements". Per John's ruling the deck follows the N I S T guideline: complexity used to be the standard suggestion, and the emphasis is now length. Slide 12 says so. The sheet wording may want aligning.

**Duck hunt framing (John, 2026-12-03).** The clean-up checkpoint has its own Go Duck Hunting slide, per the ruling that EP slides use the whole framing: ducks mark every spot to clear, "replace it if you need it, delete it if you do not", search for the duck until none remain, and delete the instruction box too. Square brackets are retired: the deck says nothing about brackets or a leftover-placeholder penalty, and the JSON's "Leftover Brackets Cost You" callout and bracket search step are expected to follow the duck framing.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 4 • Engagement Packet 4: Password Security Assessment"

### Video Script
Welcome to Engagement Packet four. You have done the cracking. Now you turn two labs of results into one client report.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab43-02-risk-ladder.png (see M4-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "ep 4"
- `title`: "What This Deck Covers"
- `subhead`: "Compile, compare, recommend, submit"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "One client, two environments, one report."
- `lead`: "This packet is compilation and analysis, not a new round of cracking."
- (bullets below)

### Bullets
- Set up your document from the template.
- Compile your Lab 4.1 and Lab 4.2 work into the packet.
- Compare the two platforms and recommend fixes for each.
- Write the executive summary, clean up and submit.

### Video Script
This engagement has no new cracking. In six checkpoints you set up your document, compile the work from Labs 4.1 and 4.2, compare the two platforms using your own numbers, write recommendations for each environment, write the executive summary, and clean up and submit. The packet's own time guide runs three to four and a half hours, and the sheet is honest that if you followed the labs, you are already well over halfway done. Your job is to organize it and add the analysis. This deck walks through the steps. Nothing in it replaces the assignment sheet, which owns every detail.

### Key Terms
- Compilation: assembling earlier work into one organized document.
- Platform comparison: judging how two systems differ in security strength.

### Think About This
1. What from the two labs will you reuse most?
2. What new analysis does this packet ask for?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 3: Welcome to Alamo Industries

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Welcome to Alamo Industries"
- `subhead`: "One client, two very different sides"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "Show the gap and say what to fix first."
- `lead`: "Alamo Industries is a San Antonio aerospace and defense manufacturer working toward C M M C Level 2."
- (bullets below)

### Bullets
- The client is Alamo Industries.
- Its chief executive, Bobby Alamo III, wants evidence for its defense contracts.
- You audited its Windows office and its Linux plant floor.
- The report goes to the client, so write it for the client.

### Video Script
Your client is Alamo Industries, a San Antonio aerospace and defense manufacturer working toward C M M C Level two certification for its defense contracts. Over the last two labs you audited it in two very different places: the Windows corporate office, and the Linux plant floor. Now you write one client packet that compares the two and says what to fix first. Its chief executive, Bobby Alamo III, put it plainly: he needs documentation showing the company is addressing credential security, and evidence to settle the argument inside the company about changing things. The client's I T manager owns both environments and needs your recommendations to treat them separately. So this report goes to the client, not to a security peer. Write it that way.

### Key Terms
- C M M C: a program that verifies defense contractors protect sensitive government information.
- Level 2: the C M M C level focused on protecting controlled unclassified information.

### Think About This
1. Why must the two environments be treated separately?
2. What does the chief executive need from your report?

**Source:** https://dodcio.defense.gov/CMMC/About/

---

## Slide 4: The Engagement Packet

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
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
By now the structure is familiar. The Engagement Packet is one Word document with two parts, always in the same order. Part one is internal: your timesheet, your runbook and your analyst reflection. Part two is the client deliverable, the report the client reads. You do not build it from a blank page. The course provides a template for this packet with the cover page, both parts, every section heading and an automatic table of contents already in place, and the Engagement Packet Guide explains how to fill it in. Use the built in features of Word for the table of contents, page numbers and citations. Submit one Word file. A PDF will not be accepted, and neither will two separate files.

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
- `kicker`: "ep 4"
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
This slide gets the warning because your name goes on this document. The packet's grading rules list what earns an automatic zero: no submission, A I generated content, fabricated screenshots, shared work, the wrong file format, or any academic integrity violation. The line on A I is the same as before. Using it as a tutor, to understand a command or a concept or to improve your own writing, is allowed. Having it write your work is not. When you did use A I, say so in your analyst reflection, with where you used it and how you checked what it told you. And think about this packet in particular. Every finding you report is backed by a screenshot from your own machine. A made up capture here is not a shortcut. It is the one thing the client cannot forgive.

### Key Terms
- Academic integrity: submitting your own work and being honest about any help you used.
- Fabricated evidence: output or an image showing something that did not actually happen on your system.

### Think About This
1. Where in the packet do you disclose A I use?
2. Why is fabricated evidence especially damaging in a findings report?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 6: Set Up Your Document

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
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
Checkpoint one is five minutes of setup before you write a word. Download the template and open it in desktop Microsoft Word, not Word for the web, not Google Docs, not a preview app, because those cannot create the captions, cross references and citation fields this packet is graded on. Turn on the Navigation Pane and leave it open for the whole engagement. It is how you catch a broken heading before it reaches the table of contents. Then set the two document properties that tie the file to you: the author, and a custom property holding your A B C one two three, which has to match the hostname in your screenshots. Fill in the cover page by hand, because nothing on it fills itself in. Then save, and keep saving as you go. And the four mechanics from the earlier packets still apply: captions, cross references, citations and the bibliography all come from Word, never from typing.

### Key Terms
- Navigation Pane: a Word sidebar listing your headings in order.
- Document property: information stored inside the file, such as the author.

### Think About This
1. Why can the web version of Word not be used for this packet?
2. How does the Navigation Pane catch a heading problem?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 7: Compile From Your Labs

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Compile From Your Labs"
- `subhead`: "You are most of the way there"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Import what you built, then add the analysis."
- `lead`: "If you followed Labs 4.1 and 4.2, much of this report is already written."
- (bullets below)

### Bullets
- Bring in your methods and results from both labs.
- Place your screenshots next to the text that uses them.
- Count your captures before you start, and find any gaps.
- Use unformatted paste so old formatting does not follow.

### Video Script
Checkpoint two is where the packet takes shape. This is not starting from scratch. From Lab four point one you have your Windows hash methodology, your John and Hashcat runs and your cracked password table. From Lab four point two you have the Linux versions and your performance notes. What is new here is the cover, the executive summary, the methodology, the platform comparison, the recommendations by environment, the timesheet across all three assignments and your reflection. Before you start, count your screenshots. You need at least twenty from the two labs, and discovering a gap now is better than discovering it at midnight. When you bring text in from the labs, paste it as unformatted text so odd formatting does not follow it, and use Word's heading styles so the table of contents builds correctly.

### Key Terms
- Heading style: a Word style that marks a section so the table of contents can find it.
- Unformatted paste: pasting only the text, without the source's formatting.

### Think About This
1. How many captures do you already have?
2. Which new sections will take you longest?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 8: Part I, the Internal Packet

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Part I: The Internal Packet"
- `subhead`: "Justify your time, enable your work to be repeated"
- `section_kicker`: "CHECKPOINT 2A"
- `card_heading`: "Part I proves the work happened and can be repeated."
- `lead`: "It stays inside your firm: your hours, your methods, and an honest look at what you learned."
- (bullets below)

### Bullets
- Timesheet: Labs 4.1 and 4.2 as training, this packet as billable.
- Runbook: one man-page style entry per tool across all three assignments.
- Each entry shows what you ran, what came back and what you did next.
- Reflection: three honest parts, and A I use disclosed.

### Video Script
Part one comes first. The timesheet covers all three assignments in the module. Labs 4.1 and 4.2 are logged as internal training, and this packet is client billable to Alamo, with an internal subtotal, a client billable subtotal and a grand total. Every line needs a date, a specific activity and hours, and "did lab" is not an entry. The runbook has one manual page style entry for each tool you used across the module, including John the Ripper and Hashcat. Each entry says what the tool is for, which options you used, the actual command including the hash mode and attack mode, what came back with a screenshot reference, and what you did with the result. The test is whether a colleague could repeat your engagement three months from now. The analyst reflection has three parts: a self audit of where your time went, a professional reflection on what you would do differently, and an A I methodology reflection. Be specific. Honest reflection earns credit. Filler does not.

### Key Terms
- Timesheet: a record of hours worked, separated by billable and non-billable time.
- Man page: a tool's reference manual page, the model for your runbook entries.

### Think About This
1. Why separate training hours from client billable hours?
2. What would you do differently next time, specifically?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 9: Part II, the Client Deliverable

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Part II: The Client Deliverable"
- `subhead`: "Written for the person who decides"
- `section_kicker`: "CHECKPOINT 2B"
- `card_heading`: "Part II ties every finding to business risk."
- `lead`: "The executive summary is the page leadership reads first, and it has a one page limit."
- (bullets below)

### Bullets
- Executive summary: one page, both environments, no jargon.
- Methodology: how you worked across both, in three or four paragraphs.
- Findings: numbered, severity-ordered, each labeled by environment and platform.
- Risk analysis, recommendations and an appendix.

### Video Script
Part two is the client deliverable. The methodology is three or four paragraphs written for the client, covering your approach across both environments, what was in scope and what was not, and the tools at a high level, because per option detail belongs in your runbook. Findings are numbered, most severe first, and each one carries a severity, the platform and the environment it affects, a description with the hash type and the attack that worked, your evidence, and the impact in business terms. The risk analysis explains likelihood and impact for each finding, and why it matters to the office and to the plant floor, which have different business realities. Recommendations are prioritized and tied to findings. The appendix holds your raw outputs. And you need at least ten references, and the textbook is not one of them. Standards documents, manual pages and vendor documentation all count.

### Key Terms
- Severity: a rating of how serious a finding is, from critical down to informational.
- Appendix: supporting material, such as raw output, placed at the end of the report.

### Think About This
1. How would you explain one finding to a reader who does not know the tool?
2. Why does the same finding matter differently to the office and the plant?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 10: Platform Comparison

**Layout:** concept
**Image:** NEW: lab43-05-weak-vs-strong.png (see M4-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "ep 4"
- `title`: "Platform Comparison"
- `subhead`: "Your own numbers, not hypotheticals"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "The same password, two very different outcomes."
- `lead`: "This is the core analysis of the module, and it goes inside your Findings."
- (bullets below)

### Bullets
- Bring in the speed table from Lab 4.2, built from your numbers.
- Put it after your last numbered finding, as its own subheading.
- Calculate the difference between the platforms.
- Explain why, not only that one was slower.

### Video Script
Checkpoint three is the core of the whole module. You have your own evidence that the same kind of password falls far faster on Windows than on Linux, and the point is that the difference comes from defensive architecture, not from password complexity. The comparison lives in your Findings section, as its own subheading after your last numbered finding. Bring in the speed table you built in Lab four point two rather than starting a new one. It uses your actual numbers, John's rate and Hashcat's rate, on both platforms. Then calculate the difference yourself. Do not borrow a ratio from anyone, because your hardware produced your numbers. And do not stop at saying one platform is slower. Explain why, with the mechanisms, which is the next slide.

### Key Terms
- Defensive architecture: design choices that make attacks harder, regardless of the password.
- Speed table: your recorded cracking rates, per tool and per platform.

### Think About This
1. Why must you use your own numbers?
2. What does the speed gap tell the client that a cracked password does not?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 11: Answer the Four Questions

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Answer the Four Questions"
- `subhead`: "The why behind the gap"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Salting and repeated work are the answer."
- `lead`: "Windows N T L M and Linux SHA 512 differ in how each hash is built."
- (bullets below)

### Bullets
- Why did N T L M crack faster than SHA 512?
- What does Linux use that N T L M lacks?
- Which environment faces greater credential risk, and why?
- What should each environment prioritize?

### Video Script
Answer four questions in the report. Why did N T L M hashes crack faster than SHA five twelve? What defensive mechanisms does Linux use that N T L M lacks? Which environment, the office or the plant floor, faces greater credential risk, and why? And what should each prioritize? For the first two, the sheet gives you the mechanics: N T L M is a single pass with no salt and no repeated work, while the Linux hash is salted and repeats its work thousands of times. The Linux manual page lists the default repeat count as five thousand, and says that is too low for modern hardware, which is worth knowing when you write your recommendations. Be careful with the third question. Faster to crack does not automatically mean greater risk. The plant floor has shared accounts and legacy systems, and the office has a weaker hash. Connect every technical point to each environment's business situation, with your own reasoning.

### Key Terms
- Key stretching: repeating a hash many times to make each guess more costly.
- Shared account: one credential used by several people.

### Think About This
1. Why might the harder-to-crack environment still be the riskier one?
2. Which mechanism matters most, the salt or the repeated work?

**Source:** https://manpages.debian.org/bookworm/libcrypt-dev/crypt.5.en.html

---

## Slide 12: Recommendations by Environment

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Recommendations by Environment"
- `subhead`: "Specific, separate and tied to findings"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "The office and the plant floor need different fixes."
- `lead`: "Generic advice is not a recommendation. Say what to do, and for which environment."
- (bullets below)

### Bullets
- Office: a path off N T L M, a password policy built on length, M F A for privileged accounts.
- Plant floor: eliminate shared accounts and give every user an individual login.
- Keep strengthening the SHA 512 setup, and document controls for C M M C.
- Map each recommendation to the findings it fixes.

### Video Script
Checkpoint four is the recommendations, and the sheet is blunt that "use stronger passwords" is not one. The client's I T manager can push a policy to the office tomorrow, but the plant floor is the hard part, with shared accounts, old service accounts and resistance to change. So separate them. For the Windows office, the sheet points to a migration path away from N T L M, a password policy, multi factor authentication on privileged accounts straight away, and breach monitoring. On the password policy, note how the advice has changed. Complexity rules, the mix of character types, used to be the standard suggestion. The N I S T guidance now discourages them and puts the emphasis on length, plus checking new passwords against common and compromised lists. So build the policy on length. For the plant floor, eliminate the shared supervisor account, give every person individual accountability, and document the controls as C M M C evidence.

### Key Terms
- M F A: multi factor authentication, requiring more than a password to log in.
- Individual accountability: every action traceable to one person.

### Think About This
1. Which recommendation could the client act on Monday morning?
2. Why does a shared account block individual accountability?

**Source:** https://pages.nist.gov/800-63-3/sp800-63b.html

---

## Slide 13: Prioritize Each One

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Prioritize Each One"
- `subhead`: "Not everything is critical"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Rank by risk, effort and business impact."
- `lead`: "A ranked list tells the client where to start."
- (bullets below)

### Bullets
- Rate each recommendation high, medium or low.
- Risk severity: what happens if it is not fixed?
- Implementation complexity: how hard is it?
- Business impact: does it disturb operations?

### Video Script
Rank every recommendation, high, medium or low, using three factors. Risk severity: what happens if the client does not fix it? Implementation complexity: how hard is it to do? And business impact: does the fix disturb operations? That third factor matters a great deal on a plant floor, where production comes first. The result is a list that separates the Monday morning fixes, which are cheap and immediately useful, from the next quarter budget items, which cost more and take longer. Not everything is critical, and a report where everything is critical tells the client nothing about where to begin. Aim your reasoning at both audiences: the I T manager who has to carry the work out, and the chief executive who has to approve the money.

### Key Terms
- Prioritization: ranking actions by importance and cost.
- Remediation: the work of fixing a finding.

### Think About This
1. Which recommendation is cheap and high impact?
2. Why does production matter on a plant floor?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 14: The Executive Summary

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "The Executive Summary"
- `subhead`: "One page, written last"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Make the gap between the two environments obvious."
- `lead`: "Leadership and C M M C assessors read this page first."
- (bullets below)

### Bullets
- Say who, what and why, covering both environments.
- Give the key finding about platform architecture.
- List the top risks and recommendations, labeled by environment.
- One page, no first person, no raw hashes, no jargon.

### Video Script
Checkpoint five starts with the executive summary, and it gets one page. Leadership at Alamo and the people assessing it for C M M C read this first, so it has to carry the whole story. State who, what and why, covering both environments. Give the key finding: platform architecture dramatically affects password security. Then the top risks and the top recommendations, labeled by environment, so the reader sees at once which side is worse. Write it for a board: no first person, no raw hashes, no jargon, and each recommendation framed in business terms such as the contract exposure and C M M C. The common mistake is writing it for another security person. Write it last, when you know what you found. The sheet also offers an A I draft review prompt, and that is allowed, because it reviews your draft and does not write it.

### Key Terms
- Executive summary: a short, non-technical overview for decision makers.
- Business framing: describing a risk by its effect on the organization.

### Think About This
1. Could a board member act on this page alone?
2. Which side of the gap do you lead with?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 15: Reflection and References

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Reflection and References"
- `subhead`: "Finish the substance before the polish"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Real sources and an honest reflection."
- `lead`: "Both are graded, and both are easy to rush."
- (bullets below)

### Bullets
- Reflect: what surprised you, and what would you do differently.
- Cite at least ten sources, and the textbook is not one.
- Use N I S T, OWASP and vendor documentation.
- Check every link opens, and every source is cited in the text.

### Video Script
Before the final polish, finish two things. The professional reflection has three questions. What surprised you about password security? How would you approach a similar engagement differently? And what tools or techniques do you want to explore further? Answer them honestly. Then the references. You need at least ten, and the textbook does not count, so use it to find the primary sources and cite those: N I S T documents, OWASP guidance, manual pages and vendor documentation all count. Check that every link opens, and that every source appears in the body of the packet at least once, because a source in the list that is never cited does not count. Then budget time for the quality checks. Last minute rushing is the pitfall the sheet names, and it costs more than the time it saves.

### Key Terms
- Primary source: the original standard, document or manual, not a summary of it.
- Citation: a reference in the text pointing to a source in the bibliography.

### Think About This
1. Which primary sources will you cite first?
2. What will you do differently on the next engagement?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Citations.html

---

## Slide 16: Go Duck Hunting

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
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

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 17: Clean Up and Submit

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Clean Up and Submit"
- `subhead`: "Then refresh everything Word computes"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "Strip out the scaffolding and refresh the machinery."
- `lead`: "After the duck hunt, make Word refresh what it computes for you."
- (bullets below)

### Bullets
- Refresh every field, then rebuild the whole table of contents.
- Check your abc123 survived in the document properties.
- Check that the table of contents matches the Navigation Pane.
- Look at every screenshot at full size.

### Video Script
After the duck hunt, refresh every field in the document, then rebuild the entire table of contents, not just the page numbers, because updating only the page numbers leaves a section list that describes a document you no longer have. Read the Navigation Pane top to bottom and compare it with the table of contents. They should agree. Click through your figure references to make sure they point at the right picture, rebuild the reference list and count the entries, and look at every screenshot at full size to make sure it is readable. Check that your A B C one two three survived in the document properties. Make the field refresh the last thing you do before saving. Every one of these problems is avoidable, and none of them is about security.

### Key Terms
- Field: a piece of content Word computes for you, such as a table of contents or a figure number.
- Placeholder: template text meant to be replaced before submission.

### Think About This
1. Which leftover would a client notice first?
2. Why make the field refresh the last step?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 18: Required Screenshots, Lab 4.1

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Screenshots From Lab 4.1"
- `subhead`: "Hostname visible wherever it can be"
- `columns`: "File | What it shows"

### Rows
1. `01-hash-file-contents.png` | the hash file, all eight entries
2. `02-rockyou-wordlist-count.png` | the wordlist line count
3. `03-john-attack.png` | John running or finished
4. `04-john-results.png` | John's cracked passwords
5. `05-john-potfile.png` | John's potfile contents
6. `06-hashes-only-format.png` | the hash-only file for Hashcat
7. `07-hashcat-attack.png` | Hashcat running, speed visible
8. `08-hashcat-results.png` | Hashcat's cracked hashes
9. `09-hashcat-potfile.png` | Hashcat's potfile contents
10. `10-results-table.png` | your completed results table

### Video Script
This packet has no captures of its own. Your evidence is the twenty from the two labs, and the packet needs at least twenty qualifying ones inline in the document, next to the text that refers to them. Here are the first ten, from Lab four point one, numbered one through ten, each listed so you can check yours for gaps. Your hostname must be visible in every one where it can be, and the only captures that do not need it are ones where it cannot appear, such as Wireshark windows and browser windows. None of these is one of those. Put each capture inline in your document with a caption added by Word. Screenshots uploaded separately in Canvas are not in your packet and do not count.

### Key Terms
- None.

### Think About This
1. Which of these ten do you already have?
2. Which one would you most likely have to retake?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 19: Required Screenshots, Lab 4.2

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Screenshots From Lab 4.2"
- `subhead`: "Hostname visible wherever it can be"
- `columns`: "File | What it shows"

### Rows
1. `11-alamo-hash-format.png` | the hash file with prefix and salt visible
2. `12-sha512-format-closeup.png` | one entry, three parts labeled
3. `13-john-linux-autodetect.png` | John's load message with the salt count
4. `14-john-linux-attack.png` | John running, speed visible
5. `15-john-linux-results.png` | John's cracked passwords
6. `16-man-shadow-format.png` | the shadow format manual page
7. `17-man-crypt-algorithms.png` | the supported algorithm prefixes
8. `18-hashcat-linux-attack.png` | Hashcat running, speed visible
9. `19-hashcat-linux-results.png` | Hashcat's cracked hashes
10. `20-alamo-results-table.png` | your eight-account results table

### Video Script
And here are the second ten, from Lab four point two, numbered eleven through twenty. Together with the first ten, they make the twenty the packet requires. A qualifying capture is readable, comes from this module's labs, shows your hostname, and sits inline in the document next to the text that uses it. Duplicates count once, and a capture that is not readable is evidence of nothing. If you are short, retake one now rather than discovering the gap while you are compiling.

### Key Terms
- None.

### Think About This
1. Which captures anchor your platform comparison?
2. Where does each one sit in your findings?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 20: Submitting EP 4

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "Submitting EP 4"
- `subhead`: "One file, the right file, in time"

### Callouts
1. `ONE FILE` | A single Word document | Part I then Part II in one .docx. No PDF, and no separate files.
2. `RIGHT FILE` | Open what you submitted | Check it in Canvas: your finished packet, not the assignment sheet, the blank template or an earlier lab.
3. `EARLY` | Submit early | At least ten minutes before the deadline, even if it is not perfect. Submissions are unlimited.

### Video Script
Three things before you finish. First, submit a single Word document with Part one and Part two in it, in that order, to the Module 4 Engagement Packet assignment in Canvas. A PDF will not be accepted, and neither will separate files. Second, after you submit, open what you submitted in Canvas and confirm that it is the right file: your finished packet, not the assignment sheet, the blank template, or an earlier lab's packet. Third, submit at least ten minutes early, even if it is not perfect, because submissions are unlimited and a seventy beats a zero.

### Key Terms
- None.

### Think About This
1. What would you check first in Canvas?
2. Why submit before the last few minutes?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html

---

## Slide 21: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ep 4"
- `title`: "What's Next"
- `subhead`: "Module 5 changes client and focus"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you scan for vulnerabilities."
- `philo_body`: "Module 5 turns to vulnerability assessment and risk prioritization for a new client."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-4-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
After this packet you have finished Module four. Next is Module five, where you work with a new client, LoneStar DevOps, on vulnerability assessment and risk prioritization. Lab five point one introduces vulnerability scanning methodology, and the sheet suggests starting to review the textbook chapters on infrastructure security and on risk management to prepare. The Alamo work shows the purple team idea well: the same cracking results tell an attacker how little protects an account and tell a defender what to fix first. The module four help channel on Discord is the main place to ask for help until then. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What does the same result tell an attacker and a defender?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_3_Password_Security_Assessment.html
