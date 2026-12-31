# Module 4 Overview (video briefing)

Source: pages/support/json/module_overviews/module_4_briefing.md

## Slide 1: Module 4
**Layout:** title
### Card content
- `course_id`: "IS3513"
- `course_name`: "Module 4 Overview"
- `subtitle`: "Password Security Assessment for Alamo Industries"
### Video Script
Welcome to Module 4. This is your kickoff briefing. New client, and this time you're on offense. By the end of this video you'll know what they need, what we owe them, and how you're going to get ready. There's a list of action items at the end.

## Slide 2: Alamo Industries
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "Alamo Industries"
- `subhead`: "Aerospace and defense manufacturing in San Antonio"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "Who we're working for"
- `lead`: "CMMC Level 2 protects their Defense contracts."
- `art`: "art/web/pg-module-4.webp"
### Bullets
- About 2,500 employees
- Passwords are going to come up
- Windows corporate office
- Linux plant floor
### Video Script
Alamo Industries is a San Antonio aerospace and defense manufacturer with about 2,500 employees. To keep their Department of Defense contracts, they need CMMC Level 2 certification, and passwords are going to come up. They run two very different environments: a Windows corporate office and a Linux plant floor.

## Slide 3: In Elena's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Elena's words"
- `subhead`: "Elena Vasquez, IT Manager, Alamo Industries"
- `section_kicker`: "WHAT SHE NEEDS"
- `card_heading`: "Priorities"
- `lead`: "“Tell me what to fix first.”"
- `art`: "headshots/elena-vasquez.png"
### Bullets
- She owns both environments
- Show her the gap
- Tie it to CMMC
### Video Script
Our first contact is Elena Vasquez, their I T Manager. [elena] I own both the corporate domain and the plant-floor systems, and I already know they are not in the same shape. Show me the gap and tell me what to fix first for CMMC.

## Slide 4: In Bobby's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Bobby's words"
- `subhead`: "Bobby Alamo III, President and CEO"
- `section_kicker`: "WHAT HE NEEDS"
- `card_heading`: "The cost"
- `lead`: "“Show me where the credential gaps are.”"
- `art`: "headshots/bobby-alamo.png"
### Bullets
- A production-floor incident is off the table
- Elena needs priorities
- Bobby needs to know the cost
### Video Script
And the man signing for it is Bobby Alamo the third, President and CEO. [bobby] We can't afford a production-floor incident. Show me where the credential gaps are and what fixing them costs. [john] Elena needs priorities. Bobby needs to know what it costs him.

## Slide 5: What we owe them
**Layout:** concept
### Card content
- `kicker`: "scope"
- `title`: "What we owe them"
- `subhead`: "A password security assessment"
- `section_kicker`: "THE DELIVERABLE"
- `card_heading`: "Two environments, compared"
- `lead`: "Delivered as one Word document."
### Bullets
- Which accounts fall
- Why they fall
- How the environments compare
- What to fix first
### Video Script
What we owe them is a password security assessment: which accounts fall, why they fall, how the two environments compare and what to fix first. You get there in three parts, each graded on its own: two training labs, then the engagement.

## Slide 6: Ground rules
**Layout:** concept
### Card content
- `kicker`: "rules"
- `title`: "Ground rules"
- `subhead`: "Authorized work only, with written permission"
- `section_kicker`: "GROUND RULES"
- `card_heading`: "These are offensive tools"
- `lead`: "Crack the Alamo hash files we give you. Nothing else."
### Bullets
- Never a real account
- Not even a friend who asks
- One folder: Module4_Screenshots
- Your abc123 shows in every capture
### Video Script
Ground rules, and read these twice. This is offense. These tools are for authorized work only, with written permission. In this module you crack the Alamo hash files we give you and nothing else. Never a real account, not even a friend's who asked you to. You need your Kali machine. Put every capture in one folder, Module4_Screenshots, and your A B C one two three has to show in them.

## Slide 7: Windows Password Cracking
**Layout:** concept
### Card content
- `kicker`: "lab 4.1"
- `title`: "Windows Password Cracking"
- `subhead`: "About 2 and a half to 4 hours"
- `section_kicker`: "MAYA RODRIGUEZ, SENIOR PENETRATION TESTER"
- `card_heading`: "“People are predictable.”"
- `lead`: "Cracking means guessing, hashing and looking for a match."
- `art`: "headshots/maya-rodriguez.png"
### Bullets
- Screenshots 01 through 10
- A quiz on your own results
- NTLM has no salt, so it is fast
### Video Script
Lab 4.1 is Windows Password Cracking, about 2 and a half to 4 hours. Systems don't store your password. They store a fingerprint of it, called a hash. Cracking means guessing words, hashing each guess and looking for a match. Windows NTLM hashes have no salt, so the same password always produces the same hash, and that makes them fast to attack. Maya Rodriguez tells you where to start. [maya] People are predictable. Sports teams, kids' names, graduation years.

## Slide 8: Eight corporate accounts
**Layout:** concept
### Card content
- `kicker`: "lab 4.1"
- `title`: "Eight corporate accounts"
- `subhead`: "Two tools, one results table"
- `section_kicker`: "WHAT YOU DO"
- `card_heading`: "John, then Hashcat"
- `lead`: "A password that survives is a finding too."
### Bullets
- Get the hash file and rockyou
- Attack with John the Ripper
- Attack again with Hashcat
- Table all eight, cracked or not
### Video Script
You download the corporate hash file, eight accounts, and unzip the rockyou wordlist if it's still compressed. You attack it with John the Ripper, telling it these are NT hashes. Then you attack it again with Hashcat, which wants bare hashes, so you trim the file first. Then you build a results table for all eight, cracked or not. Not every password will crack. That's by design, and a survivor is a finding too. But if nothing cracks quickly, something is set up wrong. This lab is screenshots 01 through 10, plus a Canvas quiz.

## Slide 9: Linux Password Cracking
**Layout:** concept
### Card content
- `kicker`: "lab 4.2"
- `title`: "Linux Password Cracking"
- `subhead`: "About 3 to 4 hours"
- `section_kicker`: "THE PLANT FLOOR"
- `card_heading`: "Salted, and slow on purpose"
- `lead`: "Linux uses SHA-512 and mixes a salt into each password."
### Bullets
- Read the hash: algorithm, salt, hash
- John, then Hashcat
- Mark individual, shared and service
- Screenshots 11 through 20, and a quiz
### Video Script
Lab 4.2 is Linux Password Cracking, about 3 to 4 hours. Now the plant floor. Linux uses SHA-512 with a salt, which is random text mixed into each password before hashing, and it's also built to be slow. You pick out the three parts of the hash: algorithm, salt and hash. You read the two manual pages the lab asks for. You run John, then Hashcat, and you build the results table, marking which accounts are individual, shared or service accounts. This is screenshots 11 through 20, with its own quiz.

## Slide 10: Write down four speeds
**Layout:** concept
### Card content
- `kicker`: "lab 4.2"
- `title`: "Write down four speeds"
- `subhead`: "You will need every one"
- `section_kicker`: "YOUR NUMBERS"
- `card_heading`: "Nothing is broken"
- `lead`: "Speeds drop from millions a second to thousands."
### Bullets
- John on Windows and Linux
- Hashcat on Windows and Linux
- Optional bonus: build a wordlist
- Use Carmen Vega's employee dossiers
### Video Script
Your speeds will drop from millions or billions of guesses a second to thousands. Nothing is broken. That's the lesson. Write down all four speeds, John and Hashcat, on both Windows and Linux. You'll need every one. There's also an optional bonus: our O-sint analyst, Carmen Vega, built dossiers on Alamo's employees. Build your own wordlist from them and see who else falls.

## Slide 11: EP 4 setup
**Layout:** structure
### Card content
- `kicker`: "ep 4"
- `title`: "The engagement"
- `subhead`: "About 3 to 4 and a half hours, and it's billable"
- `lead`: "Three moves, in this order."
### Cards
- FIRST | Set up the document | Template, desktop Word, Navigation Pane, properties, cover page
- THEN | Compare | Speed table from your own numbers, four questions
- THEN | Recommend | By environment, with evidence for Elena
### Video Script
E P 4 is the engagement, about 3 to 4 and a half hours. This time is billable, and there's no new cracking. This is where you turn results into advice. Set up the document first. Download the E P 4 template, open it in desktop Word, turn on the Navigation Pane, set your name and your A B C one two three in the document properties, and fill in the cover page. Then bring in your lab work.

## Slide 12: Four questions
**Layout:** concept
### Card content
- `kicker`: "ep 4"
- `title`: "Four questions"
- `subhead`: "After your speed table"
- `section_kicker`: "COMPARE"
- `card_heading`: "Which side is at greater risk?"
- `lead`: "Look at the passwords people chose, not just the algorithm."
### Bullets
- Why did NTLM crack faster?
- What protects Linux that NTLM lacks?
- Which is at greater risk, and why?
- What should each fix first?
### Video Script
Compare the two environments with a speed table built from your own numbers, including how many times faster Windows cracked. Then answer four questions. Why did NTLM crack faster? What protects Linux that NTLM doesn't have? Which environment is at greater risk, and why? Look at the passwords people chose, not just the algorithm. And what should each one fix first?

## Slide 13: Recommend by environment
**Layout:** two_column
### Card content
- `kicker`: "ep 4"
- `title`: "Recommend by environment"
- `subhead`: "Two places, two plans"
- `left_kicker`: "OFFICE"
- `left_heading`: "Windows"
- `right_kicker`: "PLANT FLOOR"
- `right_heading`: "Linux"
### Left bullets
- A password policy can ship tomorrow
- Fix the predictable choices
### Right bullets
- Shared accounts and old service accounts
- A man named Frank fights every change
### Video Script
Recommend by environment. The office can push a password policy tomorrow. The plant floor has shared accounts, old service accounts and a man named Frank who fights every change. Give Elena the evidence she needs.

## Slide 14: One .docx, two parts
**Layout:** two_column
### Card content
- `kicker`: "packet"
- `title`: "One .docx, two parts"
- `subhead`: "40 percent for us, 60 percent for Alamo"
- `left_kicker`: "PART I, 40%"
- `left_heading`: "Internal"
- `right_kicker`: "PART II, 60%"
- `right_heading`: "Client deliverable"
### Left bullets
- Timesheet with a subtotal for each
- Runbook: every tool
- An honest Analyst Reflection
### Right bullets
- Executive Summary and Methodology
- Findings and Risk Analysis
- Recommendations and Appendix
### Video Script
The packet is one Word file in two parts. Part one is for us, and it's 40 percent: a timesheet with the two labs as internal training and E P 4 as billable, with a subtotal for each, a Runbook entry for every tool, and an honest Analyst Reflection. Part two is for Alamo, and it's 60 percent: Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

## Slide 15: Make the gap obvious
**Layout:** concept
### Card content
- `kicker`: "packet"
- `title`: "Make the gap obvious"
- `subhead`: "Marcus Chen, Founder, NEXUS Security"
- `section_kicker`: "FROM THE TOP"
- `card_heading`: "One page, no hashes"
- `lead`: "“Make the gap between them obvious.”"
- `art`: "headshots/marcus-chen.png"
### Bullets
- No jargon in the Executive Summary
- Findings: environment, crack time, method
- Comparison follows the last finding
- Weigh risk under CMMC obligations
### Video Script
Our founder, Marcus Chen, has one note for you. [marcus] Your executive summary has to make the gap between them obvious. [john] That summary is one page at most, with no hashes and no jargon. Findings are numbered, highest severity first, each naming the environment, the crack time and the method that worked, and the platform comparison goes after your last numbered finding. Risk Analysis weighs likelihood against impact under Alamo's CMMC obligations. Recommendations separate Monday morning from next quarter, and office from plant floor.

## Slide 16: Where people lose points
**Layout:** policy
### Card content
- `kicker`: "points"
- `title`: "Where people lose points"
- `subhead`: "All of it is avoidable"
- `rules_kicker`: "CHECK BEFORE YOU SUBMIT"
### Rules
- Proof | Every cracked password appears in a capture
- 20 screenshots | The labs give exactly 20
- 10 references | Each cited; textbook does not count
- No ducks | One leftover duck costs 10 percent
- Word only | Updated fields, no PDF
### Video Script
Here's where people lose points. Claiming a crack you can't show. Every password you report has to appear in a John or Hashcat capture, and a table you typed is not proof. Fewer than 20 qualifying screenshots, and the labs give you exactly 20, so you have none to spare. Fewer than 10 references, each cited in the text, and the textbook doesn't count. A leftover duck, which costs 10 percent. And hand-typed captions or references, fields that aren't updated, or a PDF.

## Slide 17: Submit early, then check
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
- Open it after uploading
- Word format only
### Video Script
Submit at least ten minutes early, then open the file in Canvas to make sure it's the right one. Late work is not accepted.

## Slide 18: AI, and help
**Layout:** support
### Card content
- `kicker`: "help"
- `title`: "AI, and help"
- `subhead`: "A tutor, not a ghostwriter"
- `philo_kicker`: "AI"
- `philo_heading`: "Ask it to explain"
- `philo_body`: "Flags and errors. Never your report or your results."
### Channels
- Discord | #module-4-help
- Email | Private matters only
- One-on-one | Book a time
- Drop-in | Tuesdays, 6:00 p.m. Central
### Video Script
Use AI to explain a flag or decode an error. It doesn't write your report or fake your results. When you're stuck, post in the module 4 help channel on Discord, email me for anything private, book a one-on-one, or come to the Tuesday drop-in at 6 p.m. Central.

## Slide 19: Your action items
**Layout:** two_column
### Card content
- `kicker`: "actions"
- `title`: "Your action items"
- `subhead`: "Log your hours as you go"
- `left_kicker`: "GET READY"
- `left_heading`: "Labs"
- `right_kicker`: "THEN DELIVER"
- `right_heading`: "EP 4"
### Left bullets
- Confirm your Kali VM works
- Create Module4_Screenshots
- Lab 4.1: screenshots 01 to 10, quiz
- Lab 4.2: screenshots 11 to 20, quiz
### Right bullets
- Set up the template
- Speed table and four questions
- Advice for each environment
- Check every crack, upload, confirm
### Video Script
Your action items. Confirm your Kali machine works and create the Module4_Screenshots folder. Do Lab 4.1, crack the corporate hashes, with screenshots 01 through 10, and take the quiz. Do Lab 4.2, crack the plant hashes, record all four speeds, with screenshots 11 through 20, and take that quiz. Set up your template. Build the speed table and answer the four questions. Write findings, risk and recommendations for each environment. Check that every crack is backed by a capture, upload, and confirm it in Canvas. Log your hours as you go. All three assignments land on the E P 4 timesheet. Your first move is to start your Kali machine and make sure it still runs.
