# M2-L3 Slide Guide: Engagement Packet 2 (Gulf Coast Certificate Remediation)

**Deck ID:** M2-L3 (the folder, script and Video/ID stay M2-L3 per the locked "IDs and URLs do not change" rule; the on-slide name is Engagement Packet 2 / EP 2, never "Lab 2.3")
**Title:** Module 2 • Engagement Packet 2: Gulf Coast Healthcare
**Source structure:** DRAFT outline, 18 slides, built on the approved EP 1 shape (one slide per checkpoint, CP5 split into Part I and Part II) plus one concept slide for the certificate workflow, which is where the art plan puts `lab23-05`. Needs John's review.
**Source content:** pages/labs/json/lab2_3_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 12 minutes narrated (the packet's own time guide is 4 to 5 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `ep 2`. Professor voice. The client, Gulf Coast Healthcare Partners, and its Chief Information Security Officer, Jennifer Walsh, are named, extending John's 2026-12-02 ruling for EP 1 (client and its executive may be named). No mentor or other character is named; the JSON's reference to a mentor reviewing the timesheet is left out. No em-dashes. Commands, passwords and file paths are never read aloud and none appears on a slide: the assignment sheet owns them. Acronyms are spelled with spaces in the Video Script (T L S, A I, A B C one two three; HIPAA and the Office for Civil Rights are spoken in plain words) so ElevenLabs reads the letters; on-slide text collapses them. Raw point values and deduction amounts are not on slides. The title slide's notes are only the opening line. Slide 16 uses the table layout. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says.

**Screenshot count.** This packet's captures are 18 to 25 (eight), per the JSON screenshot table: two documenting the broken state, three for the certificate work, three for verification. Module 2 runs 01 to 25 in all. `fig-01a-firefox-warning.png` is filed but is an extra, not one of the eight.

**Contradiction for John, not on any slide.** Lab 2.1's JSON says the client was rebuilding after a ransomware incident 18 months ago. This packet's JSON says two years ago. The deck states no timing.

**Duck hunt framing (John, 2026-12-03).** The clean-up checkpoint has its own Go Duck Hunting slide, per John's ruling that EP slides use the whole framing from the 2026-11-29 template work: ducks mark every spot to clear, "replace it if you need it, delete it if you do not", search for the duck until none remain, and delete the instruction box too. Square brackets are retired: the deck says nothing about brackets or a leftover-placeholder penalty, and the template and sheet wording is expected to follow the duck framing.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 2 • Engagement Packet 2: Gulf Coast Healthcare"

### Video Script
Welcome to Engagement Packet two. This is your first billable client engagement: a healthcare client has an expired certificate on its patient portal, and you diagnose it, fix it, and document everything for an audit.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab23-02-expired-certificate.png (see M2-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "ep 2"
- `title`: "What This Deck Covers"
- `subhead`: "From broken to documented"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Diagnose it, fix it, prove it."
- `lead`: "The fix is the short part. The evidence trail is what an auditor reads."
- (bullets below)

### Bullets
- Set up your document, then deploy the client's portal.
- Capture the broken state before you change anything.
- Renew the certificate and verify the fix.
- Compile all three Module 2 assignments into one packet.

### Video Script
In this packet you do a complete remediation. You deploy a client's patient portal, which has an expired certificate, and you record the broken state first. Then you renew the certificate using the same workflow real administrators use, and verify that it worked. Then comes the part that takes the most time: compiling your Module 2 work into one packet. You are not starting from zero. The assignment sheet points out that Labs 2.1 and 2.2 already gave you much of the material, so this packet is mostly compilation and analysis. The packet's own time guide runs from four to five hours, and about half of that is the document, not the terminal.

### Key Terms
- Remediation: fixing a problem and confirming that it is fixed.
- Audit trail: the evidence that shows what was wrong, what you did, and that it worked.

### Think About This
1. Why capture the broken state before fixing anything?
2. What from Labs 2.1 and 2.2 will feed this packet?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 3: Welcome to Gulf Coast Healthcare

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 2"
- `title`: "Welcome to Gulf Coast Healthcare"
- `subhead`: "Your first billable client"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "An audit is coming, and the portal is broken."
- `lead`: "Gulf Coast Healthcare Partners is a regional healthcare network in Houston with an expired certificate on its patient portal."
- (bullets below)

### Bullets
- The client is Gulf Coast Healthcare Partners.
- Its CISO, Jennifer Walsh, will present your work to auditors.
- Your target is a copy of the patient portal on your own machine.
- Checkpoints 2, 3 and 5 are billable time.

### Video Script
Your client is Gulf Coast Healthcare Partners, a regional healthcare network in Houston. Their patient portal has a certificate that expired, and health privacy auditors from the Office for Civil Rights are coming for an audit. An expired certificate matters for three reasons. Browsers can no longer confirm that patients are talking to the real portal. It teaches patients to click through security warnings. And it tells an auditor that nobody was watching the expiration dates. The person who reads your report is their Chief Information Security Officer, Jennifer Walsh, and she will present your documentation to those auditors as evidence of due diligence. So this is your first billable engagement, and it is also a document that someone other than your instructor will rely on.

### Key Terms
- Certificate: a digital document that ties a public key to an identity, such as a website.
- Billable time: hours charged to a client, logged separately from training.

### Think About This
1. Why does an expired certificate matter to patients and not only to administrators?
2. How does writing for an auditor change what you record?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 4: The Engagement Packet

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 2"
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
The Engagement Packet is one Word document with two parts, always in the same order, the same structure you used in the last packet. Part one is internal. It holds your timesheet, your runbook, and your analyst reflection. Part two is the client deliverable, the report the client actually reads. You do not build this from a blank page. The course provides a template for this packet with the cover page, both parts, every section heading, and an automatic table of contents already in place, and the Engagement Packet Guide explains how to fill it in. Submit one Word file. A PDF will not be accepted, and neither will two separate files.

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
- `kicker`: "ep 2"
- `title`: "Integrity"
- `subhead`: "What will zero your packet"
- `banner`: "THIS IS YOUR NAME ON IT"
- `banner_line`: "An auditor may read this. Set the standard."
- `rule_kicker`: "AUTOMATIC ZERO"
- `rule_oneliner`: "Fabricated evidence, AI-written work, shared work, a PDF."
- `rule_body`: "AI can help you understand and improve your work, but the work itself must be yours: a tutor, not a ghostwriter. If you used AI, say where and how you checked it in your analyst reflection."

### Bullets
- A fabricated screenshot earns zero.
- AI-generated content or shared work earns zero.
- A wrong format, such as a PDF, earns zero.

### Video Script
This slide gets the warning because your name goes on this document, and in this scenario the document is evidence. The packet's own grading rules list what earns an automatic zero: no submission, AI generated content, fabricated screenshots, shared work, the wrong file format, or any academic integrity violation. The line on AI is the same as before. Using it as a tutor, to understand a command or to improve your own writing, is allowed. Having it write your work is not. When you did use AI, say so in your analyst reflection, with where you used it and how you checked what it told you. And think about what a fabricated screenshot would mean here. The whole point of this packet is a trustworthy before and after record. A made up screenshot destroys exactly the thing the client is paying for.

### Key Terms
- Academic integrity: submitting your own work and being honest about any help you used.
- Fabricated evidence: output or an image showing something that did not actually happen on your system.

### Think About This
1. Where in the packet do you disclose AI use?
2. Why is fabricated evidence especially damaging in an audit?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 6: Set Up Your Document

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 2"
- `title`: "Set Up Your Document"
- `subhead`: "Five minutes, before you write a word"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Set it up right once and it stays right."
- `lead`: "Document mistakes were the largest avoidable point loss last term, and none of them was about security."
- (bullets below)

### Bullets
- Download the template and open it in desktop Word.
- Turn on the Navigation Pane to see your structure.
- Set the author and your abc123 document properties.
- Fill in the cover by hand and save as you go.

### Video Script
Checkpoint one is the same five minutes as last time, and it is just as important. Download the template for this packet and open it in the desktop version of Word, not Word for the web and not a different word processor. Turn on the Navigation Pane so you can see your document's structure as it grows. Set the author property and your own A B C one two three as a custom property, and fill in the cover page by hand. Then save, and keep saving. Document mechanics were the single largest avoidable point loss last term, and nearly all of it traced back to a document set up wrong on day one. Do this first and it stays done.

### Key Terms
- Navigation Pane: a Word panel that shows your headings as an outline you can jump around.
- Document property: information stored inside the file, such as its author.

### Think About This
1. Which setup step would be hardest to fix at the end?
2. What did you learn about Word mechanics in the first packet?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 7: Deploy and Diagnose

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-initial-error.png and fig-02-cert-expired.png, stacked

### Card content
- `kicker`: "ep 2"
- `title`: "Deploy and Diagnose"
- `subhead`: "Document the broken state first"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "The before evidence proves what was wrong."
- `lead`: "If you fix it first and document after, you have no proof of what the original problem was."
- (bullets below)

### Bullets
- Start the client's portal container and open it in the browser.
- Capture the warning and the expired validity dates.
- Confirm the dates again from the terminal.
- Take both screenshots before you change anything.

### Video Script
Checkpoint two is deployment and diagnosis. You start the client's portal as a container on your machine, then open it in the browser and look at the certificate it presents. The browser shows a security warning, and the certificate viewer shows a validity period that ended in the past. Capture that. Then confirm the same dates from the terminal, which gives you a second, independent record. Do this before you touch anything. Health privacy rules require documentation of incidents and remediation, and the before evidence is what proves due diligence. If you miss a screenshot, the sheet shows how to remove the container and start it again, and the image always starts with the expired certificate. Port conflicts are the usual snag, and the most likely cause is the container from the last packet, which may still be holding the port. Stop it first.

### Key Terms
- Validity period: the span of dates during which a certificate is meant to be trusted.
- Due diligence: showing you took reasonable steps and kept the records to prove it.

### Think About This
1. Why confirm the dates from a second source?
2. What would you tell an auditor if you had no before screenshots?

**Source:** https://www.rfc-editor.org/rfc/rfc5280

---

## Slide 8: Request, Sign, Install

**Layout:** concept
**Image:** NEW: lab23-05-sign-and-install.png (see M2-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "ep 2"
- `title`: "Request, Sign, Install"
- `subhead`: "How a certificate gets renewed"
- `section_kicker`: "CONCEPT"
- `card_heading`: "Renewal is a request, a signature and an install."
- `lead`: "The server asks for a new certificate, an authority vouches for it, and the server puts it to work."
- (bullets below)

### Bullets
- Request: a signing request built from the existing private key.
- Sign: the certificate authority signs the request.
- Install: replace the expired certificate and restart the service.
- The same key keeps continuity, so nothing else has to change.

### Video Script
Before the next checkpoint, the idea behind it, which builds directly on Lab 2.1. A certificate is public key cryptography put to work: it ties a public key to an identity, and an authority vouches for that tie with its own signature. To renew one, the server generates a certificate signing request. That request carries the identity and the public key, and it is signed with the server's own private key. You send it to a certificate authority, which checks it and signs a new certificate. Then you install the new certificate where the old one was and restart the service so it loads. In this scenario you reuse the existing private key, so the key itself does not change, and that is what keeps everything else continuous. Request, sign, install. That is the whole workflow, and it is one of the most common operations in public key infrastructure.

### Key Terms
- Certificate signing request: a signed request for a certificate, carrying the identity and public key.
- Certificate authority: the party that signs certificates and vouches for the identity in them.

### Think About This
1. What is the request signed with, and why?
2. Why does reusing the existing key keep things continuous?

**Source:** https://www.rfc-editor.org/rfc/rfc2986

---

## Slide 9: Certificate Remediation

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-03-csr-generation.png, fig-04-cert-signing.png and fig-05-cert-installation.png, stacked

### Card content
- `kicker`: "ep 2"
- `title`: "Certificate Remediation"
- `subhead`: "Request, sign, install"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Renew the certificate using the existing key."
- `lead`: "You work inside the portal container, where the previous administrator left notes."
- (bullets below)

### Bullets
- Log in to the container and read the administrator's notes.
- Generate a signing request from the existing private key.
- Sign it with the authority's key, which needs elevated rights.
- Copy the new certificate into place. Three screenshots.

### Video Script
Checkpoint three is the remediation. You log in to the container using the remote login skills from Lab 2.2, find the directory where the previous administrator kept the certificate material, and read the notes they left. Explore before you change anything. Then you do the three steps from the last slide. Generate a new signing request from the existing private key. Sign it with the certificate authority's key, which is owned by the administrator account, so that step needs elevated rights. And copy the new certificate into the web server's certificate directory. One screenshot for each. The common mistakes are small. Check that you are pointing at the right key file. Remember the signing step needs elevated rights. And the common name in the request has to match the server's host name, or the certificate will not match what it protects.

### Key Terms
- Common name: the host name a certificate says it is for.
- Elevated rights: running a command with administrator privileges.

### Think About This
1. Why read the administrator's notes before acting?
2. What happens if the common name does not match the server?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 10: Verification and Bonus Findings

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-06-apache-restart.png, fig-07-cert-valid.png and fig-08-browser-success.png, stacked

### Card content
- `kicker`: "ep 2"
- `title`: "Verification and Bonus Findings"
- `subhead`: "Prove the fix, then keep looking"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Verify the fix, then look for what else is wrong."
- `lead`: "The after evidence, with the before evidence, forms a complete audit trail."
- (bullets below)

### Bullets
- Restart the web server so it loads the new certificate.
- Check the new dates from the terminal: that check is authoritative.
- The browser warning may remain, and that is expected.
- Investigate four more areas and write each up as a finding.

### Video Script
Checkpoint four is verification, and then a hunt. Restart the web server so it loads the new certificate. Inside a container, that can end your remote session, which is expected, and you restart the container from your own terminal. Then check the certificate dates from your terminal and confirm they now run into the future. That check is the authoritative one. When you refresh the browser, you will probably still see a security warning. That is expected too. The browser is warning that it does not trust the client's internal authority, which is a separate issue from expiration, so the warning does not mean your fix failed. The certificate viewer shows the new dates, and that is your screenshot. Then the bonus. Look at the permissions on the portal's private key, the signature algorithm on the authority certificate, when the authority certificate itself expires, and which T L S versions the server allows. Write each concern up as a numbered finding with a severity, and give each one a matching recommendation. If you find sensitive data while you are in there, prove you could reach it but do not take it.

### Key Terms
- Authoritative check: the evidence you trust when two sources seem to disagree.
- Finding: a documented issue with a severity, evidence and a business impact.

### Think About This
1. Why does the browser warning not mean the fix failed?
2. Which of the four bonus areas would worry a client most?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 11: Part I, the Internal Packet

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 2"
- `title`: "Part I: The Internal Packet"
- `subhead`: "Justify your time, enable your work to be repeated"
- `section_kicker`: "CHECKPOINT 5A"
- `card_heading`: "Part I proves the work happened and can be repeated."
- `lead`: "It stays inside your firm: your hours, your methods, and an honest look at what you learned."
- (bullets below)

### Bullets
- Timesheet: Labs 2.1 and 2.2 as training, this packet as billable.
- Runbook: one man-page style entry per tool across all three assignments.
- Each entry shows what you ran, what came back and what you did next.
- Reflection: three honest parts, and AI use disclosed.

### Video Script
Checkpoint five is compiling the packet, and it starts with Part one. The timesheet covers all three assignments in the module. Labs 2.1 and 2.2 are logged as internal training. This packet is client billable, and the time guide says checkpoints two, three and five are the billable ones. Every line needs a date, a specific activity and hours, and "did lab" is not an entry. The runbook has one manual page style entry for each tool you used across the module, and this time each entry also says how you used the tool on this engagement and what you did with the result. The test is whether a colleague could reproduce your engagement three months from now. The analyst reflection has three parts: a self audit of where your time went, a professional reflection on what you would do differently, and an A I methodology reflection. Honest reflection earns credit. Filler does not.

### Key Terms
- Timesheet: a record of hours worked, separated by billable and non-billable time.
- Man page: a tool's reference manual page, the model for your runbook entries.

### Think About This
1. Why separate training hours from client billable hours?
2. What would you do differently next time, specifically?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 12: Part II, the Client Deliverable

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 2"
- `title`: "Part II: The Client Deliverable"
- `subhead`: "Written for the person who decides"
- `section_kicker`: "CHECKPOINT 5B"
- `card_heading`: "Part II ties every finding to business risk."
- `lead`: "The executive summary is the page the CISO reads first, and it has a one page limit."
- (bullets below)

### Bullets
- Executive summary: one page, risk posture, findings by severity, top recommendations.
- Findings: numbered, severity-ordered, with evidence and business impact.
- Risk analysis and prioritized, feasible recommendations.
- At least ten references, each cited in the text.

### Video Script
Part two is the client deliverable, and it is written for Jennifer Walsh, not for a technical peer. The executive summary has a hard limit of one page: the overall risk posture, a count of findings by severity, and the top two or three recommendations framed in business terms, with no first person and no command output. Every line should tie back to patient trust, health privacy exposure, or keeping operations running. The methodology tells her how you worked and what was in scope. Findings are numbered with the most severe first, each with a severity, the affected certificate or service, the evidence, and the impact in business terms. The risk analysis explains why each finding matters to this client, with real reasoning for each one, not the same label on every finding. Recommendations are prioritized, from what to fix Monday morning to what belongs in next quarter's budget, and they have to be realistic for a team with limited capacity. You also need at least ten references, and the textbook is not one of them.

### Key Terms
- Severity: a rating of how serious a finding is, from critical down to informational.
- Reference: an outside source cited in your text that supports a claim.

### Think About This
1. How would you explain one finding to a reader who does not know the tool?
2. Why must recommendations fit the client's capacity?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/support/Engagement_Packet_Guide.html

---

## Slide 13: Document Mechanics

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 2"
- `title`: "Document Mechanics"
- `subhead`: "Do them as you build, not afterwards"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Let Word keep track, and the report survives edits."
- `lead`: "These mechanics are the easiest points in the course to keep and the hardest to retrofit."
- (bullets below)

### Bullets
- Word owns your numbering, not you.
- Caption every figure with Word's caption tool.
- Refer to figures with cross-references, not typed numbers.
- Add sources with the citation tool and let Word build the reference list.

### Video Script
The four document mechanics from Lab 1.0 apply to every packet. Let Word own your numbering. Caption every figure with Word's caption tool. When your text points at a figure, insert a cross reference rather than typing the number. Add every source through the citation tool, cite it where you use it, and let Word build the reference list. Do them as you go, on your first figure and your first source, rather than after the document is finished. If you type a figure number by hand and then move a section, the number is wrong and nothing tells you. With the screenshots from three assignments in one document, you will move sections more than you expect.

### Key Terms
- Caption: a numbered label Word attaches to a figure.
- Cross-reference: a live link to a figure or heading that updates when things move.

### Think About This
1. What breaks if you type a figure number by hand?
2. Which of the four would be hardest to add at the end?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 14: Go Duck Hunting

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 2"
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

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 15: Clean Up and Submit

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "ep 2"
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
After the duck hunt, refresh every field in the document, then rebuild the entire table of contents, not just the page numbers, because updating only the page numbers leaves a section list that describes a document you no longer have. Read the Navigation Pane top to bottom and compare it with the table of contents. They should agree. Click through your figure references to make sure they point at the right picture, and look at every screenshot at full size to make sure it is readable and shows your hostname. Make the field refresh the last thing you do before saving. Every one of these problems is avoidable, and none of them is about security.

### Key Terms
- Field: a piece of content Word computes for you, such as a table of contents or a figure number.
- Placeholder: template text meant to be replaced before submission.

### Think About This
1. Which leftover would a client notice first?
2. Why make the field refresh the last step?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 16: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "ep 2"
- `title`: "Required Screenshots"
- `subhead`: "Your hostname visible in every terminal one"
- `columns`: "File | What it shows"

### Rows
1. `18-gulfcoast-initial-error.png` | The browser certificate viewer with the expired dates
2. `19-gulfcoast-cert-expired.png` | The terminal output showing the expired dates
3. `20-gulfcoast-csr-generation.png` | The signing request being generated
4. `21-gulfcoast-cert-signing.png` | The authority signing the request
5. `22-gulfcoast-cert-installation.png` | The new certificate being installed
6. `23-gulfcoast-apache-restart.png` | The web server and container restart
7. `24-gulfcoast-cert-valid.png` | New certificate dates in the future
8. `25-gulfcoast-browser-success.png` | The browser viewer showing the new dates

### Video Script
Here is this packet's evidence list. Eight captures, numbered eighteen through twenty five, named exactly as shown: two documenting the broken state, three for the certificate work, and three for verification. They continue the numbering from the two training labs, so your Module 2 folder should run from one to twenty five. Put each one inline in your document, next to the text that refers to it, and make sure your hostname shows in the terminal ones. The packet as a whole needs at least twenty qualifying screenshots from the three assignments. Screenshots uploaded separately in Canvas, or posted as a comment, are not in your packet and do not count.

### Key Terms
- None.

### Think About This
1. Which capture would you forget until the end?
2. Which two are the before evidence?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 17: Submitting EP 2

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "ep 2"
- `title`: "Submitting EP 2"
- `subhead`: "One file, the right file, in time"
- (callouts below)

### Callouts
1. `ONE FILE` | A single Word document | Part I then Part II in one .docx. No PDF, and no separate files.
2. `RIGHT FILE` | Open what you submitted | Check it in Canvas: your finished packet, not the assignment sheet, the blank template or an earlier lab.
3. `CLEAN UP` | Remove the container | After submitting, stop and remove the portal container so it does not hold its ports.

### Video Script
Three things before you finish. First, submit a single Word document with Part one and Part two in it, in that order, to the Module 2 Engagement Packet assignment in Canvas. A PDF will not be accepted, and neither will separate files. Second, after you submit, open what you submitted in Canvas and confirm that it is the right file: your finished packet, not the assignment sheet, the blank template, or an earlier lab's packet. And submit at least ten minutes early, even if it is not perfect, because submissions are unlimited and a seventy beats a zero. Third, after you submit, stop and remove the portal container. The sheet gives you the two commands.

### Key Terms
- None.

### Think About This
1. What would you check first in Canvas?
2. Why submit before the last few minutes?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html

---

## Slide 18: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ep 2"
- `title`: "What's Next"
- `subhead`: "Module 3 returns to the same client"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you analyze the network traffic."
- `philo_body`: "In Module 3 you work with packet captures, and the certificate you fixed appears as encrypted traffic."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-2-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
After this packet you have finished Module two. Next is Module three, network traffic analysis, and it returns to the same client. You will analyze packet captures, and the certificate you fixed here shows up in them as properly encrypted traffic, so you will see the before and after in network data. The module two help channel on Discord is the main place to ask for help until then. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What would properly encrypted traffic look like in a capture?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_3_Gulf_Coast_Certificate_Remediation.html
