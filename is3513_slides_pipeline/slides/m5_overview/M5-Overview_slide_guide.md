# Module 5 Overview (video briefing)

Source: pages/support/json/module_overviews/module_5_briefing.md

## Slide 1: Module 5
**Layout:** title
### Card content
- `course_id`: "IS3513"
- `course_name`: "Module 5 Overview"
- `subtitle`: "Risk and Vulnerability Assessment for LoneStar DevOps"
### Video Script
Welcome to Module 5. This is your kickoff briefing for the capstone. By the end of this video you'll know what our client needs, what we owe them, and how you're going to get ready. There's a list of action items at the end.

## Slide 2: LoneStar DevOps
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "LoneStar DevOps"
- `subhead`: "An 85-person software company in Austin"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "Who we're working for"
- `lead`: "A developer who set up their infrastructure left six months ago."
- `art`: "art/web/pg-module-5.webp"
### Bullets
- About $12 million in recurring revenue
- Preparing for a Series B
- A customer requires an assessment
- Two readers for one report
### Video Script
LoneStar DevOps is an 85-person software company in Austin with about 12 million dollars in annual recurring revenue. They're preparing for a Series B investment, and a large prospective customer won't sign without a third-party security assessment. Their infrastructure was set up by a developer who left six months ago.

## Slide 3: In Amanda's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Amanda's words"
- `subhead`: "Amanda Nguyen, CEO and Co-Founder"
- `section_kicker`: "WHAT SHE NEEDS"
- `card_heading`: "Something to defend"
- `lead`: "“Not a list of CVEs.”"
- `art`: "headshots/amanda-nguyen.png"
### Bullets
- Investors want a security report
- Confidence statements
- Timeframes
### Video Script
Our first reader is Amanda Nguyen, LoneStar's CEO and co-founder. [amanda] Longhorn Ventures wants a security report before they wire the Series B. I need confidence statements and timeframes I can actually defend in a board meeting. Not a list of CVEs.

## Slide 4: In Sarah's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Sarah's words"
- `subhead`: "Sarah Martinez, Senior DevOps Engineer"
- `section_kicker`: "WHAT SHE NEEDS"
- `card_heading`: "A roadmap she can run"
- `lead`: "“I can actually execute.”"
- `art`: "headshots/sarah-martinez.png"
### Bullets
- Two engineers, no staging
- Amanda needs to explain the risk
- Sarah needs to fix it
### Video Script
Our second reader is Sarah Martinez, their Senior DevOps Engineer. [sarah] I've got two engineers, no staging environment, and a developer who left six months ago took half the institutional knowledge with him. Give me a remediation roadmap I can actually execute. [john] Two readers, two needs. Amanda needs to explain the risk. Sarah needs to fix it.

## Slide 5: What we owe them
**Layout:** concept
### Card content
- `kicker`: "scope"
- `title`: "What we owe them"
- `subhead`: "A risk and vulnerability assessment"
- `section_kicker`: "THE CAPSTONE"
- `card_heading`: "Everything comes together"
- `lead`: "You will use something from every module before this one."
### Bullets
- What is wrong, and how bad
- What it means for the business
- What to do, in what order
- One training lab, then the engagement
### Video Script
What we owe them is a risk and vulnerability assessment: what's wrong, how bad it is, what it means for the business and what to do in what order. This is the capstone, and you'll use something from every module before it. There are two parts, each graded on its own: one training lab, then the engagement.

## Slide 6: Ground rules
**Layout:** concept
### Card content
- `kicker`: "rules"
- `title`: "Ground rules"
- `subhead`: "You need your Kali VM"
- `section_kicker`: "GROUND RULES"
- `card_heading`: "One target only"
- `lead`: "Scan only the LoneStar container on your own computer."
### Bullets
- One folder: Module5_Screenshots
- Your abc123 visible
- Stop and remove the container after
### Video Script
Ground rules. You scan only the LoneStar container running on your own computer. You need your Kali machine. Put every capture in one folder, Module5_Screenshots, with your A B C one two three visible.

## Slide 7: Assessment and Risk Analysis
**Layout:** concept
### Card content
- `kicker`: "lab 5.1"
- `title`: "Assessment and Risk Analysis"
- `subhead`: "About 3 to 3 and a half hours"
- `section_kicker`: "MAYA RODRIGUEZ, SENIOR PENETRATION TESTER"
- `card_heading`: "“Worthless without context.”"
- `lead`: "It does most of the engagement work."
- `art`: "headshots/maya-rodriguez.png"
### Bullets
- Longer than a usual lab
- Screenshots 01 through 20
- Then the Canvas quiz
- Do not start the night it is due
### Video Script
Lab 5.1 is Assessment and Risk Analysis, about 3 to 3 and a half hours. It's longer than a usual lab, and it does most of the engagement's work, so don't start it the night it's due. Keep one line from Maya in your head the whole way through. [maya] A scanner output is worthless without context.

## Slide 8: Stand up and scan
**Layout:** concept
### Card content
- `kicker`: "lab 5.1"
- `title`: "Stand up and scan"
- `subhead`: "Four services in one container"
- `section_kicker`: "THE TARGET"
- `card_heading`: "Portal, database, API and SSH"
- `lead`: "Copy the run command from the page."
### Bullets
- WordPress on 8080, MySQL on 3306
- API on 3000, SSH on 2222
- nmap versions and scripts, every port
- Scans take 10 to 15 minutes
### Video Script
First you stand up the target. Pull the LoneStar image and run it as a container, copying the command from the page. Inside are four services: a WordPress customer portal, a MySQL database, a development API and S S H. Then you scan it. Find the container on the Docker network and run nmap with version detection and default scripts across every port, and run the vulnerability scripts too. Scans can take 10 to 15 minutes, so write while you wait.

## Slide 9: Go after each application
**Layout:** concept
### Card content
- `kicker`: "lab 5.1"
- `title`: "Go after each application"
- `subhead`: "Screenshots 01 through 11"
- `section_kicker`: "CARMEN VEGA, JUNIOR ANALYST"
- `card_heading`: "“A full port scan.”"
- `lead`: "Then test each service on its own."
- `art`: "headshots/carmen-vega.png"
### Bullets
- WPScan against WordPress
- Default passwords on the database
- The former employee's account
- Audit the API dependencies
### Video Script
Carmen has a tip before you go further. [carmen] Run a full port scan at least once. [john] Then go after each application. Run WPScan against WordPress. Try the common default passwords on the database. Check whether the former employee's account still answers on S S H. And audit the API's dependencies. That's screenshots 01 through 11.

## Slide 10: Score your top ten
**Layout:** concept
### Card content
- `kicker`: "lab 5.1"
- `title`: "Score your top ten"
- `subhead`: "Use the CVSS calculator linked on the page"
- `section_kicker`: "MARCUS CHEN, FOUNDER"
- `card_heading`: "“Tell a story.”"
- `lead`: "Not just the highest numbers. Say why you picked each."
- `art`: "headshots/marcus-chen.png"
### Bullets
- Likelihood and impact, 1 to 5
- Plot all ten on a five by five grid
- Roadmap: quick wins first
- Screenshots 12 through 20
### Video Script
Now score your top ten with the CVSS calculator linked on the page, and use that one, so everyone's scores compare fairly. Say why you picked each finding. Marcus puts it like this. [marcus] Select findings that tell a story about LoneStar's actual risk, not just the highest numbers. [john] A default database password can score lower than a flashy web flaw and still matter far more, because it opens all the customer data. Then you rate likelihood and impact from 1 to 5, multiply them, place all ten on a five by five grid and draft the roadmap. That's screenshots 12 through 20, then the quiz.

## Slide 11: EP 5 setup
**Layout:** structure
### Card content
- `kicker`: "ep 5"
- `title`: "The engagement"
- `subhead`: "About 4 to 6 hours, billable, no new scanning"
- `lead`: "Three moves, in this order."
### Cards
- FIRST | Set up the document | Template, desktop Word, Navigation Pane, properties, cover page
- THEN | Write for Amanda | One page she can hand to investors
- THEN | Write for Sarah | Ten findings and a phased roadmap
### Video Script
E P 5 is the engagement, about 4 to 6 hours. This time is billable, and there's no new scanning. You turn your work into two things people can use. Set up the document first. Download the E P 5 template, open it in desktop Word, turn on the Navigation Pane, set your name and your A B C one two three in the document properties, and fill in the cover page.

## Slide 12: Two readers
**Layout:** two_column
### Card content
- `kicker`: "ep 5"
- `title`: "Two readers"
- `subhead`: "One page for Amanda, the detail for Sarah"
- `left_kicker`: "FOR AMANDA"
- `left_heading`: "Executive Summary"
- `right_kicker`: "FOR SARAH"
- `right_heading`: "Findings"
### Left bullets
- One page at most
- Risk posture and severity counts
- Two or three top recommendations
- No jargon, CVE numbers or first person
### Right bullets
- Ten, highest severity first
- Score and vector, service affected
- Evidence and business impact
- A one-line fix
### Video Script
For Amanda, the Executive Summary is one page at most, the page she hands to investors. State the risk posture, count the findings by severity, and give two or three top recommendations. No jargon, no CVE numbers, no first person. For Sarah, write ten findings, highest severity first, each with its score and vector, the service affected, evidence, business impact and a one-line fix.

## Slide 13: The four-week roadmap
**Layout:** policy
### Card content
- `kicker`: "ep 5"
- `title`: "The four-week roadmap"
- `subhead`: "Two engineers, and the portal stays up"
- `rules_kicker`: "PHASE THE WORK"
### Rules
- Week 1 | Quick wins and critical items
- Weeks 2 and 3 | The high-priority fixes
- Week 4 and beyond | Medium items and hardening
- Every fix | Effort, how to test it, downtime
### Video Script
Then build the roadmap inside four weeks. Week 1 is quick wins and critical items, like disabling the former employee's account and changing default passwords. Weeks 2 and 3 are the high-priority fixes. Week 4 and beyond is medium items and hardening. For each fix, say the effort, how to test it and what downtime it needs. The customer portal has to stay up, and there are only two engineers.

## Slide 14: One .docx, two parts
**Layout:** two_column
### Card content
- `kicker`: "packet"
- `title`: "One .docx, two parts"
- `subhead`: "40 percent for us, 60 percent for LoneStar"
- `left_kicker`: "PART I, 40%"
- `left_heading`: "Internal"
- `right_kicker`: "PART II, 60%"
- `right_heading`: "Client deliverable"
### Left bullets
- Timesheet: lab internal, EP 5 billable
- A Runbook another analyst can follow
- Reflection: AI use and how you checked
### Right bullets
- Executive Summary and Methodology
- Findings and Risk Analysis
- Recommendations and Appendix
### Video Script
The packet is one Word file in two parts. Part one is for us, and it's 40 percent: a timesheet with the lab as internal training and E P 5 as billable, a Runbook another analyst could follow to repeat the assessment, and an honest Analyst Reflection, including how you used AI and how you checked it. Part two is for LoneStar, and it's 60 percent: Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

## Slide 15: Where people lose points
**Layout:** policy
### Card content
- `kicker`: "points"
- `title`: "Where people lose points"
- `subhead`: "All of it is avoidable"
- `rules_kicker`: "CHECK BEFORE YOU SUBMIT"
### Rules
- 20 screenshots | The lab gives exactly 20
- 10 references | Each cited; textbook does not count
- Severity | The label has to match the score
- One page | Running over costs 10 percent
- No ducks | One leftover duck costs 10 percent
### Video Script
Here's where people lose points. Fewer than 20 qualifying screenshots, and the lab gives you exactly 20, so you have none to spare. If something fails, capture it and explain it, because that counts. Fewer than 10 references, each cited in the text, and the textbook doesn't count. A severity label that doesn't match its score. An Executive Summary that runs past one page, which is 10 percent. A leftover duck, which is another 10. And hand-typed captions or references, fields that aren't updated, or a PDF.

## Slide 16: Submit early, then check
**Layout:** concept
### Card content
- `kicker`: "submit"
- `title`: "Submit early, then check"
- `subhead`: "Late work is not accepted"
- `section_kicker`: "BEFORE THE DEADLINE"
- `card_heading`: "Open the file in Canvas"
- `lead`: "Confirm it is the right one."
### Bullets
- At least ten minutes early
- Let Word build captions and fields
- Word format only
### Video Script
Submit at least ten minutes early, then open the file in Canvas to make sure it's the right one. Late work is not accepted.

## Slide 17: AI, and help
**Layout:** support
### Card content
- `kicker`: "help"
- `title`: "AI, and help"
- `subhead`: "A tutor, not a ghostwriter"
- `philo_kicker`: "AI"
- `philo_heading`: "Ask it to explain"
- `philo_body`: "Scoring terms and errors. Never your scores or report."
### Channels
- Discord | #module-5-help
- Email | Private matters only
- One-on-one | Book a time
- Drop-in | Tuesdays, 6:00 p.m. Central
### Video Script
Use AI to help you understand a scoring term or decode an error. It doesn't score your findings for you, write your report or fake your results. When you're stuck, post in the module 5 help channel on Discord, email me for anything private, book a one-on-one, or come to the Tuesday drop-in at 6 p.m. Central.

## Slide 18: Your action items
**Layout:** two_column
### Card content
- `kicker`: "actions"
- `title`: "Your action items"
- `subhead`: "Log your hours as you go"
- `left_kicker`: "GET READY"
- `left_heading`: "Lab 5.1"
- `right_kicker`: "THEN DELIVER"
- `right_heading`: "EP 5"
### Left bullets
- Confirm your Kali VM works
- Scan: screenshots 01 to 11
- Score and plot: 12 to 20, quiz
- Stop and remove the container
### Right bullets
- Set up the template
- Write Amanda's page
- Write Sarah's plan
- Check, upload, confirm in Canvas
### Video Script
Your action items. Confirm your Kali machine works and create the Module5_Screenshots folder. In Lab 5.1, start the container and scan it, with screenshots 01 through 11. Then score ten findings, build the matrix and draft the roadmap, with screenshots 12 through 20, and take the quiz. Stop and remove the LoneStar container. Set up your template. Write Amanda's Executive Summary. Write Sarah's findings, risk analysis and phased roadmap. Check it, upload it, and confirm it in Canvas. Log your hours as you go. Both assignments land on the E P 5 timesheet. Your first move is to start your Kali machine and make sure it still runs.
