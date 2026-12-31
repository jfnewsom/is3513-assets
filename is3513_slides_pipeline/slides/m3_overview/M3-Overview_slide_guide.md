# Module 3 Overview (video briefing)

Source: pages/support/json/module_overviews/module_3_briefing.md

## Slide 1: Module 3
**Layout:** title
### Card content
- `course_id`: "IS3513"
- `course_name`: "Module 3 Overview"
- `subtitle`: "Network Traffic Analysis for Gulf Coast Healthcare"
### Video Script
Welcome to Module 3. This is your kickoff briefing. A familiar client, and live traffic. By the end of this video you'll know what they need, what we owe them, and how you're going to get ready. There's a list of action items at the end.

## Slide 2: Back to Gulf Coast
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "Back to Gulf Coast"
- `subhead`: "The patient portal now runs in Azure"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "Who we're working for"
- `lead`: "Their team has seen network patterns they cannot explain."
- `art`: "art/web/pg-module-3.webp"
### Bullets
- Portal moved after the ransomware attack
- Hosted by LoneStar DevOps
- An OCR audit is coming
- About 2.1 million patient records
### Video Script
We're going back to Gulf Coast Healthcare Partners, the Houston network with three hospitals, fifteen clinics and about 2.1 million patient records. After their ransomware attack 18 months ago, they moved their patient portal to Microsoft Azure, hosted by a company called LoneStar DevOps. An audit by the Office for Civil Rights is coming, and their own team has flagged some odd network patterns they can't explain.

## Slide 3: In Jennifer's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Jennifer's words"
- `subhead`: "Jennifer Walsh, CISO, Gulf Coast Healthcare"
- `section_kicker`: "WHAT SHE NEEDS"
- `card_heading`: "Know what is flowing"
- `lead`: "“Not assumptions, evidence.”"
- `art`: "headshots/jennifer-walsh.png"
### Bullets
- Cloud traffic is the question
- Auditors will ask about it
- Show what you actually saw
### Video Script
Jennifer Walsh is back. [jennifer] The OCR auditors will ask about our cloud traffic. I need evidence that we know what's flowing to Azure. Not assumptions, evidence.

## Slide 4: In Thomas's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Thomas's words"
- `subhead`: "VP Infrastructure, Gulf Coast Healthcare"
- `section_kicker`: "WHAT HE NEEDS"
- `card_heading`: "Was it the right call?"
- `lead`: "“Tell me what I should be watching.”"
- `art`: "headshots/thomas-kowalski.png"
### Bullets
- He made the move to cloud
- Be honest with him
- Be constructive
### Video Script
You'll also answer to Thomas Kowalski, their Vice President of Infrastructure. [thomas] After the ransomware, I moved everything I could to cloud. Tell me it was the right call, and tell me what I should be watching. [john] Thomas made that call himself. Be honest with him, and be constructive.

## Slide 5: What we owe them
**Layout:** concept
### Card content
- `kicker`: "scope"
- `title`: "What we owe them"
- `subhead`: "A network traffic analysis of the portal"
- `section_kicker`: "THE DELIVERABLE"
- `card_heading`: "Escalate, or stand down?"
- `lead`: "One clear answer for Jennifer, backed by packets."
### Bullets
- Capture real traffic to the portal
- Analyze what is in it
- Rank what you find
- Two training labs, then the engagement
### Video Script
What we owe them is a network traffic analysis of the portal, and a clear answer to one question: should Jennifer escalate, or stand down? You get there in three parts, each graded on its own: two training labs, then the engagement.

## Slide 6: Ground rules
**Layout:** concept
### Card content
- `kicker`: "rules"
- `title`: "Ground rules"
- `subhead`: "You need your Kali VM"
- `section_kicker`: "GROUND RULES"
- `card_heading`: "Stay inside the assignment"
- `lead`: "On the live portal, do what the page asks and nothing beyond it."
### Bullets
- One folder: Module3_Screenshots
- Kali captures show your abc123
- Wireshark runs on your computer
- No abc123 needed in Wireshark shots
### Video Script
Ground rules. On the live portal, do what the assignment page asks and nothing beyond it. You need your Kali machine. Put every capture from all three assignments in one folder, Module3_Screenshots. Anything you capture from Kali has to show your A B C one two three. We know it won't show up in your Wireshark screenshots, because Wireshark runs on your own computer, and that's okay here.

## Slide 7: Network Addressing
**Layout:** concept
### Card content
- `kicker`: "lab 3.1"
- `title`: "Network Addressing"
- `subhead`: "About 2 to 3 hours"
- `section_kicker`: "DEREK MITCHELL, BLUE TEAM LEAD"
- `card_heading`: "“CIDR isn't just math.”"
- `lead`: "You cannot read traffic until you can read addresses."
- `art`: "headshots/derek-mitchell.png"
### Bullets
- Screenshots 01 through 06
- A Canvas quiz
- Learn the method; you may calculate
### Video Script
Lab 3.1 is Network Addressing Fundamentals, about 2 to 3 hours. Here's Derek. [derek] CIDR isn't just math. It's how you define your attack surface. [john] You can't read traffic until you can read addresses, so that's where we start. This lab is screenshots 01 through 06, plus a Canvas quiz. Learn the method, because the quiz can ask you to calculate.

## Slide 8: Addresses
**Layout:** two_column
### Card content
- `kicker`: "lab 3.1"
- `title`: "Addresses"
- `subhead`: "What you practice"
- `left_kicker`: "THE MATH"
- `left_heading`: "Numbers and subnets"
- `right_kicker`: "YOUR NETWORK"
- `right_heading`: "Where you are"
### Left bullets
- Decimal, binary and hexadecimal
- CIDR: size, start and end
- Split a network and list every piece
### Right bullets
- Check your math with MX Toolbox
- Address, gateway and DNS, host and Kali
- Draw the path to the portal
### Video Script
You'll convert between decimal, binary and hexadecimal. With CIDR notation, you'll work out how big a network is, where it starts and where it ends. Then you'll split a network into smaller pieces and list every one, and check your math with the MX Toolbox subnet calculator. Then you look at your own networks, the address, gateway and name server for both your computer and Kali, and you draw the path from your Kali machine to Gulf Coast's portal in Azure.

## Slide 9: Protocol Analysis
**Layout:** concept
### Card content
- `kicker`: "lab 3.2"
- `title`: "Protocol Analysis"
- `subhead`: "About 3 to 4 hours"
- `section_kicker`: "CARMEN VEGA, JUNIOR ANALYST"
- `card_heading`: "“Check your interface.”"
- `lead`: "Install Wireshark on your computer, not inside Kali."
- `art`: "headshots/carmen-vega.png"
### Bullets
- Screenshots 07 through 19
- Its own Canvas quiz
- Your notes become the Runbook
### Video Script
Lab 3.2 is Protocol Analysis Tools, about 3 to 4 hours. This is Wireshark. Install it on your own computer, not inside Kali. In the engagement you'll capture traffic leaving your machine, and Kali's virtual adapter won't show you that. Carmen Vega, one of our junior analysts, learned this one the hard way. [carmen] I once captured on the wrong interface for 30 minutes. Check your interface BEFORE you start.

## Slide 10: Inside Wireshark
**Layout:** two_column
### Card content
- `kicker`: "lab 3.2"
- `title`: "Inside Wireshark"
- `subhead`: "Filters, protocols and techniques"
- `left_kicker`: "SEE THE TRAFFIC"
- `left_heading`: "Filters and protocols"
- `right_kicker`: "READ THE TRAFFIC"
- `right_heading`: "Four techniques"
### Left bullets
- Capture filter limits what you record
- Display filter limits what you see
- TCP, UDP, HTTP, TLS, DNS, ICMP
### Right bullets
- Follow a TCP stream
- Endpoint statistics
- IO graphs and flow graphs
### Video Script
You'll learn two kinds of filters. A capture filter limits what you record. A display filter limits what you see, and they use different syntax. You'll learn six protocols, TCP, UDP, HTTP, TLS, DNS and ICMP, and for each one, what it does, which port it uses and whether it's safe. You'll practice four techniques: following a TCP stream, endpoint statistics, IO graphs and flow graphs. Then you get a training capture with a real problem in it. Find it, and say how you'd fix it. This lab is screenshots 07 through 19, with its own quiz. Take notes as you go.

## Slide 11: EP 3 setup
**Layout:** structure
### Card content
- `kicker`: "ep 3"
- `title`: "The engagement"
- `subhead`: "About 4 to 5 and a half hours, and it's billable"
- `lead`: "Three moves, in this order."
### Cards
- FIRST | Set up the document | Template, desktop Word, Navigation Pane, properties, cover page
- THEN | Capture | Generate the traffic, screenshots 20 through 24
- THEN | Analyze | Apply every technique, screenshots 25 through 30
### Video Script
E P 3 is the engagement, about 4 to 5 and a half hours. Now the traffic is real, and the time is billable. Set up the document first. Download the E P 3 template, open it in desktop Word, turn on the Navigation Pane, set your name and your A B C one two three in the document properties, and fill in the cover page. Then you capture, and then you analyze.

## Slide 12: Aim your capture
**Layout:** concept
### Card content
- `kicker`: "ep 3"
- `title`: "Aim your capture"
- `subhead`: "Start capturing before you generate traffic"
- `section_kicker`: "THE CAPTURE"
- `card_heading`: "Traffic from Kali, capture on your computer"
- `lead`: "Look up the portal address and filter on it."
### Bullets
- Use the adapter your traffic leaves through
- SSH in, then browse HTTPS and HTTP
- Compare headers with curl
- Look around the server
### Video Script
Look up the portal's address first. Then start Wireshark on the adapter your traffic really leaves through, with a capture filter for that address. With the capture running, switch to Kali and make traffic. S S H into the portal with the account on the assignment page. Browse it over HTTPS, then over plain HTTP. Request the headers both ways with curl and compare them. Then look around the server: the web folders, the Gulf Coast application files and the web server configuration.

## Slide 13: Check, then analyze
**Layout:** concept
### Card content
- `kicker`: "ep 3"
- `title`: "Check, then analyze"
- `subhead`: "Screenshots 20 through 30"
- `section_kicker`: "BEFORE YOU STOP"
- `card_heading`: "SSH, HTTP and TLS"
- `lead`: "All three have to show in Protocol Hierarchy."
### Bullets
- Missing one? Generate it again
- Save the capture file
- Rank: Critical, High, Medium, Low
- Redact anything sensitive
### Video Script
Check before you stop. Protocol Hierarchy has to show S S H, HTTP and TLS. If something's missing, go back and generate it. Then save the capture file. Those are screenshots 20 through 24. Now apply every technique to your live capture: protocol distribution, endpoints, TCP streams, the IO graph and the flow graph. Rank what you find as Critical, High, Medium or Low. Those are screenshots 25 through 30. If you come across sensitive data, prove you could reach it and leave it where it is, and redact it in your evidence.

## Slide 14: One .docx, two parts
**Layout:** two_column
### Card content
- `kicker`: "packet"
- `title`: "One .docx, two parts"
- `subhead`: "40 percent for us, 60 percent for Gulf Coast"
- `left_kicker`: "PART I, 40%"
- `left_heading`: "Internal"
- `right_kicker`: "PART II, 60%"
- `right_heading`: "Client deliverable"
### Left bullets
- Timesheet: labs internal, EP 3 billable
- Runbook: every tool, all three assignments
- An honest Analyst Reflection
### Right bullets
- Executive Summary and Methodology
- Findings and Risk Analysis
- Recommendations and Appendix
### Video Script
The packet is one Word file in two parts. Part one is for us, and it's 40 percent: a timesheet with the two labs as internal training and E P 3 as billable, a Runbook entry for every tool from all three assignments, and an honest Analyst Reflection. Part two is for Gulf Coast, and it's 60 percent: Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

## Slide 15: Writing for Gulf Coast
**Layout:** policy
### Card content
- `kicker`: "packet"
- `title`: "Writing for Gulf Coast"
- `subhead`: "Readers who do not read packet captures"
- `rules_kicker`: "PART II"
### Rules
- Executive Summary | One page; escalate or stand down
- Findings | Numbered by severity, with packet or screenshot evidence
- Risk Analysis | Likelihood against impact, each on its merits
- Recommendations | Monday morning versus next quarter
### Video Script
The Executive Summary is one page at most, for people who don't read packet captures, and it answers the question: escalate or stand down. Findings are numbered and ordered by severity, each with packet or screenshot evidence and business impact. Risk Analysis weighs likelihood against impact. Rate each finding on its own merits. And Recommendations separate Monday morning fixes from next quarter's budget.

## Slide 16: Where people lose points
**Layout:** policy
### Card content
- `kicker`: "points"
- `title`: "Where people lose points"
- `subhead`: "All of it is avoidable"
- `rules_kicker`: "CHECK BEFORE YOU SUBMIT"
### Rules
- 10 references | Collect them during the labs
- 20 screenshots | Fewer than 20 costs you
- No ducks | One leftover duck costs 10 percent
- Claims | Your own evidence has to support them
- Word only | One-page summary, updated fields, no PDF
### Video Script
Here's where people lose points. References. You need at least 10, each one cited in the text, and the textbook doesn't count. Collect them while you do the labs, not the night it's due. Fewer than 20 qualifying screenshots. A leftover duck, which costs 10 percent. An Executive Summary that runs past one page. A claim your own evidence doesn't support. And hand-typed captions or references, fields that aren't updated, or a PDF.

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
- `philo_body`: "Filters and errors. Never your report or your evidence."
### Channels
- Discord | #module-3-help
- Email | Private matters only
- One-on-one | Book a time
- Drop-in | Tuesdays, 6:00 p.m. Central
### Video Script
Use AI to explain a filter or decode an error. It doesn't write your report or fake your evidence. When you're stuck, post in the module 3 help channel on Discord, email me for anything private, book a one-on-one, or come to the Tuesday drop-in at 6 p.m. Central.

## Slide 19: Your action items
**Layout:** two_column
### Card content
- `kicker`: "actions"
- `title`: "Your action items"
- `subhead`: "Log your hours as you go"
- `left_kicker`: "GET READY"
- `left_heading`: "Labs"
- `right_kicker`: "THEN DELIVER"
- `right_heading`: "EP 3"
### Left bullets
- Confirm your Kali VM works
- Create Module3_Screenshots
- Lab 3.1: screenshots 01 to 06, quiz
- Lab 3.2: screenshots 07 to 19, quiz
### Right bullets
- Set up the template
- Capture: screenshots 20 to 24
- Analyze: screenshots 25 to 30
- Write, check, upload, confirm
### Video Script
Your action items. Confirm your Kali machine works and create the Module3_Screenshots folder. Do Lab 3.1, with screenshots 01 through 06, and take the quiz. Do Lab 3.2: install Wireshark on your computer and work through screenshots 07 through 19, then take that quiz. Set up your template. Capture, with screenshots 20 through 24. Analyze, with screenshots 25 through 30. Write both parts of the packet, check it, upload it, and confirm it in Canvas. Log your hours as you go. All three assignments land on the E P 3 timesheet. Your first move is to start your Kali machine and make sure it still runs.
