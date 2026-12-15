# EPG-3 Slide Guide: Engagement Packet Guide, Part 3: The Client Deliverable and Submission

**Deck ID:** EPG-3
**Title:** Engagement Packet Guide, Part 3: The Client Deliverable and Submission
**Source structure:** Draft outline, one video. A page video: it narrates a course support page, not a lab or a chapter.
**Source content:** engagement_packet_guide.json: Part II, Penalties, Word Automation, and Submit tabs (spring-2027 branch, 2026-12-12). Nothing here comes from memory.
**Target length:** about 9 minutes
**Last updated:** 2026-12-12

**Conventions.** Professor voice, no character or client contact named, no em-dashes, no command read aloud, no dates (the page carries those), no raw point values (percentages and weights only). Kicker on every slide is the lowercase deck kicker `engagement packet guide`. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Sources live only in this guide. Template placeholders are called ducks. Spoken as A B C one two three, F nine, dot docx as "Word document".

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Engagement Packet Guide • Part 3: The Client Deliverable and Submission"

### Video Script
This is the last of three videos on the Engagement Packet Guide. It covers the client half of the packet, what gets penalized, the Word tools that save you time, and how to submit.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "What This Deck Covers"
- `subhead`: "Part 3 of 3"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "The document the client actually reads."
- `lead`: "Part II is sixty percent of the packet grade."

### Bullets
- The sections of the client deliverable.
- Findings, good and bad.
- Penalties.
- Word automation and the final checklist.

### Video Script
Here is the map. Part two is the document you hand the client, and it is sixty percent of the packet grade. We cover its sections, how to write a finding the client can act on, what costs you points, the Word tools that do the formatting for you, and the checklist to run before you submit.

### Key Terms
- Client deliverable: The Part II document the client receives.

### Think About This
1. What will you do differently after this?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 3: The Sections of Part II

**Layout:** structure
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "The Sections of Part II"
- `subhead`: "Use the template order"
- `lead`: "Do not invent your own structure."

### Cards (label | heading | body)
- FRONT | Cover and executive summary | One page maximum, board readable.
- MIDDLE | Methodology, findings, risk analysis | Highest severity first.
- BACK | Recommendations and appendix | Prioritized, tied to findings.

### Video Script
Part two follows professional penetration test reporting. It runs: cover page, executive summary, methodology, findings, risk analysis, recommendations, and appendix. The template defines the exact order and headings, so use it and do not invent your own. This section is client-facing, so write like a consultant. No first person, no I was confused, no A I references, no reflections. Recommendations-forward, evidence-backed, professional throughout.

### Key Terms
- None.

### Think About This
1. What would a consultant never write here?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 4: Executive Summary and Methodology

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "Executive Summary and Methodology"
- `subhead`: "Short and plain"
- `section_kicker`: "CLIENT-FACING"
- `card_heading`: "A busy executive reads this and nothing else."
- `lead`: "The executive summary is one page, hard limit."

### Bullets
- What you did, what you found, what to do.
- Plain language an executive can act on.
- Methodology is a high-level overview.
- Command detail belongs in your runbook.

### Video Script
The executive summary is one page maximum, and that limit is hard, not a guideline. It says what you did, what you found, and what to do, in plain language a non-technical executive can act on. The client should be able to read it alone and know what happens next. The methodology section is a brief, client-facing overview of scope, approach, and tools. Command-by-command detail belongs in your runbook, not here.

### Key Terms
- Board readable: Clear enough for a non-technical executive.

### Think About This
1. Could your summary stand alone?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 5: Anatomy of a Finding

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "Anatomy of a Finding"
- `subhead`: "Every field, every time"
- `section_kicker`: "FINDINGS"
- `card_heading`: "Ordered highest severity first."
- `lead`: "Each finding keeps every field."

### Bullets
- Number and title.
- Severity, affected host and port.
- Description, evidence, and impact.
- Recommendation with effort and priority.

### Video Script
Findings are ordered highest severity first, and each one keeps every field: a number, a title, a severity, the affected host and port, a description, the evidence, the impact, and a recommendation. The template includes a finding you can use as your model. The number lets the executive summary and the risk table refer to it. Severity up front tells the reader the urgency. Evidence points to a figure in the packet instead of pasting thirty lines of scan output into the body.

### Key Terms
- Evidence: The figure or appendix item that proves the finding.

### Think About This
1. Does each of your findings have all eight fields?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 6: Findings: Good and Bad

**Layout:** two_column
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "Findings: Good and Bad"
- `subhead`: "Actionable beats vague"
- `left_kicker`: "GOOD"
- `left_heading`: "Specific and actionable"
- `right_kicker`: "BAD"
- `right_heading`: "Vague and unactionable"

### Left bullets
- Names specific C V E numbers and version cutoffs.
- Impact in business terms.
- Recommendation with effort and a priority window.
- References existing figures.

### Right bullets
- "Apache is old."
- No severity, no number.
- "This is bad" is not an impact.
- "Update it" gives no target, timeline, or cost.

### Video Script
A good finding names the specific vulnerabilities and the version cutoff, states the impact in business terms like exposed customer session data, and gives a recommendation with a target version, an effort estimate, and a priority window, so the client can act on Monday. A bad finding says Apache is old and I recommend updating it. There is no severity, no number, no evidence, and no way for the client's I T team to decide whether it is finding number one or finding number fifteen.

### Key Terms
- None.

### Think About This
1. Could your client act on your worst finding tomorrow?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 7: Risk Analysis and Recommendations

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "Risk Analysis and Recommendations"
- `subhead`: "Likelihood times impact, then priorities"
- `section_kicker`: "CONNECTING THE DOTS"
- `card_heading`: "Rate it, then say what to do first."
- `lead`: "Consistency is part of the grade."

### Bullets
- Likelihood and impact for each finding.
- Ratings match your severity labels.
- Recommendations: this week versus this quarter.
- Each one tied to a finding number.

### Video Script
Risk analysis gives each finding a likelihood and an impact, and the ratings must stay consistent with the severity labels you used in the findings. Recommendations are prioritized, what to do Monday morning versus what to plan for the next budget cycle, and each one is tied back to a finding number so nothing floats free. A reader should be able to trace any recommendation back to the evidence behind it.

### Key Terms
- Likelihood and impact: How probable exploitation is, and how costly the result.

### Think About This
1. Do your severity labels agree across sections?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 8: The Appendix and References

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "The Appendix and References"
- `subhead`: "The audit trail"
- `section_kicker`: "EVIDENCE"
- `card_heading`: "Without it, your findings cannot be verified."
- `lead`: "The appendix holds the supporting material."

### Bullets
- Scrubbed raw tool output.
- Extra screenshots.
- Your references.
- Missing appendix costs twenty percent.

### Video Script
The appendix is the audit trail. It holds the scrubbed raw tool output, extra screenshots, and your references. Without it, your findings cannot be verified, so a missing appendix costs twenty percent. You need at least ten properly formatted references, and each must be cited at least once in the body, because bibliography-only entries do not count. The textbook does not count toward the ten. Use Word's citation tools and generate the bibliography. Never type it by hand.

### Key Terms
- Bibliography: The reference list Word generates from your sources.

### Think About This
1. Is every reference cited in your body text?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 9: What Gets Penalized

**Layout:** stats
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "What Gets Penalized"
- `subhead`: "Screenshots and references"
- `lead`: "Transparent and pre-curve."

### Stats (label | value)
- SCREENSHOTS | 20
- PER SHORT | 2.5%
- REFERENCES | 10
- PER MISSING | 5%

### Bullets
- Twenty qualifying screenshots earns full credit.
- Each one short costs two and a half percent.
- Ten references; each missing one costs five percent.
- Combined deductions cap at one hundred percent.

### Video Script
Documentation deductions are set by how serious each failure would be in a real engagement. Each qualifying screenshot short of twenty costs two and a half percent. Each missing reference below ten costs five percent, and every reference must be cited in the body. Three screenshots short is seven and a half percent. Six references is twenty percent. No subjectivity, no negotiation, no surprises, and combined deductions cap at one hundred percent. If you do the work in good faith, you will rarely meet them.

### Key Terms
- None.

### Think About This
1. How many screenshots do you have so far?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 10: The Formatting Penalties

**Layout:** stats
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "The Formatting Penalties"
- `subhead`: "Mechanical and avoidable"
- `lead`: "Five rules, all easy."

### Stats (label | value)
- NO APPENDIX | 20%
- SUMMARY OVER ONE PAGE | 10%
- NO COVER | 5%
- TOC MISSING OR TYPED | 5%

### Bullets
- Fields not updated also costs five percent.
- That means visible reference errors or stale figure numbers.
- Control A then F nine fixes it.
- The table of contents must come from heading styles.

### Video Script
The formatting penalties are mechanical. A missing appendix is twenty percent. An executive summary over one page is ten. A missing cover page is five, a missing or hand-typed table of contents is five, and fields that were not updated, meaning visible reference errors or stale figure numbers, is five more. All of them are avoidable. Generate the table of contents from heading styles, keep the summary to one page, and update all fields before you submit.

### Key Terms
- Heading styles: Word styles that let it build the table of contents.

### Think About This
1. Which of these have you checked?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 11: Word Does the Formatting

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "engagement packet guide"
- `title`: "Word Does the Formatting"
- `subhead`: "Do not hand-format"

### Callouts (label | heading | body)
- TABLE OF CONTENTS | Already populated | Right-click it and update the field.
- CITATIONS | Insert Citation | Add sources, then Bibliography. Never type entries.
- CAPTIONS | Insert Caption | Figures number themselves, and cross-references stay live.

### Video Script
Word generates everything you need from your structure, so do not hand-format. The table of contents is already in the template, and you only right-click it and update the field. For citations, use Insert Citation and Add New Source, tick Show All Bibliography Fields first or you cannot enter a U R L, then insert the bibliography. The style is already A P A, so leave it alone. Captions come from Insert Caption, which numbers your figures, and cross-references stay live if you reorder. Update everything last.

### Key Terms
- Caption: An auto-numbered label like Figure 3.

### Think About This
1. What will you do first?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 12: Something Beats Nothing

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "engagement packet guide"
- `title`: "Something Beats Nothing"
- `subhead`: "If you feel unready"
- `section_kicker`: "DEADLINE"
- `card_heading`: "Submit anyway."
- `lead`: "A partial is graded as partial."

### Bullets
- Late work is not accepted.
- A non-submission is a zero.
- Upload an hour before, then thirty minutes before.
- Your last upload is graded.

### Video Script
If you are near the deadline and do not feel ready, submit anyway. Late work is not accepted, so a partial submission is graded as partial, while no submission is graded as zero. Seventy beats zero, fifty beats zero, thirty beats zero. Upload what you have an hour before the deadline, keep working, upload again thirty minutes before, and once more right before time runs out. Your final upload is the one that gets graded.

### Key Terms
- None.

### Think About This
1. When is your first safety upload?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 13: Before You Submit

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "engagement packet guide"
- `title`: "Before You Submit"
- `subhead`: "A short checklist"

### Callouts (label | heading | body)
- PART I | Internal | Timesheet filled, runbook covers each tool, all three reflections answered honestly.
- PART II | Client | Cover complete, one-page summary, findings ordered, appendix present, ducks gone.
- BOTH | Final steps | Twenty screenshots, ten references, Word document, correct filename, update all fields last.

### Video Script
Here is the checklist. For part one: the timesheet is filled in, the runbook covers each tool with commands and expected output, and all three reflections are answered honestly. For part two: the cover is complete, the executive summary is one page or less, findings are ordered by severity with every field, recommendations are prioritized, you have twenty qualifying screenshots with your A B C one two three visible, and ten quality references. For both: it is a Word document, not a P D F, the filename follows the pattern on the page, and you ran select all and F nine as the very last step.

### Key Terms
- None.

### Think About This
1. What will you check last?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 14: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "engagement packet guide"
- `title`: "What's Next"
- `subhead`: "You have the full guide"
- `philo_kicker`: "ASK EARLY"
- `philo_heading`: "Questions about your own grade go to email, not the open channels."
- `philo_body`: "Ask what belongs where before you write it."

### Channels (label | value; four distinct labels, in this order)
- DISCORD | Post in #module-N-help
- EMAIL | john.newsom@utsa.edu, private matters only
- ONE-ON-ONE | Calendly, online or in person
- DROP-IN | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
That is the whole Engagement Packet Guide. Questions about what belongs in each part are fair game anywhere. Questions about your own grade go by email. The module help channel on Discord is the main place to ask, and the N is whichever module you are in. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---
