# M5-L1 Slide Guide: Lab 5.1 Vulnerability Assessment and Risk Analysis

**Deck ID:** M5-L1
**Title:** Module 5 • Lab 5.1: Vulnerability Assessment and Risk Analysis
**Source structure:** DRAFT outline, 18 slides, built from the lab JSON's five checkpoints and the art plan in `M5-L1_L2_image_prompts.md` (generated art on slides 2 and 12). This is the longest lab, so it runs longer than the other lab decks. Needs John's review.
**Source content:** pages/labs/json/lab5_1_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 11 minutes narrated (the lab's own time guide is 3 to 3.5 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `lab 5.1`. Professor voice, no client, executive, mentor or other character named (the JSON names them all), no em-dashes. Commands, flags, ports, image names, credentials and account names are never read aloud and none appears on a slide: the assignment sheet owns them. No scanner finding, version number, CVE, score or count of findings is stated; students find their own. Acronyms are spelled with spaces in the Video Script (C V S S, C V E, N S E, S S H, V M, A B C one two three); SHA would be spoken as a word if it appeared. Nmap, WPScan, MySQL and Docker are spoken as words. The title slide's notes are only the opening line. Slides 15 and 16 use the table layout with every entry listed, 10 rows each. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says. The National Vulnerability Database pages would not load (their content was empty twice), so the NVD capture is described from the sheet only and no NVD page is cited.

**Hostname rule (John, 2026-12-03).** The VM hostname must be visible in every screenshot except where it cannot be included, such as Wireshark windows on the host and browser windows. For this lab that means the browser-based CVSS calculator and NVD captures (12, 13, 14) are exempt, and the analysis captures (15 to 20, a table, matrix or notes) have no prompt to show. The sheet itself says the hostname must be visible only for some captures; the deck tells students to show it in every terminal capture.

**Screenshot count.** Twenty captures (01 to 20) per the JSON screenshot table, every one listed individually on slides 15 and 16. Six are filed under Screenshots/Lab 5.1 with fig numbers that do not match the sheet's capture numbers, so the mapping is by filename, an assumption: `fig-01-docker-containers` is 01, `fig-02-service-connectivity` is 02, `fig-03-host-discovery` is 04, `fig-04-combined-scan` is 05, `fig-05-vuln-scripts` is 06 and `fig-06-wpscan-results` is 08. Not filed: 03, 07, 09, 10, 11 and 12 to 20, so those steps are text-only.

**Contradiction for John, not on any slide.** The sheet's tip says running the dependency audit "is not required for this lab", but capture 11 (the audit) is in the required screenshot table, and EP 5 needs at least twenty. The deck treats it as one of the twenty.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 5 • Lab 5.1: Vulnerability Assessment and Risk Analysis"

### Video Script
Welcome to Lab 5.1. This is the full assessment lifecycle in one lab: discover, score, prioritize, and plan the fix.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_1_Vulnerability_Assessment_Risk_Analysis.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab51-02-scan-sweep.png (see M5-L1_L2_image_prompts.md)

### Card content
- `kicker`: "lab 5.1"
- `title`: "What This Deck Covers"
- `subhead`: "Find it, score it, rank it, plan it"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "A scanner list is not an assessment."
- `lead`: "You deploy a simulated client environment, find its weaknesses, and turn them into a plan."
- (bullets below)

### Bullets
- Deploy the environment and confirm its services.
- Scan it and test the weak spots.
- Score your top ten findings with C V S S.
- Build a risk matrix and a realistic fix plan.

### Video Script
This lab is longer than most, and the sheet says so: budget three to three and a half hours, and do not start it the night before it is due. A client with a fast growing company and an important sales deal needs a third party security assessment, so you deploy a local simulation of its environment and assess it. There are five checkpoints. You deploy the environment. You scan it. You test the application and credential weak spots. You select and score your ten most significant findings. And you build a risk matrix and a prioritized plan. The first three are tool based. The last two are analysis, and you can do them without your V M running. Some scans take ten to fifteen minutes, so start them and document earlier findings while they run.

### Key Terms
- Vulnerability assessment: finding and rating weaknesses in a system.
- Risk analysis: judging what each weakness could cost the business.

### Think About This
1. Why does the sheet tell you to start early?
2. What will you do while a long scan runs?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_1_Vulnerability_Assessment_Risk_Analysis.html

---

## Slide 3: Deploy the Environment

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-docker-containers.png

### Card content
- `kicker`: "lab 5.1"
- `title`: "Deploy the Environment"
- `subhead`: "A safe copy of the client's setup"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Test the method on a simulation, not on production."
- `lead`: "One Docker container runs four services that mirror the client's infrastructure."
- (bullets below)

### Bullets
- Confirm Docker is running, pull the image and start the container.
- The container runs a customer portal, a database, a development API and remote access.
- Confirm the container and all four services are running.
- Capture both checks with your VM name visible.

### Video Script
Checkpoint one is the target. You deploy a local simulation of the client's infrastructure as a single Docker container running four services: a WordPress customer portal, a MySQL database, a Node J S development A P I, and S S H management access. A container is an isolated process that carries everything it needs to run, and a container that runs on one machine behaves the same on another, which is why this is how NEXUS tests a method before touching a real client network. Confirm Docker is running, pull the image, start the container with the ports exposed, then check that the container is up and that all four internal services report running. Capture both checks together with your V M name visible. The sheet lists the fixes for the usual problems: Docker not started, a port already in use, or a leftover container with the same name.

### Key Terms
- Container: an isolated process that includes everything it needs to run.
- Attack surface: every place an attacker could try to get in.

### Think About This
1. Why assess a simulation before the real network?
2. What does it mean for all four services to be running?

**Source:** https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/

---

## Slide 4: Check the Services

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-02-service-connectivity.png

### Card content
- `kicker`: "lab 5.1"
- `title`: "Check the Services"
- `subhead`: "Prove each one answers"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Running is not the same as reachable."
- `lead`: "Test that the portal and one more service respond before you scan anything."
- (bullets below)

### Bullets
- Test the customer portal with a quick request.
- Test a second service: the development API or remote access.
- Capture each response, with your VM name visible.
- If a service is not running, read its log inside the container.

### Video Script
Before you scan, prove that the services answer. Make a quick request to the customer portal and capture the response. Then do the same for a second service, either the development A P I, or the S S H prompt. Each capture needs your V M name visible in the prompt, or, for the portal, the page in a browser with a terminal beside it that shows the name. If a service shows as not running, the sheet tells you where to read its log inside the container. This is small, but it matters. Scanning a target that is not actually up wastes the long scans in the next checkpoint, and a missing service now would look like a missing finding later.

### Key Terms
- Connectivity test: a simple request showing a service responds.
- Service log: a file recording what a service did and any errors.

### Think About This
1. Why test the services before scanning them?
2. What would a missing service look like in your results?

**Source:** https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/

---

## Slide 5: Find the Host

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-03-host-discovery.png

### Card content
- `kicker`: "lab 5.1"
- `title`: "Find the Host"
- `subhead`: "Scan the container network, not yours"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Discover first, then scan what answers."
- `lead`: "Host discovery finds which addresses on the Docker network are in use."
- (bullets below)

### Bullets
- Find the Docker network's address range.
- Run host discovery across that range with Nmap.
- Note the container's address for the next scan.
- Capture the discovery output with your VM name visible.

### Video Script
Checkpoint two is the scanning, and it starts with finding the target. Host discovery, often called a ping scan, narrows a range of addresses down to the ones that are actually in use, so that later scans only work on hosts that respond. First work out the address range of the Docker network, then run discovery across it with Nmap, and note the address of the container. The pitfall the sheet names is scanning the wrong network: scan the Docker bridge network, not your own host network, and check the range if you are unsure. Capture the discovery output showing the container, with your V M name visible in the prompt.

### Key Terms
- Host discovery: probing an address range to find which hosts respond.
- Docker bridge network: the virtual network the containers sit on.

### Think About This
1. Why discover hosts before scanning ports?
2. What happens if you scan your own network by mistake?

**Source:** https://nmap.org/book/man-host-discovery.html

---

## Slide 6: One Combined Scan

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-04-combined-scan.png

### Card content
- `kicker`: "lab 5.1"
- `title`: "One Combined Scan"
- `subhead`: "Every port, every version, default scripts"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "One thorough pass beats two partial ones."
- `lead`: "Version detection and default scripts together build the complete service inventory."
- (bullets below)

### Bullets
- Scan every port on the container, not only common ones.
- Detect exact service versions.
- Run the default scripts to surface known issues.
- Capture the top of the output, with your VM name visible.

### Video Script
Now the main scan. You run version detection and the default scripts together, across the full range of ports. Scanning every port matters, because services show up on unusual ports, and the Nmap documentation says plainly that people run services on strange ports. Version detection tells you what is actually running and its version number, which helps you judge which known weaknesses a server might have. The default scripts surface misconfigurations and known issues in the same pass, with no separate scan. A full port scan can take five to ten minutes, so let it run and document earlier findings meanwhile. Capture the top of the output: the open ports, the version strings, and any identifiers the scripts flagged. One capture is enough. The full output goes in your Engagement Packet appendix as scrubbed text, not as extra screenshots.

### Key Terms
- Version detection: identifying the exact software and version behind an open port.
- Service inventory: a list of every service found, with versions.

### Think About This
1. Why scan every port and not only common ones?
2. What does an exact version number tell you?

**Source:** https://nmap.org/book/man-version-detection.html

---

## Slide 7: Scripts and Known Weaknesses

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-05-vuln-scripts.png

### Card content
- `kicker`: "lab 5.1"
- `title`: "Scripts and Known Weaknesses"
- `subhead`: "Match a version to a known issue"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "An outdated version plus a known C V E is a finding."
- `lead`: "Vulnerability scripts check a service for known problems."
- (bullets below)

### Bullets
- Run the vulnerability scripts against one service.
- Capture the findings with your VM name visible.
- Pick one outdated version and the C V E flagged for it.
- Capture that pair, and keep it as a top-ten candidate.

### Video Script
Two more captures finish checkpoint two. First, run the vulnerability scripts against one service and capture what they find. The Nmap scripting engine lets people write and share scripts, and its uses include vulnerability detection. Second, focus on one significant finding: an exact version string, together with the C V E identifier the scan flagged for it. That pair is one of your top ten candidates, so choose it with care. And do not skip the default scripts earlier. The sheet is clear that they are what surface misconfigurations and C V Es without another pass. The sheet's research prompt for this checkpoint is worth a look too: who maintains the C V E system, and what do C V S S scores actually represent?

### Key Terms
- C V E: a public identifier for a specific known vulnerability.
- Nmap Scripting Engine: the feature that runs scripts for discovery and vulnerability checks.

### Think About This
1. Why pair a version with a C V E?
2. Which finding would you shortlist so far?

**Source:** https://nmap.org/book/nse.html

---

## Slide 8: Scan the Portal

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-06-wpscan-results.png

### Card content
- `kicker`: "lab 5.1"
- `title`: "Scan the Portal"
- `subhead`: "A specialist tool for WordPress"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "General scanners miss application-specific flaws."
- `lead`: "WPScan knows WordPress plugin and theme weaknesses that Nmap does not."
- (bullets below)

### Bullets
- Run WPScan against the customer portal.
- Enumerate plugins, themes and users.
- No token is needed for this lab.
- Capture the top of the output, with your VM name visible.

### Video Script
Checkpoint three goes deeper with application specific tools. The customer portal runs WordPress, and WPScan is a scanner and vulnerability database for WordPress, covering flaws in the core software, its plugins and its themes. Run it against the portal and enumerate the plugins, themes and users. If it asks for an A P I token, you have the command wrong, because this lab does not need one. Only the vulnerability specific options query the paid database. The output is verbose, so focus on findings that carry C V E numbers or severity ratings, because those are your candidates for scoring. One capture of the top of the output is enough, showing the WordPress version and the enumeration under way, with your V M name visible. The full output goes in your appendix.

### Key Terms
- WPScan: a scanner for WordPress sites, plugins and themes.
- Enumeration: listing what is present, such as plugins, themes and users.

### Think About This
1. Why does a general scanner miss these flaws?
2. Which findings in the output deserve scoring?

**Source:** https://wpscan.com/

---

## Slide 9: Credentials and Accounts

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 5.1"
- `title`: "Credentials and Accounts"
- `subhead`: "The findings scanners cannot see"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "A working default is your finding."
- `lead`: "Test the database for default credentials and check for a former employee's account."
- (bullets below)

### Bullets
- Try the common default logins against the database, one at a time.
- Check whether a former employee's account still works over S S H.
- Run the dependency audit on the development API.
- Capture each result, with your VM name visible.

### Video Script
This part tests what scanners cannot see. Try the common default logins against the database, one after another. If one works, that is your finding: weak database credentials. Default accounts left enabled and unchanged are a classic sign of security misconfiguration, and a compromised database is a compromised business. Then check whether the account of a former employee still works over S S H, and capture the prompt, the result, or whatever response you get, and note what it tells you. Finally, run the dependency audit on the development A P I and capture any high or critical findings. The sheet calls that audit worth knowing, and it appears in the capture list, so plan to take it. If the database connection fails with a security handshake error, the sheet explains that this is a connection setting, not a credential result.

### Key Terms
- Default credentials: the factory username and password a system ships with.
- Dependency audit: checking a project's libraries for known vulnerabilities.

### Think About This
1. Why are default credentials so persistent a problem?
2. What does a working former employee account tell the client?

**Source:** https://top10.owasp.org/2021/A05_2021-Security_Misconfiguration/

---

## Slide 10: Choose Your Ten

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 5.1"
- `title`: "Choose Your Ten"
- `subhead`: "Selection is the judgment"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Which ten findings tell the real story?"
- `lead`: "Choosing the ten matters more than the scores, so write down why you chose them."
- (bullets below)

### Bullets
- Review every finding from checkpoints two and three.
- Choose the ten that best show the client's risk.
- Write one sentence on why each belongs.
- Pick a story, not just the highest numbers.

### Video Script
Checkpoint four is about judgment. Review every finding from the scans and the application and credential tests, and select the ten that best represent the client's risk. Then document why. Anyone can run a scanner and produce a long list. What separates a consultant from a technician is context, so choose findings that tell a story about the client's actual risk, not simply the ones with the highest numbers. Which ten findings represent the real risk surface? That decision is more important than the scores themselves, and you will need to defend it in your Engagement Packet.

### Key Terms
- Selection rationale: your written reason for including a finding.
- Risk surface: the set of weaknesses that expose a business.

### Think About This
1. What would a technician pick, and what would a consultant pick?
2. Which of your findings would you defend first?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_1_Vulnerability_Assessment_Risk_Analysis.html

---

## Slide 11: Score With C V S S

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 5.1"
- `title`: "Score With CVSS"
- `subhead`: "A common language for severity"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Score each finding in the 3.1 calculator."
- `lead`: "C V S S gives teams, vendors and clients one way to talk about how severe a flaw is."
- (bullets below)

### Bullets
- Score each of the ten in the version 3.1 calculator.
- Record attack vector, complexity, privileges, interaction, scope and impact.
- Look up one C V E in the national database and compare it with yours.
- Build a table: finding, score, severity, one-line reason.

### Video Script
Now you score. For each finding, use the C V S S version three point one calculator and record the metrics: the attack vector, which is where the attacker has to be; the attack complexity, which is how hard the exploit is; privileges required; user interaction; scope; and the impact on confidentiality, integrity and availability. People confuse the first two, so remember that vector is where, and complexity is how hard. Use version three point one every time, because older entries may show the older scoring. C V S S is an open framework for communicating the characteristics and severity of vulnerabilities, with base scores from zero to ten. Capture the calculator with a high severity finding fully scored, then a second one with a modest score but high business impact. Look up one of your C V Es in the national vulnerability database and compare its published score with yours. Finish with your summary table of all ten.

### Key Terms
- Base score: the C V S S rating of a flaw's intrinsic qualities.
- Attack vector: where the attacker must be, from network to physical.

### Think About This
1. Why must you use the same version of the calculator every time?
2. Why compare your score with the published one?

**Source:** https://www.first.org/cvss/v3.1/specification-document

---

## Slide 12: A Score Is Not a Priority

**Layout:** concept
**Image:** NEW: lab51-05-risk-matrix.png (see M5-L1_L2_image_prompts.md)

### Card content
- `kicker`: "lab 5.1"
- `title`: "A Score Is Not a Priority"
- `subhead`: "Severity is not the same as business risk"
- `section_kicker`: "CONCEPT"
- `card_heading`: "The highest score is not always what to fix first."
- `lead`: "C V S S rates the flaw. Your analysis has to judge what it means to this client."
- (bullets below)

### Bullets
- A high score on a minor system may matter less.
- A modest score on the customer data may matter more.
- C V S S leaves out losses and customer counts.
- Your ranking must reflect the business.

### Video Script
Here is the insight your whole packet has to defend. A flaw can score very high and still affect only a marketing site, while default credentials on the database can score modestly and expose every customer's data. The C V S S specification itself places factors such as monetary losses and the number of customers outside its scope, which belong in a broader vulnerability management process. So C V S S measures severity, not full risk. Attackers do not go after the highest score first either. They go after the most accessible path to the most valuable data. That is why your selection and your rationale matter, and why you need the next step: a risk matrix that adds the business context a score leaves out.

### Key Terms
- Severity: how serious a vulnerability is by its own characteristics.
- Business impact: what a weakness would cost the organization.

### Think About This
1. Which of your findings protects the most valuable data?
2. Why do attackers not simply start with the highest score?

**Source:** https://www.first.org/cvss/v3.1/specification-document

---

## Slide 13: Build the Risk Matrix

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 5.1"
- `title`: "Build the Risk Matrix"
- `subhead`: "Likelihood times impact"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Executives understand a red quadrant."
- `lead`: "A five by five grid turns technical findings into business language."
- (bullets below)

### Bullets
- Rate likelihood from one to five, and impact from one to five.
- Use the client's size, customers and growth plans for impact.
- Risk is likelihood times impact for each finding.
- Plot all ten on a color-coded grid.

### Video Script
Checkpoint five starts with the risk matrix. For each of your ten findings, rate the likelihood from one, rare, to five, almost certain, and the impact from one, negligible, to five, catastrophic. For impact, use the client's real context: its revenue, its customer base, its funding plans, and the customer credentials and keys sitting in its database. Then calculate risk as likelihood times impact, which is the standard formula, and plot all ten on a five by five grid color coded from low to critical. The reason this works is that an executive understands a red quadrant better than a score of nine point eight. Capture your table of scores, then the completed, color coded matrix. A Word table, a spreadsheet or a clearly photographed hand drawn grid are all fine.

### Key Terms
- Likelihood: how probable it is that a weakness is exploited.
- Risk matrix: a grid that combines likelihood and impact.

### Think About This
1. Which finding lands in your red quadrant, and why?
2. Why does impact need the client's own context?

**Source:** https://community.owasp.org/OWASP_Risk_Rating_Methodology

---

## Slide 14: Plan the Fix

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 5.1"
- `title`: "Plan the Fix"
- `subhead`: "A plan that works in the real world"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Fix everything now is not a roadmap."
- `lead`: "The client has a small team and a short window, so your roadmap has to fit."
- (bullets below)

### Bullets
- Two engineers, no staging, no downtime, four weeks.
- Sequence by risk score, effort and quick wins.
- Start with easy fixes that show progress this week.
- Name your top three, with a business reason for each.

### Video Script
A report that says fix everything immediately is useless. This client has two engineers, no staging environment, a portal that cannot go offline during business hours, and about four weeks before an important review. Your roadmap has to work inside those limits. Sequence the work by risk score, by how hard each fix is, and by the quick wins that show progress. Disabling a former employee's account and changing default database credentials are examples of immediate, low effort fixes someone can do this week. Mark each item easy, medium or hard, with a short reason for your top priorities. Then write your top three, each with one line of business justification, framed for the client's chief executive to take to investors: what could actually hurt the company, and the plan to fix it. Those three captures, with your risk table, finish the lab.

### Key Terms
- Quick win: an immediate, low effort fix that reduces real risk.
- Remediation roadmap: a sequenced plan for fixing findings.

### Think About This
1. Which quick wins could be done in one afternoon?
2. What would a two person team not be able to do?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_1_Vulnerability_Assessment_Risk_Analysis.html

---

## Slide 15: Required Screenshots, 01 to 10

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 5.1"
- `title`: "Screenshots 01 to 10"
- `subhead`: "VM name visible in every terminal capture"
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
Here is the evidence list for Lab 5.1. Twenty captures in all, numbered one through twenty, split across two slides so every one is listed. These are the first ten. They are mostly terminal captures, so your V M name must be visible in each prompt. Save every one in a new Module five screenshots folder as you go, because they all go into your Module five Engagement Packet, which needs at least twenty qualifying screenshots inline in the document.

### Key Terms
- None.

### Think About This
1. Which capture would you forget until the end?
2. Where will you save them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_1_Vulnerability_Assessment_Risk_Analysis.html

---

## Slide 16: Required Screenshots, 11 to 20

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 5.1"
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
And here are captures eleven through twenty. The calculator and database captures are browser windows, where your hostname cannot appear, so those are the exceptions. The rest are your own tables and notes. Each one must be readable, and a table, spreadsheet or clearly photographed grid is fine. Every capture from this lab comes with you into the Engagement Packet, so keep them all together, and keep your notes handy for the quiz, which asks about specific findings and decisions you documented.

### Key Terms
- None.

### Think About This
1. Which of these ten is the hardest to produce?
2. How will you keep your notes for the quiz?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_1_Vulnerability_Assessment_Risk_Analysis.html

---

## Slide 17: Submitting Lab 5.1

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "lab 5.1"
- `title`: "Submitting Lab 5.1"
- `subhead`: "Check the captures, then take the quiz"

### Callouts
1. `CAPTURES` | Check all twenty | Every one saved in your Module 5 screenshots folder, with your VM name visible in the terminal captures.
2. `QUIZ` | Take the quiz | The Lab 5.1 Quiz in Canvas asks about your own findings, scores and decisions. Keep your notes handy.
3. `CLEANUP` | Remove the container | After you submit, stop and remove it so it does not hold its ports for the next lab.

### Video Script
Three things before you finish. First, check that all twenty captures are saved in your Module five screenshots folder, with your V M name visible in the terminal ones. Second, take the Lab 5.1 quiz in Canvas. It asks about the findings, scoring rationale and risk matrix decisions you documented, so keep your captures and notes handy. Third, after you submit, stop and remove the container, so it is not still holding its ports for the next lab. The sheet gives the two commands for that.

### Key Terms
- None.

### Think About This
1. What will you check first in your folder?
2. Why remove the container afterward?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_1_Vulnerability_Assessment_Risk_Analysis.html

---

## Slide 18: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 5.1"
- `title`: "What's Next"
- `subhead`: "EP 5 turns your work into a report"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you write the report."
- `philo_body`: "Engagement Packet 5 assembles this lab into a professional assessment for the client."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-5-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Engagement Packet five, where you compile everything from this lab into a professional report for the client. The client's chief executive needs something she can hand to investors, and the lead engineer needs a roadmap the team can carry out. You already have the building blocks. The packet is about assembling and presenting them. This lab is the whole assessment lifecycle in one pass, and it is the purple team idea in practice: the red team finds the paths, the blue team closes them, and your deliverables serve both. The module five help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. How does one lab serve both attacker and defender?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab5_1_Vulnerability_Assessment_Risk_Analysis.html
