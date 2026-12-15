# SCORE Slide Guide: Scoring Your Findings: C V S S, the Risk Matrix, and Priority

**Deck ID:** SCORE
**Title:** Scoring Your Findings: C V S S, the Risk Matrix, and Priority
**Source structure:** Draft outline, one video. A page video: it narrates a course support page, not a lab or a chapter.
**Source content:** scoring_guide.json (spring-2027 branch, 2026-12-12). Nothing here comes from memory.
**Target length:** about 7 minutes
**Last updated:** 2026-12-12

**Conventions.** Professor voice, no character or client contact named, no em-dashes, no command read aloud, no dates (the page carries those), no raw point values (percentages and weights only). Kicker on every slide is the lowercase deck kicker `scoring guide`. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Sources live only in this guide. Spoken as A B C one two three, C V S S, C V E, N I S T, F E R P A.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Scoring Your Findings • C V S S, the Risk Matrix, and Priority"

### Video Script
This video walks through the Scoring Guide. By the end you will know why every finding gets two different numbers, how to produce each one, and how to decide what the client fixes first.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 2: Two Scores, Two Questions

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "scoring guide"
- `title`: "Two Scores, Two Questions"
- `subhead`: "Do not treat them as one number"
- `section_kicker`: "THE BIG IDEA"
- `card_heading`: "Every finding gets two scores."
- `lead`: "They answer different questions."

### Bullets
- C V S S: how dangerous in the abstract.
- Risk: how dangerous to this client.
- C V S S lives on each finding.
- Risk lives in the Risk Analysis.

### Video Script
Here is the one idea to hold onto. Every finding gets two different numbers, and they answer two different questions. The C V S S base score says how dangerous the vulnerability is in the abstract, regardless of who owns the system. The risk score says how much it actually threatens this client, given their business, assets, and exposure. A scanner can hand you the first. Only you can supply the second. Most of the confusion comes from treating them as the same number.

### Key Terms
- C V S S: Common Vulnerability Scoring System; a standard, client-independent severity score.
- Risk score: Likelihood times impact, for this specific client.

### Think About This
1. What will you do differently after this?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 3: When They Disagree

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "scoring guide"
- `title`: "When They Disagree"
- `subhead`: "That is the valuable part"
- `section_kicker`: "THE PAYOFF"
- `card_heading`: "Disagreement is the most useful thing in your report."
- `lead`: "A high score on a throwaway asset versus a medium score on the crown jewels."

### Bullets
- The judgment a client pays a consultant for.
- Business risk wins, if you explain why.
- Context-free consistency is C V S S strength.
- Context is the whole point of the risk score.

### Video Script
When the two scores disagree, that disagreement is the most valuable thing in your report. A high C V S S bug on a throwaway asset and a mid C V S S bug on the crown jewels is exactly the judgment a client pays a consultant for. C V S S does not know anything about your client, and that is its strength: an analyst in San Antonio and a vendor in Berlin score the same bug the same way. The risk score is the opposite. It exists to bring the client's context back in.

### Key Terms
- None.

### Think About This
1. Which of your findings might disagree?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 4: Scoring With C V S S

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "scoring guide"
- `title`: "Scoring With C V S S"
- `subhead`: "Eight metrics, in plain language"

### Callouts (label | heading | body)
- WHERE AND HOW | Attack vector and complexity | Where the attacker must be, and how hard the exploit is once there. Different axes.
- WHAT THEY NEED | Privileges and user interaction | Access required first, and whether a victim must click.
- BLAST RADIUS | Scope, then C I A | Can it escape its boundary, and what does it cost in confidentiality, integrity, and availability.

### Video Script
Score every finding on the official FIRST calculator, version three point one. If the vulnerability already has a published C V E, look up its three point one vector on the N V D, but still understand why each metric is set that way, because you will defend it. If there is no single C V E, like default credentials or a leftover account, walk the calculator yourself. The eight metrics are small, concrete questions. The classic mix-up is attack vector versus attack complexity. Vector is where the attacker stands. Complexity is how hard the exploit is once they are there. Scope changed is the biggest multiplier, so use it carefully. Watch out for old entries showing version two, which does not line up.

### Key Terms
- Attack vector: Where the attacker has to be.
- Scope: Whether the damage can cross a security boundary.

### Think About This
1. Which metric do you most often confuse?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 5: From Score to Severity

**Layout:** stats
**Image:** NEW

### Card content
- `kicker`: "scoring guide"
- `title`: "From Score to Severity"
- `subhead`: "The official bands"
- `lead`: "Zero to ten maps to a label."

### Stats (label | value)
- CRITICAL | 9.0 to 10.0
- HIGH | 7.0 to 8.9
- MEDIUM | 4.0 to 6.9
- LOW | 0.1 to 3.9

### Bullets
- Zero point zero is none or informational.
- Carry the vector string into the report.
- Add one sentence of rationale.
- A score nobody can defend is worth nothing.

### Video Script
The calculator returns a number from zero to ten, which maps to a severity label: nine to ten is critical, seven to eight point nine is high, four to six point nine is medium, and zero point one to three point nine is low. Carry two things into the report for every finding: the vector string the calculator produces, which is the receipt that lets anyone reconstruct your number, and one sentence on why you set the metrics that way. A score with no explanation is just a number, and a number nobody can defend is worth nothing to a client.

### Key Terms
- Vector string: The compact code that records every metric choice.

### Think About This
1. Which number surprises you?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 6: The Five by Five Risk Matrix

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "scoring guide"
- `title`: "The Five by Five Risk Matrix"
- `subhead`: "Likelihood times impact"
- `section_kicker`: "CLIENT CONTEXT"
- `card_heading`: "Now switch hats."
- `lead`: "Each finding gets a likelihood from one to five and an impact from one to five."

### Bullets
- Likelihood: rare to almost certain.
- Impact: negligible to catastrophic.
- Think in the client's specifics.
- Risk equals likelihood times impact.

### Video Script
Now switch hats. Every finding gets a likelihood from one to five and an impact from one to five, and risk is the two multiplied. For likelihood, ask whether the thing is exposed to the internet, whether working exploit code exists, and whether the attacker needs credentials first. For impact, think in the client's specifics, not generic severity: what data lives on the asset, what the business depends on, what breaks. Two findings with identical C V S S can land on completely different impact rows purely because of which asset they touch. That is correct. That is the point.

### Key Terms
- Likelihood: How probable exploitation is, here.
- Impact: What it costs the client if it happens.

### Think About This
1. What is your client's most valuable asset?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 7: Risk Bands

**Layout:** stats
**Image:** NEW

### Card content
- `kicker`: "scoring guide"
- `title`: "Risk Bands"
- `subhead`: "Color the grid"
- `lead`: "Multiply, then band it."

### Stats (label | value)
- CRITICAL | 15 to 25
- HIGH | 10 to 14
- MEDIUM | 5 to 9
- LOW | 1 to 4

### Bullets
- Plot all ten findings on the grid.
- The visual is what the executive reads.
- Top-right red quadrant beats a raw number.
- Translate the technical into the business.

### Video Script
Multiply likelihood by impact, then band the result: fifteen to twenty-five is critical, ten to fourteen is high, five to nine is medium, one to four is low. Plot all ten findings on the five by five grid. That visual is what the executive actually reads. A top-right red quadrant lands faster than a nine point eight ever will. Translating the technical into the visual and the business is the whole job of this section.

### Key Terms
- None.

### Think About This
1. Which number surprises you?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 8: Business Priority Wins

**Layout:** two_column
**Image:** NEW

### Card content
- `kicker`: "scoring guide"
- `title`: "Business Priority Wins"
- `subhead`: "When the numbers diverge"
- `left_kicker`: "LOWER SCORE"
- `left_heading`: "Crown jewels first"
- `right_kicker`: "HIGHER SCORE"
- `right_heading`: "Public surface second"

### Left bullets
- Default credentials on the customer database.
- Moderate C V S S, but it exposes every customer.
- This is the top priority.

### Right bullets
- A critical bug on the public marketing site.
- Huge number, but not the data store.
- High, not top.

### Video Script
Part three is the payoff for producing two scores. When they disagree, business risk wins, as long as you explain why. Picture default root credentials on the customer database with a moderate score, and a severe injection bug on the public marketing site. Rank purely by C V S S and you hand the client a report that puts the marketing site bug above the one that leaks their entire customer base, and they would be right to fire you. Also weigh what the client can actually do: a small team, no staging environment, a short window. Lead with quick wins, like disabling a stale account, changing a default password, and rotating exposed keys.

### Key Terms
- Quick win: A fix that is cheap and removes real risk right away.

### Think About This
1. What is your client's fastest meaningful fix?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 9: Make Your Scores Agree

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "scoring guide"
- `title`: "Make Your Scores Agree"
- `subhead`: "Before you export"

### Callouts (label | heading | body)
- MATCH | Label equals score | Do not call it Critical and score it 6.4.
- EXPLAIN | Why risk differs | Say why, in the client's terms, or the section loses its point.
- DIFFERENTIATE | No uniform high | Ten findings all rated high with no reasoning is the most common loss.

### Video Script
Your two scores may point in different directions, but they must be internally consistent and explained. The severity label on a finding must match the C V S S score you gave it. Your risk rating may differ from raw C V S S, but only if you say why. The most common way to lose risk analysis credit is a uniform high on all ten findings with no reasoning, so differentiate them. And a finding must carry the same severity everywhere it appears: findings, risk analysis, and executive summary. Ratings that drift read as carelessness.

### Key Terms
- None.

### Think About This
1. Do your three sections agree on every severity?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 10: Sources Worth Citing

**Layout:** concept
**Image:** NEW

### Card content
- `kicker`: "scoring guide"
- `title`: "Sources Worth Citing"
- `subhead`: "All meet the quality standard"
- `section_kicker`: "REFERENCES"
- `card_heading`: "Cite these where they support a score."
- `lead`: "Use them in the text, not just the bibliography."

### Bullets
- The FIRST C V S S specification and calculator.
- The N I S T National Vulnerability Database.
- N I S T special publication eight hundred thirty, risk assessment.
- N I S T eight hundred one fifteen, and the OWASP risk rating method.

### Video Script
Here are sources worth citing, and all of them meet the source quality standard. The FIRST C V S S specification and calculator. The N I S T National Vulnerability Database. N I S T special publication eight hundred thirty, the guide for conducting risk assessments, which is the likelihood and impact method. N I S T special publication eight hundred one fifteen, on security testing. And the OWASP risk rating methodology. Use them in the text where they support a score or a rating.

### Key Terms
- None.

### Think About This
1. Which source will support your first score?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---

## Slide 11: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "scoring guide"
- `title`: "What's Next"
- `subhead`: "Stuck on a finding?"
- `philo_kicker`: "BRING THE WORK"
- `philo_heading`: "Paste your metric choices and your reasoning."
- `philo_body`: "We will work through it together."

### Channels (label | value; four distinct labels, in this order)
- DISCORD | Post in #module-N-help
- EMAIL | john.newsom@utsa.edu, private matters only
- ONE-ON-ONE | Calendly, online or in person
- DROP-IN | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
If you are stuck on a specific finding, bring your metric selections and your reasoning, and we can work it out live. The module help channel on Discord is the main place to ask, and the N is whichever module you are in. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Scoring_Guide.html

---
