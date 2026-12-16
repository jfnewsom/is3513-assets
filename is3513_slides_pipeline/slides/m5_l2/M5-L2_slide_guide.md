# M5-L2 Slide Guide: Engagement Packet 5 (Risk and Vulnerability Assessment Report)

**Deck ID:** M5-L2 (the folder, script and Video/ID stay M5-L2 per the locked "IDs and URLs do not change" rule; the on-slide name is Engagement Packet 5 / EP 5, never "Lab 5.2")
**Title:** Module 5 • Engagement Packet 5: Risk and Vulnerability Assessment Report
**Source structure:** DRAFT outline, 21 slides, built on the EP 1 to EP 4 shape (one slide per checkpoint step, Part I and Part II split out). Generated art on slides 2 and 13. Needs John's review.
**Source content:** pages/labs/json/lab5_2_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 13 minutes narrated (the packet's own time guide is 4 to 6 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `ep 5`. Professor voice. The client, LoneStar DevOps, and its chief executive, Amanda Nguyen, are named, following the EP 1 and EP 3 ruling. The client's lead DevOps engineer, the investor firm and the NEXUS mentors and reviewers the JSON names are not named, and no other character is named. No em-dashes. Commands, flags, account names, file names other than the required screenshot files, and menu paths and keyboard shortcuts are never read aloud and none appears on a slide: the assignment sheet owns them. No scanner finding, CVE, score, count of findings or deduction amount appears anywhere. Acronyms are spelled with spaces in the Video Script (C V S S, C V E, A I, V M, A B C one two three); NIST is spoken as the dictionary alias, and SHA would be spoken as a word. The title slide's notes are only the opening line. Slides 18 and 19 use the table layout with every entry listed, 10 rows each. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says.

**Screenshot count.** This packet has no captures of its own. The JSON's screenshot table lists the twenty from Lab 5.1, and the packet must contain at least twenty qualifying ones. They are split across two table slides so every entry is listed individually. The deck uses no screenshots as images.

**Hostname rule (John, 2026-12-03).** The VM hostname must be visible in every screenshot except where it cannot be included, such as Wireshark windows on the host and browser windows. This packet's Minimum Requirements and checklist say the VM name must be visible in all terminal screenshots, which agrees. The calculator and national database captures are browser windows and are the exceptions.

**Duck hunt framing (John, 2026-12-03).** The clean-up checkpoint (8) has its own Go Duck Hunting slide, per the ruling that EP slides use the whole framing: ducks mark every spot to clear, "replace it if you need it, delete it if you do not", search for the duck until none remain, and delete the instruction box too. Square brackets are retired: the deck says nothing about brackets or a leftover-placeholder penalty, and the JSON's "Leftover Brackets Cost You" callout and bracket search step are expected to follow the duck framing.

**Items for John, not on any slide.** (1) The sheet's time guide labels do not line up with the checkpoint tabs (for example it files the executive summary under CP3 while the tab is checkpoint 4); the deck uses the tab numbers, 1 to 8. (2) The screenshot table and the roadmap step name an account in a file name and an example; the required file name `10-ssh-jdavis.png` is shown on slide 18 because students must use it exactly, which conflicts with the "no account names on slides" rule, so you may want it renamed on the sheet. (3) The sheet's Final Assembly tab still says "Maya Rodriguez" and other characters in the reflection prompt; the deck names none.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 5 • Engagement Packet 5: Risk Assessment Report"

### Video Script
Welcome to Engagement Packet five. You have done the assessment. Now you turn it into a report two very different readers can use.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab52-02-findings-to-report.png (see M5-L1_L2_image_prompts.md)

### Card content
- `kicker`: "ep 5"
- `title`: "What This Deck Covers"
- `subhead`: "From findings to a finished report"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "A report is how your work reaches the people who act."
- `lead`: "This packet assembles Lab 5.1 into one deliverable for an executive and an engineer."
- (bullets below)

### Bullets
- Set up the template and compile from Lab 5.1.
- Write the executive summary and methodology.
- Present the findings, the risk analysis and the roadmap.
- Clean up, check, and submit.

### Video Script
This is the capstone of Module five. You are not starting from scratch. Your vulnerability inventory, your scores, your risk matrix and your roadmap draft came out of Lab five point one, and the sheet says you are already about half to three quarters done. What is new here is the cover, the executive summary, the finalized roadmap, the long term recommendations, your reflection and the polish. We will go through the eight checkpoints in order: set up the document, the timesheet, the runbook, the executive summary and methodology, the technical findings and risk analysis, the roadmap, the final assembly, and the clean up. The whole point is multi audience communication: the same facts, told once for the person who funds the fix and once for the person who does it.

### Key Terms
- Engagement packet: the Word document with your internal work and the client report.
- Multi-audience communication: writing the same findings for readers with different needs.

### Think About This
1. Which part of this packet is new work for you?
2. Who are the two readers of your report?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 3: Welcome Back to LoneStar DevOps

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Welcome Back to LoneStar DevOps"
- `subhead`: "One client, a deadline, two readers"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "The report has to work for investors and for engineers."
- `lead`: "LoneStar DevOps needs a written assessment before an enterprise prospect will sign."
- (bullets below)

### Bullets
- The client is LoneStar DevOps, a Series B startup.
- Its chief executive, Amanda Nguyen, presents to investors in a week.
- Its lead engineer needs a plan her team can carry out.
- The report must serve both without rewriting.

### Video Script
Your client is still LoneStar DevOps. A Fortune five hundred prospect will not sign without a written vulnerability and risk assessment, and the chief executive, Amanda Nguyen, presents to investors in a week. She put it simply: she needs a document she can hand to the prospect's security team without rewriting it. The lead DevOps engineer needs something different, an actionable order of work, with the testing required and the downtime implications, because she cannot fix what she does not understand. So you are writing for two readers with different jobs. One decides, and one does. Keep both in mind for every section.

### Key Terms
- Series B: a later round of startup funding, which brings investor scrutiny.
- Due diligence: the careful review an investor or customer does before committing.

### Think About This
1. What does the executive need that the engineer does not?
2. What does the engineer need that the executive does not?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 4: The Engagement Packet

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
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
By now the structure is familiar. The Engagement Packet is one Word document with two parts, always in the same order. Part one is internal: your timesheet, your runbook and your analyst reflection. Part two is the client deliverable: the cover page, the executive summary, the table of contents, the methodology, the findings, the risk analysis, the recommendations, an appendix and your references. You do not build it from a blank page. The course provides a template with the cover, both parts, every heading and an automatic table of contents already in place, and the Engagement Packet Guide explains how to fill it in. Use Word's built in features for the table of contents, page numbers and citations. Submit one Word file. A PDF will not be accepted.

### Key Terms
- Internal packet: the part of the work that stays inside your own firm.
- Appendix: supporting material, such as raw output, placed at the end of the report.

### Think About This
1. Which part of the packet does the client never see?
2. Why use the template instead of a blank page?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 5: Integrity

**Layout:** warning
**Image:** none

### Card content
- `kicker`: "ep 5"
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
This slide gets the warning because your name goes on this document. The packet's grading rules list what earns an automatic zero: no submission, A I generated content, fabricated screenshots, shared work, the wrong file format, or any academic integrity violation. Using A I as a tutor, to understand a command, to explain a scoring vector, or to improve your own writing, is allowed. Having it write your work is not. The sheet's own example of good practice is asking an A I to explain a scoring string, then checking it against the official calculator before you write your finding. When you did use A I, say so in your analyst reflection, with where and how you checked it. And remember what this packet is built on. Every finding is backed by a screenshot from your own machine. A made up capture is the one thing a client cannot forgive.

### Key Terms
- Academic integrity: submitting your own work and being honest about any help you used.
- Fabricated evidence: output or an image showing something that did not actually happen on your system.

### Think About This
1. Where would an A I tutor help you here?
2. How will you verify what it tells you?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 6: Set Up Your Document

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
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
Checkpoint one is five minutes of setup before you write a word. Download the template and open it in desktop Microsoft Word, not Word for the web, not Google Docs, not a preview app, because those cannot create the captions, cross references and citation fields this packet is graded on. Turn on the Navigation Pane and leave it open for the whole engagement. It is how you catch a broken heading before it reaches the table of contents. Then set the two document properties that tie the file to you: the author, and a custom property holding your A B C one two three, which has to match the hostname in your screenshots. Fill in the cover page by hand, because nothing on it fills itself in. Then save, and keep saving as you go. The sheet is blunt about why: document mechanics were the largest avoidable point loss last term, and none of it was about security. And the four mechanics still apply: captions, cross references, citations and the bibliography all come from Word, never from typing.

### Key Terms
- Navigation Pane: a Word sidebar listing your headings in order.
- Document property: information stored inside the file, such as the author.

### Think About This
1. Why does the abc123 property have to match your screenshots?
2. Which mechanic do you most need to practice?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 7: Compile From Lab 5.1

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Compile From Lab 5.1"
- `subhead`: "You are already well on your way"
- `section_kicker`: "BEFORE YOU START"
- `card_heading`: "Import what you built, then add the new work."
- `lead`: "Your inventory, scores, matrix and roadmap draft are already done."
- (bullets below)

### Bullets
- Bring in your methods and results from Lab 5.1.
- Place your screenshots next to the text that uses them.
- Count your captures first, and find any gaps.
- New here: summary, roadmap, recommendations, reflection.

### Video Script
This is not starting over. From Lab five point one you have the environment details, your scan methodology and results, your WordPress findings, your credential testing, your top ten with rationale, your scores and severity ratings, your risk matrix, a roadmap draft and the screenshots that document all of it. What is new is the cover, the table of contents, the executive summary, the timesheet, the finalized phased roadmap, the long term recommendations, and the reflection, references and appendix. Before you start, count your screenshots. You need at least twenty qualifying ones, and finding a gap now is better than finding it at midnight. If your earlier documentation is sparse, the sheet warns that you should budget more time, because a thin lab makes for a hard report.

### Key Terms
- Qualifying screenshot: a readable capture from this module that shows your abc123 and sits inline next to its text.
- Compilation: assembling earlier work into one finished document.

### Think About This
1. Which of your Lab 5.1 captures would you check first?
2. What will cost the most time if your notes are thin?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 8: Part I, Timesheet and Runbook

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Part I: Timesheet and Runbook"
- `subhead`: "Justify your time, make your work repeatable"
- `section_kicker`: "CHECKPOINTS 2 AND 3"
- `card_heading`: "Part I proves the work happened and can be repeated."
- `lead`: "It stays inside your firm: your hours, and a procedure another analyst could follow."
- (bullets below)

### Bullets
- Timesheet: Lab 5.1 as training, this packet as billable.
- Give an internal subtotal, a client subtotal and a total.
- Runbook: document what you actually did, and why.
- Put each screenshot under the tool that produced it.

### Video Script
Checkpoints two and three are Part one. The timesheet covers both assignments: Lab five point one is internal training, and this packet is client billable to LoneStar DevOps, with an internal subtotal, a client billable subtotal and a grand total. Use specific activity names. Did lab is not a line item, and your scanning and analysis work from Lab five point one belongs on the timesheet as training. Entries that do not reflect actual work raise flags in a real firm. The runbook is how NEXUS builds institutional knowledge, and the test is whether another analyst could repeat the whole assessment from scratch. Cover the environment, the scans with the exact options you used, your scoring method and why you chose your top ten, your risk matrix framework, and lessons for next time. Do not copy the lab instructions. Document what you actually did, with context for why you ran each step, and put your screenshots under the tool that made them.

### Key Terms
- Billable hours: time a client pays for, as opposed to internal training time.
- Institutional knowledge: what a firm keeps so work survives any one person leaving.

### Think About This
1. Which of your Lab 5.1 hours are training and which are billable?
2. Could a colleague repeat your scans from your runbook?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 9: The Executive Summary

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "The Executive Summary"
- `subhead`: "The page the investors will actually read"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "One page, plain English, no jargon."
- `lead`: "If you cannot explain the risk plainly, you do not yet understand it well enough."
- (bullets below)

### Bullets
- One page maximum, and no exceptions.
- State the overall risk in one or two sentences.
- Count findings by severity, with no C V E numbers.
- End with two or three recommendations tied to the business.

### Video Script
The executive summary is the most important page in the report. The investors will not read the rest. So it is one page, a hard limit, and going over it is penalized. State the overall risk posture in a sentence or two, count the findings by severity in plain language, with no C V E numbers on this page, and give the top two or three recommendations framed around the company's funding trajectory and operational continuity. It is board readable: no first person, no command output, and nothing a non technical executive would not know. The easiest way to fail is to be too technical, so if you mention a C V S S score or a C V E identifier, rewrite the sentence in plain English. And end with a specific action. An executive needs to know what to do next. If the chief executive can read it and understand it in three minutes, it works.

### Key Terms
- Risk posture: the overall level of risk an organization is exposed to.
- Board-readable: written so a non-technical executive can understand it.

### Think About This
1. Which sentence in your summary would an investor skip?
2. What is the one action you want the executive to take?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 10: The Methodology

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "The Methodology"
- `subhead`: "How you worked, for a client reader"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Say what you did and where it stopped."
- `lead`: "Three or four paragraphs written for the client, not for security peers."
- (bullets below)

### Bullets
- Describe the phases, from discovery to prioritization.
- State what was in scope and what was not.
- Name the tools at a high level only.
- Per-option detail belongs in your runbook.

### Video Script
Next in Part two is the methodology: three or four paragraphs written for the client, not for security peers. Describe the phases of the engagement, from finding what is there, to identifying the services, to finding the vulnerabilities, to scoring them, to prioritizing by risk. State the scope and its limits: the infrastructure that was in scope, and what was not. Name the tools at a high level. The exact options belong in your runbook, not here. This section also sets expectations, and that is worth getting right. What you produced is a vulnerability assessment, which finds and rates weaknesses. It is not a penetration test, which goes further and tries to exploit them. Looking up that difference is one of the sheet's research prompts, and it matters because the client should know exactly what they are getting.

### Key Terms
- Scope: the systems and activities an engagement covers, and those it does not.
- Vulnerability assessment: finding and rating weaknesses, without exploiting them.

### Think About This
1. What was out of scope for your assessment?
2. How would you explain the difference from a penetration test?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 11: Technical Findings

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Technical Findings"
- `subhead`: "What the engineer needs to fix it"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Every finding tells the engineer what, where and why."
- `lead`: "Compile your top ten into a client report format, highest severity first."
- (bullets below)

### Bullets
- Number each finding and give it a descriptive title.
- Give severity, affected service, description and evidence.
- State the impact in business terms.
- Add a one-line recommendation for each.

### Video Script
Checkpoint five is the technical heart. Compile your top ten from Lab five point one in a client report format, numbered, with a descriptive title, ordered by severity with the highest first. For each finding give a severity rating backed by your C V S S three point one score, the affected host or service from your scans, a description with the specific C V E identifiers and the scoring vector, the evidence, meaning a reference to your screenshot, an impact statement in business terms, and a one line recommendation. The full fix lives in the roadmap. Three mistakes cost the most. Pasting raw scanner output into the findings: terminal dumps belong in the appendix. Missing evidence: every finding needs a supporting screenshot. And inconsistent severity: the written label must match your score. The engineer told you what she needs: the order, the testing, the downtime implications.

### Key Terms
- Severity rating: critical, high, medium, low or informational, backed by a score.
- Evidence: a screenshot or output that supports a finding.

### Think About This
1. Does each finding's label match its score?
2. Which finding has the weakest evidence right now?

**Source:** https://www.first.org/cvss/v3.1/specification-document

---

## Slide 12: Risk Analysis

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Risk Analysis"
- `subhead`: "Answer the question: so what?"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Every finding needs a reason it matters to this client."
- `lead`: "A uniform label with no logic is not an analysis."
- (bullets below)

### Bullets
- Show likelihood and impact for each finding.
- Include the color-coded five by five matrix.
- Use the client's own business context.
- Explain why each finding matters, one by one.

### Video Script
The risk analysis is where you answer so what, for each finding. Show the likelihood and impact reasoning, and include the five by five matrix with every finding plotted and color coded, so the spread is visible at a glance. Ground it in this client's business: a software startup in Series B due diligence, whose infrastructure is the product. Differentiate your reasoning. If every finding is simply labelled high risk, with no logic behind it, you have not analyzed anything. The OWASP risk rating method is one framework you can cite, and it defines risk as likelihood multiplied by impact, with a note that business impact is worth more than technical impact when you have that information. Whichever framework you cite, the question is the same: why does this matter to the chief executive, and to the team that has to fix it?

### Key Terms
- Likelihood: how probable it is that a weakness is exploited.
- Business impact: what a weakness would cost the organization.

### Think About This
1. Which finding matters most to this client, and why?
2. Which framework will you cite?

**Source:** https://community.owasp.org/OWASP_Risk_Rating_Methodology

---

## Slide 13: The Phased Roadmap

**Layout:** concept
**Image:** NEW: lab52-05-remediation-roadmap.png (see M5-L1_L2_image_prompts.md)

### Card content
- `kicker`: "ep 5"
- `title`: "The Phased Roadmap"
- `subhead`: "A sequence, not a list"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "A flat list of fixes is not a roadmap."
- `lead`: "Sequence matters: show early progress, then build toward the harder work."
- (bullets below)

### Bullets
- Phase one, week one: quick wins and critical items.
- Phase two, weeks two and three: high-priority fixes.
- Phase three, week four and beyond: medium items and hardening.
- Separate Monday-morning fixes from next-quarter budget items.

### Video Script
Checkpoint six is the roadmap, expanded from your Lab five point one draft into a phased plan. Phase one, week one, is the quick wins and the critical items, the fixes that take minutes and remove real risk, like disabling an account that should not exist or changing a default credential. Phase two, weeks two and three, is the high priority remediations. Phase three, week four and beyond, is the medium priority work and hardening. Separate the Monday morning fixes, low effort and immediate impact, from the next quarter budget items, which take more effort and are strategic. Each recommendation says what to do, how much effort it takes, and its priority window, and each maps to one or more findings. A list of fixes is not a roadmap. Sequence is the roadmap.

### Key Terms
- Phase: a stage of the plan with its own timeline and priorities.
- Hardening: reducing a system's attack surface and tightening its configuration.

### Think About This
1. Which fix belongs in the first week?
2. Which items need budget, and for which quarter?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 14: Fit the Constraints

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Fit the Constraints"
- `subhead`: "Realistic for two engineers"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "A plan the team cannot carry out is not a plan."
- `lead`: "Show you understand the client's limits, and how to check each fix."
- (bullets below)

### Bullets
- Two engineers, a limited budget and a four-week window.
- No downtime: plan maintenance windows.
- Add testing and validation steps after each fix.
- Where it applies, name the matching control framework.

### Video Script
A roadmap has to survive contact with the client's reality. The team is two engineers with a limited budget and about four weeks, and the portal cannot go down. Acknowledge those constraints and make every recommendation feasible within them. After each remediation, say how to test and validate that it worked, and consider downtime and maintenance windows. Where it helps, indicate which control framework a recommendation aligns with: the C I S Controls, NIST special publication eight hundred fifty three, or the NIST Cybersecurity Framework. The sheet also points out that remediation is not a one time event. It is a continuous cycle of discover, assess, prioritize, remediate and verify, and a vulnerability management program is that cycle made routine. Say so in your long term recommendations.

### Key Terms
- Validation: testing after a fix to confirm the weakness is really gone.
- Vulnerability management: the continuous cycle of finding, ranking, fixing and rechecking weaknesses.

### Think About This
1. How would you test that your top fix worked?
2. What would a two-person team have to defer?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 15: Reflection and References

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Reflection and References"
- `subhead`: "The last pieces of the packet"
- `section_kicker`: "CHECKPOINT 7"
- `card_heading`: "Be specific, and cite sources that count."
- `lead`: "Honest reflection earns credit. Filler does not."
- (bullets below)

### Bullets
- Self-audit: where your time went and why.
- Professional reflection: what you would do differently.
- A I methodology: where it helped and how you checked.
- At least ten references, and the textbook is not one.

### Video Script
Checkpoint seven is the final assembly. Part one ends with your analyst reflection in three parts. A timesheet self audit: which task took disproportionately long, what made it slow, and what you would do differently. A professional reflection: what worked, what did not, and what you would change if you ran this assessment again next semester, with specifics. And an A I methodology reflection: where A I helped and how you validated what it told you. Saying you did not use A I is fine if it is true, but do not claim that if your runbook is full of A I explanations. There is no word floor. Then the references: at least ten, none of them the textbook. A reference needs an author, a title, an organization, a link and an access date, and every one must be cited at least once in your text. Google dot com is not a citation. Manual pages, standards, C V E entries and vendor and NIST documentation all count.

### Key Terms
- Reference: a source with author, title, organization, link and access date.
- Citation: a mention in your text that points to a reference.

### Think About This
1. What took you longest, and why?
2. Which ten sources will you cite?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Citations.html

---

## Slide 16: Go Duck Hunting

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Go Duck Hunting"
- `subhead`: "Clear every duck before you submit"
- `section_kicker`: "CHECKPOINT 8"
- `card_heading`: "Every duck is a spot you must clear."
- `lead`: "Replace it if you need it. Delete it if you do not."
- (bullets below)

### Bullets
- Search the document for the duck and take them one at a time.
- Replace each with your real work, or delete it if it does not apply.
- Delete the duck hunt box itself, between the table of contents and Part I.
- When the search finds no more ducks, you are done.

### Video Script
Checkpoint eight starts with a duck hunt. Every duck in your template marks a spot you have to clear before you submit. Replace it if you need it. Delete it if you do not. Search the document for the duck, and take them one at a time. For each one, either replace the duck and the placeholder text or image beside it with your real work, or delete it, like an unused timesheet row or an optional item. The runbook skeleton and the finding card are where many of them hide. The box of instructions between the table of contents and Part one is itself scaffolding, so it has a duck too, and you delete the whole box before you submit. When the search finds no more ducks, you are done. A duck left in a submitted packet means that part was not finished, and a client would read it the same way.

### Key Terms
- Placeholder: template text or an image meant to be replaced or removed before submission.
- Scaffolding: material that helped you build the packet and does not belong in the final one.

### Think About This
1. Which ducks will you replace, and which will you delete?
2. Why does the instruction box get deleted too?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 17: Clean Up and Submit

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Clean Up and Submit"
- `subhead`: "Then refresh everything Word computes"
- `section_kicker`: "CHECKPOINT 8"
- `card_heading`: "Strip out the scaffolding and refresh the machinery."
- `lead`: "After the duck hunt, make Word refresh what it computes for you."
- (bullets below)

### Bullets
- Refresh every field, then rebuild the whole table of contents.
- Check that the table of contents matches the Navigation Pane.
- Check your abc123 survived in the document properties.
- Look at every screenshot at full size.

### Video Script
After the duck hunt, refresh every field in the document, then rebuild the entire table of contents, not just the page numbers, because updating only the page numbers leaves a section list that describes a document you no longer have. Read the Navigation Pane top to bottom and compare it with the table of contents. They should agree, with no blank entries and no figure captions in the list. Click through your figure references to make sure they are real fields and point at the right picture, rebuild the reference list and count the entries, and look at every screenshot at full size to make sure it is readable and shows your A B C one two three. Check that your A B C one two three survived in the document properties. Make the field refresh the last thing you do before saving, because editing one more paragraph afterward undoes it. Every one of these problems is avoidable, and none of them is about security.

### Key Terms
- Field: a piece of content Word computes for you, such as a table of contents or a figure number.
- Document properties: information stored inside the file, such as the author.

### Think About This
1. Which leftover would a client notice first?
2. Why make the field refresh the last step?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 18: Required Screenshots, 01 to 10

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Screenshots 01 to 10"
- `subhead`: "From Lab 5.1, VM name visible in terminal captures"
- `columns`: "File | What it shows"

### Rows
1. `01-docker-containers.png` | the container and its four services
2. `02-service-connectivity.png` | the customer portal responding
3. `03-second-service.png` | a second service responding
4. `04-host-discovery.png` | the container found on the network
5. `05-combined-scan.png` | services, versions and script findings
6. `06-vuln-scripts.png` | the vulnerability script results
7. `07-version-cve.png` | an outdated version and its C V E
8. `08-wpscan-results.png` | the WordPress scan output
9. `09-mysql-credential.png` | the database credential test
10. `10-ssh-jdavis.png` | the former employee account check

### Video Script
Here is the evidence list for this packet, the same twenty captures from Lab five point one, split across two slides so every one is listed. These are the first ten. The packet needs at least twenty qualifying screenshots, each readable, from this module, showing your A B C one two three, and sitting inline in the Word document next to the text that references it. Twenty earns full credit, and duplicates count once. A documented failure that you captured and explained counts too.

### Key Terms
- None.

### Think About This
1. Which captures do you already have?
2. Which one would be hardest to retake?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 19: Required Screenshots, 11 to 20

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Screenshots 11 to 20"
- `subhead`: "Hostname visible wherever it can be"
- `columns`: "File | What it shows"

### Rows
1. `11-npm-audit.png` | the dependency audit of the development API
2. `12-cvss-calculator-high.png` | a high-score finding in the calculator
3. `13-cvss-calculator-impact.png` | a modest-score, high-impact finding
4. `14-nvd-cve-lookup.png` | the national database record for a C V E
5. `15-vulnerability-scores.png` | your top-ten table with scores
6. `16-risk-scores.png` | likelihood times impact for each finding
7. `17-risk-matrix.png` | the color-coded five by five matrix
8. `18-remediation-roadmap.png` | the sequenced plan with reasons
9. `19-quick-wins.png` | the immediate low-effort fixes
10. `20-top-priorities.png` | your top three, with business reasons

### Video Script
And here are captures eleven through twenty. The calculator and national database captures are browser windows, where your hostname cannot appear, so those are the exceptions. The rest are your own tables and notes. Each one needs a caption made with Word's caption feature, and a cross reference where you mention it, never a typed number. Place each one inline next to the finding or step it supports.

### Key Terms
- None.

### Think About This
1. Which captures are not terminal windows?
2. Where will each one go in your report?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 20: Submitting EP 5

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "Submitting EP 5"
- `subhead`: "One file, the right file, in time"

### Callouts
1. `ONE FILE` | A single Word document | Part I then Part II in one .docx. No PDF, and no separate files.
2. `RIGHT FILE` | Open what you submitted | Check it in Canvas: your finished packet, not the assignment sheet, the blank template or an earlier lab.
3. `EARLY` | Submit early | At least ten minutes before the deadline, even if it is not perfect. Submissions are unlimited.

### Video Script
Three things before you finish. First, submit a single Word document with Part one and Part two in it, in that order, to the Module 5 Engagement Packet assignment in Canvas. A PDF will not be accepted, and neither will separate files. Second, after you submit, open what you submitted in Canvas and confirm that it is the right file: your finished packet, not the assignment sheet, the blank template, or an earlier lab's packet. If you upload the wrong one, that is what gets graded. Third, submit at least ten minutes early, even if it is not perfect, because submissions are unlimited and a seventy beats a zero. Expect grades within a week of the due date.

### Key Terms
- None.

### Think About This
1. What would you check first in Canvas?
2. Why submit before the last few minutes?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html

---

## Slide 21: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ep 5"
- `title`: "What's Next"
- `subhead`: "Module 5 finishes with the exam"
- `philo_kicker`: "MODULE COMPLETE"
- `philo_heading`: "You ran the whole assessment lifecycle."
- `philo_body`: "Next is the Module 5 Exam, covering Chapters 10 and 20."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-5-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
That finishes Module five. You have been through the full security assessment lifecycle, from finding vulnerabilities, through analyzing risk, to a professional report, which are the same skills NEXUS uses with real clients. What remains is the Module five exam, which covers chapters ten and twenty. This module is the purple team idea at its clearest: the attacker's discovery and the defender's prioritization are the same work seen from two sides, and your report served both readers. The module five help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. How did your report serve both an attacker's and a defender's view?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_2_Risk_Vulnerability_Assessment_Report.html
