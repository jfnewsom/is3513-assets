## The client

LoneStar DevOps is an 85-person software company in Austin with about 12 million dollars in annual recurring revenue. They're preparing for a Series B investment, and a large prospective customer won't sign without a third-party security assessment.

Their infrastructure was set up by a developer who left six months ago.

@amanda-nguyen|Amanda Nguyen|CEO & Co-Founder, LoneStar DevOps|Longhorn Ventures wants a security report before they wire the Series B. I need confidence statements and timeframes I can actually defend in a board meeting. Not a list of CVEs.

@sarah-martinez|Sarah Martinez|Senior DevOps Engineer, LoneStar DevOps|I've got two engineers, no staging environment, and a developer who left six months ago took half the institutional knowledge with him. Give me a remediation roadmap I can actually execute.

Two readers, two needs. Amanda needs to explain the risk. Sarah needs to fix it.

## What we owe them

A risk and vulnerability assessment: what's wrong, how bad it is, what it means for the business and what to do in what order. This is the capstone, and you'll use something from every module before it. There are two parts, each graded on its own: one training lab, then the engagement.

## Ground rules

You scan only the LoneStar container running on your own computer. You need your Kali VM. Put every capture in one folder, Module5_Screenshots, with your abc123 visible.

## Lab 5.1: Assessment and Risk Analysis (about 3 to 3 and a half hours)

This one is longer than a usual lab, and it does most of the engagement's work. Don't start it the night it's due.

@maya-rodriguez|Maya Rodriguez|Senior Penetration Tester, NEXUS Security|A scanner output is worthless without context.

**Stand up the target.** Pull the image jfnewsom/lonestar-startup and run it as a container named lonestar. Inside are four services: a WordPress customer portal on port 8080, a MySQL database on 3306, a development API on 3000 and SSH on 2222. Copy the run command from the page.

**Scan it.** Find the container on the Docker network, then run nmap with version detection and default scripts across every port. Run the vulnerability scripts too. Scans can take 10 to 15 minutes, so write while you wait.

@carmen-vega|Carmen Vega|Junior Security Analyst, NEXUS Security|Run a full port scan at least once.

**Go after each application.**

- Run WPScan against WordPress.
- Try the common default passwords on the database.
- Check whether the former employee's account, jdavis, still answers on SSH.
- Audit the API's dependencies.

That's screenshots 01 through 11.

**Score your top ten.** Use the CVSS calculator linked on the page, and use that one, so everyone's scores compare fairly. Say why you picked each finding.

**Plot the risk.** Rate likelihood and impact from 1 to 5, multiply them and place all ten on a five by five grid. Then draft the roadmap: quick wins first, hard items sequenced.

@marcus-chen|Marcus Chen|Founder, NEXUS Security|Select findings that tell a story about LoneStar's actual risk, not just the highest numbers.

A default database password can score lower than a flashy web flaw and still matter far more, because it opens all the customer data.

That's screenshots 12 through 20, then the Canvas quiz.

## EP 5: the engagement (about 4 to 6 hours)

This time is billable. No new scanning. You turn your work into two things people can use.

**Set up the document first.** Download the EP 5 template, open it in desktop Word, turn on the Navigation Pane, set your name and abc123 in the document properties, and fill in the cover page.

**Write for Amanda.** The Executive Summary is one page at most, the page she hands to investors. State the risk posture, count the findings by severity, give two or three top recommendations. No jargon, no CVE numbers, no first person.

**Write for Sarah.** Ten findings, highest severity first, each with its score and vector, the service affected, evidence, business impact and a one-line fix.

**Build the roadmap** inside four weeks:

- **Week 1:** quick wins and critical items, like disabling jdavis and changing default passwords.
- **Weeks 2 and 3:** the high-priority fixes.
- **Week 4 and beyond:** medium items and hardening.

For each fix, say the effort, how to test it and what downtime it needs. The customer portal has to stay up, and there are only two engineers.

## The packet

One .docx file, two parts.

**Part I is for us, and it's 40 percent.** A timesheet with the lab as internal training and EP 5 as billable. A Runbook another analyst could follow to repeat the assessment. An honest Analyst Reflection, including how you used AI and how you checked it.

**Part II is for LoneStar, and it's 60 percent.** Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

## Where people lose points

- Fewer than 20 qualifying screenshots. The lab gives you exactly 20, so you have none to spare. If something fails, capture it and explain it, because that counts.
- Fewer than 10 references, each cited in the text. The textbook doesn't count.
- A severity label that doesn't match its score.
- An Executive Summary that runs past one page. That's 10 percent.
- A leftover duck. One costs 10 percent.
- Hand-typed captions or references, fields not updated, or a PDF.

Submit at least ten minutes early, then open the file in Canvas to confirm it's the right one. Late work is not accepted.

## Help

AI can help you understand a scoring term or decode an error. It doesn't score your findings for you, write your report or fake your results. When you're stuck: #module-5-help on Discord, email for anything private, a one-on-one, or the Tuesday drop-in at 6:00 p.m. Central.

## Action items

1. **Get ready:** confirm your Kali VM works and create Module5_Screenshots.
2. **Lab 5.1, discover:** start the container and scan it. Screenshots 01 through 11.
3. **Lab 5.1, analyze:** score ten findings, build the matrix and draft the roadmap. Screenshots 12 through 20, then the quiz.
4. **Clean up:** stop and remove the lonestar container.
5. **EP 5 setup:** download the template, set the document properties, fill in the cover.
6. **Amanda's page:** write the Executive Summary.
7. **Sarah's plan:** findings, risk analysis and a phased roadmap.
8. **Check and submit:** screenshots, references, ducks, fields, Word format, then confirm the upload.

Log your hours as you go. Both assignments land on the EP 5 timesheet.
