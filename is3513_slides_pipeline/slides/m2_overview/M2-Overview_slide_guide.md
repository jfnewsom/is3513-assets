# Module 2 Overview (video briefing)

Source: pages/support/json/module_overviews/module_2_briefing.md

## Slide 1: Module 2
**Layout:** title
### Card content
- `course_id`: "IS3513"
- `course_name`: "Module 2 Overview"
- `subtitle`: "Cryptography and Authentication for Gulf Coast Healthcare"
### Video Script
Welcome to Module 2. This is your kickoff briefing. New client, new problem. By the end of this video you'll know what they need, what we owe them, and how you're going to get ready. There's a list of action items at the end.

## Slide 2: The client
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "Gulf Coast Healthcare"
- `subhead`: "A regional healthcare network in Houston"
- `section_kicker`: "THE CLIENT"
- `card_heading`: "Who we're working for"
- `lead`: "Their patient portal certificate has expired."
- `art`: "art/web/pg-module-2.webp"
### Bullets
- Three hospitals, fifteen clinics
- About 2.1 million patient records
- Rebuilt after a ransomware attack
- OCR auditors arrive in six weeks
### Video Script
Gulf Coast Healthcare Partners is a regional healthcare network in Houston: three hospitals, fifteen clinics and about 2.1 million patient records. A ransomware attack forced them to rebuild their infrastructure, and they are still earning back their patients' trust. Now their patient portal's security certificate has expired. Patients are getting browser warnings, and auditors from the Office for Civil Rights, who enforce HIPAA, arrive in six weeks.

## Slide 3: In Jennifer's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Jennifer's words"
- `subhead`: "Jennifer Walsh, CISO, Gulf Coast Healthcare"
- `section_kicker`: "WHAT SHE NEEDS"
- `card_heading`: "Proof for the auditors"
- `lead`: "“I can't afford another finding.”"
- `art`: "headshots/jennifer-walsh.png"
### Bullets
- Fix the problem
- Document what you did
- Hand over evidence
### Video Script
Our first contact is Jennifer Walsh, their Chief Information Security Officer. [jennifer] Fix it, document it, and give me evidence I can hand to HIPAA auditors. The OCR audit is on the horizon. I can't afford another finding.

## Slide 4: In Dr. Okonkwo's words
**Layout:** concept
### Card content
- `kicker`: "client"
- `title`: "In Dr. Okonkwo's words"
- `subhead`: "CMIO, Gulf Coast Healthcare"
- `section_kicker`: "WHAT HE NEEDS"
- `card_heading`: "Patient trust"
- `lead`: "“Don't let us lose it again.”"
- `art`: "headshots/michael-okonkwo.png"
### Bullets
- Jennifer needs proof
- He needs patients to feel safe
- Your work has to serve both
### Video Script
Our second contact is Dr. Michael Okonkwo, their Chief Medical Information Officer. [michael] Every browser warning a patient sees is one more reason they distrust us. We just rebuilt that trust after the ransomware incident. Don't let us lose it again. [john] Hear both of them. Jennifer needs proof. Dr. Okonkwo needs patients to feel safe.

## Slide 5: What we owe them
**Layout:** concept
### Card content
- `kicker`: "scope"
- `title`: "What we owe them"
- `subhead`: "A fix, and the report that proves it"
- `section_kicker`: "THE DELIVERABLE"
- `card_heading`: "A working certificate"
- `lead`: "Delivered with one Word document: the Engagement Packet."
### Bullets
- What was wrong
- What we did
- Proof that it worked
- Two training labs, then the engagement
### Video Script
What we owe them is a working certificate, and a report that shows what was wrong, what we did and that it worked. You get there in three parts, each graded on its own: two training labs, then the engagement.

## Slide 6: Ground rules
**Layout:** concept
### Card content
- `kicker`: "rules"
- `title`: "Your machine only"
- `subhead`: "You need your Kali VM from Lab 1.1"
- `section_kicker`: "GROUND RULES"
- `card_heading`: "Where you may work"
- `lead`: "Before you start."
### Bullets
- Your own virtual machine
- The Gulf Coast container running on it
- One folder: Module2_Screenshots
- Your abc123 in every capture
### Video Script
Ground rules. You work only on your own virtual machine and on the Gulf Coast container running on it. You need your Kali machine from Lab 1.1 before you start. Make one folder, Module2_Screenshots, and put every capture from all three assignments in it. Your A B C one two three has to show in every one.

## Slide 7: Lab 2.1
**Layout:** concept
### Card content
- `kicker`: "lab 2.1"
- `title`: "Cryptographic Foundations"
- `subhead`: "About 2 to 3 hours"
- `section_kicker`: "MARIA DELGADO, SECURITY COMPLIANCE"
- `card_heading`: "“What you can prove”"
- `lead`: "OpenSSL and standard Linux tools."
- `art`: "headshots/maria-delgado.png"
### Bullets
- Four skills
- Screenshots 01 through 09
- A Canvas quiz on your own output
- Keep the VM running for it
### Video Script
Lab 2.1 is Cryptographic Foundations, about 2 to 3 hours. Maria Delgado, our security compliance specialist, puts it this way: [maria] Auditors don't care what you did. They care what you can prove you did. [john] You'll practice four skills with OpenSSL and standard Linux tools. This lab is screenshots 01 through 09, plus a Canvas quiz about your own output, so keep the machine running while you take it.

## Slide 8: Four skills
**Layout:** two_column
### Card content
- `kicker`: "lab 2.1"
- `title`: "Four skills"
- `subhead`: "What each one proves"
- `left_kicker`: "SECRECY"
- `left_heading`: "Encryption"
- `right_kicker`: "PROOF"
- `right_heading`: "Integrity and identity"
### Left bullets
- Symmetric: AES-256, one password locks and unlocks
- Asymmetric: RSA public key locks, private key unlocks
### Right bullets
- Hashing: SHA-256 shows any change
- Signatures: who signed, and nothing changed
### Video Script
First, hashing. You fingerprint a file with SHA-256, change one character and watch the whole fingerprint change. That's how you prove a record hasn't been altered. Second, symmetric encryption, where you lock and unlock a file with AES-256, and one password does both. Third, asymmetric encryption. You make an RSA key pair. The public key locks, and only the private key unlocks. This is what certificates are built on. Fourth, digital signatures. You sign with the private key and verify with the public one. That proves who signed and that nothing changed.

## Slide 9: Lab 2.2
**Layout:** concept
### Card content
- `kicker`: "lab 2.2"
- `title`: "Authentication Systems"
- `subhead`: "About 2 to 3 hours"
- `section_kicker`: "DEREK MITCHELL, BLUE TEAM LEAD"
- `card_heading`: "“Right every time.”"
- `lead`: "How you prove who you are to a server."
- `art`: "headshots/derek-mitchell.png"
### Bullets
- Screenshots 10 through 17
- Its own Canvas quiz
- Stop the Brazos container first
### Video Script
Lab 2.2 is Authentication Systems, about 2 to 3 hours. Derek Mitchell, our blue team lead, likes to say this: [derek] Attackers have to be right once. Defenders have to be right every time. [john] This lab is about how you prove who you are to a server. One trap to avoid: if the Brazos container from Module 1 is still running, stop it. It holds the S S H port, and you'll end up logging into Brazos instead of your own machine.

## Slide 10: Lab 2.2 skills
**Layout:** concept
### Card content
- `kicker`: "lab 2.2"
- `title`: "Keys and factors"
- `subhead`: "Screenshots 10 through 17"
- `section_kicker`: "WHAT YOU PRACTICE"
- `card_heading`: "Prove who you are"
- `lead`: "Something you have plus something you know."
### Bullets
- SSH keys: RSA and ED25519
- File permissions on a private key
- Authorized keys and SSH config
- Multi-factor login
### Video Script
You generate two S S H keys, one RSA and one E D 25519, and compare them. You make a copy of a private key readable by everyone, watch another user read it, then lock it down and watch that user get refused. You set up the authorized keys file and a shortcut in your S S H config. Then you require both your key and your password to log in. That's multi-factor authentication: something you have plus something you know. This lab is screenshots 10 through 17, and it has its own quiz.

## Slide 11: EP 2 setup
**Layout:** structure
### Card content
- `kicker`: "ep 2"
- `title`: "The engagement"
- `subhead`: "About 4 to 5 hours, and it's billable"
- `lead`: "Three moves, in this order."
### Cards
- FIRST | Set up the document | Template, desktop Word, Navigation Pane, properties, cover page
- THEN | Stand up the portal | Web on port 443, SSH on port 2222
- THEN | Capture, fix, verify | Screenshots 18 through 25
### Video Script
E P 2 is the engagement, about 4 to 5 hours. Now we work for Gulf Coast, and this time is billable. Set up the document first. Download the E P 2 template, open it in desktop Word, turn on the Navigation Pane, set your name and your A B C one two three in the document properties, and fill in the cover page. Then stand up the portal. You'll pull the Gulf Coast container and run it with its secure web port and its S S H port mapped. Copy the command from the page. If it says the port is taken, Brazos is still running.

## Slide 12: Before evidence
**Layout:** concept
### Card content
- `kicker`: "ep 2"
- `title`: "Capture the broken state"
- `subhead`: "Before you touch anything"
- `section_kicker`: "MARIA DELGADO, SECURITY COMPLIANCE"
- `card_heading`: "“Before-and-after”"
- `lead`: "If you fix it first, the proof is gone."
- `art`: "headshots/maria-delgado.png"
### Bullets
- View the certificate in Firefox
- Check its dates with OpenSSL
- Then, and only then, fix it
### Video Script
Capture the broken state before you touch anything. Maria again: [maria] Auditors want before-and-after evidence. [john] Open the portal in Firefox and view the certificate. Then check its dates with OpenSSL from your terminal. If you fix it first, you've destroyed your own proof.

## Slide 13: Fix it
**Layout:** concept
### Card content
- `kicker`: "ep 2"
- `title`: "Fix it, then verify"
- `subhead`: "Read the README on the server first"
- `section_kicker`: "ON THE PORTAL"
- `card_heading`: "Five steps"
- `lead`: "A Firefox warning afterward is expected."
### Bullets
- Signing request with the existing key
- Sign with the Gulf Coast CA, one year
- Install, restart, start it again
- Verify the new dates
### Video Script
Then fix it. S S H into the container and read the README the last administrator left. Create a certificate signing request using the existing private key. Sign it with Gulf Coast's certificate authority, good for one year. Install the new certificate. Restart the web server. That drops your connection and may stop the container, so start it again. Then verify the new dates with OpenSSL and in the browser. Firefox will still warn you. That's expected, because it doesn't trust Gulf Coast's internal certificate authority. The dates are what prove your fix.

## Slide 14: Go looking
**Layout:** concept
### Card content
- `kicker`: "ep 2"
- `title`: "Go looking for more"
- `subhead`: "Screenshots 18 through 25"
- `section_kicker`: "INVESTIGATE"
- `card_heading`: "Beyond the expired certificate"
- `lead`: "Anything concerning is its own finding."
### Bullets
- Private key permissions
- CA signature algorithm and expiration
- TLS versions the server allows
- You report it; no fix required
### Video Script
One more thing about your captures. Inside the container, the prompt doesn't show your A B C one two three, so keep your Kali command line or the machine's window title in the frame. These are screenshots 18 through 25. Then go looking for more. Check the private key's permissions, the certificate authority's signature algorithm and expiration, and which TLS versions the server allows. Anything concerning becomes its own finding. You don't have to fix it.

## Slide 15: The packet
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
- Timesheet: labs internal, EP 2 billable
- Runbook: every tool, all three assignments
- An honest Analyst Reflection
### Right bullets
- Executive Summary and Methodology
- Findings and Risk Analysis
- Recommendations and Appendix
### Video Script
The packet is one Word file in two parts. Part one is for us, and it's 40 percent: a timesheet with the two labs as internal training and E P 2 as billable, a Runbook entry for every tool from all three assignments, and an honest Analyst Reflection. Part two is for Gulf Coast, and it's 60 percent: Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

## Slide 16: Writing for Gulf Coast
**Layout:** policy
### Card content
- `kicker`: "packet"
- `title`: "Writing for Gulf Coast"
- `subhead`: "Jennifer reads it first"
- `rules_kicker`: "PART II"
### Rules
- Executive Summary | One page; trust, HIPAA exposure, uptime
- Findings | Numbered by severity, with evidence and impact
- Risk Analysis | Likelihood against impact, facing an audit
- Recommendations | Monday morning versus next quarter
### Video Script
The Executive Summary is one page at most. Jennifer reads it, so tie every line to patient trust, HIPAA exposure or keeping the portal running. Findings are numbered and ordered by severity, each with evidence and business impact. Risk Analysis weighs likelihood against impact for a healthcare provider facing an audit. And Recommendations separate Monday morning fixes from next quarter's budget, and respect that Jennifer's team is small. If you wrote notes and captioned your screenshots during the labs, much of this is already written.

## Slide 17: Where people lose points
**Layout:** policy
### Card content
- `kicker`: "points"
- `title`: "Where people lose points"
- `subhead`: "All of it is avoidable"
- `rules_kicker`: "CHECK BEFORE YOU SUBMIT"
### Rules
- 20 screenshots | You will have 25 to draw from
- 10 references | Each cited; textbook does not count
- No ducks | One leftover duck costs 10 percent
- One-page summary | Running over costs 10 percent
- Word only | Let Word build fields; a PDF earns zero
### Video Script
Here's where people lose points. Fewer than 20 qualifying screenshots. You'll have 25 to draw from. Fewer than 10 references, each one cited in the text. The textbook doesn't count. A leftover duck costs 10 percent. An Executive Summary that runs past one page is another 10 percent. Hand-typed captions, references or Table of Contents. Let Word build them and update every field. And a PDF. Word format only, or it earns zero.

## Slide 18: Submitting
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
- No resubmission after the deadline
- Get it right this time
### Video Script
Submit at least ten minutes early, then open the file in Canvas to make sure it's the right one. Late work is not accepted. Unlike the first packet, there is no resubmission after the deadline, so get it right this time.

## Slide 19: Help
**Layout:** support
### Card content
- `kicker`: "help"
- `title`: "AI, and help"
- `subhead`: "A tutor, not a ghostwriter"
- `philo_kicker`: "AI"
- `philo_heading`: "Ask it to explain"
- `philo_body`: "Commands and errors. Never your report or your evidence."
### Channels
- Discord | #module-2-help
- Email | Private matters only
- One-on-one | Book a time
- Drop-in | Tuesdays, 6:00 p.m. Central
### Video Script
Use AI to explain a command or decode an error. It doesn't write your report or fake your evidence. When you're stuck, post in the module 2 help channel on Discord, email me for anything private, book a one-on-one, or come to the Tuesday drop-in at 6 p.m. Central.

## Slide 20: Action items
**Layout:** two_column
### Card content
- `kicker`: "actions"
- `title`: "Your action items"
- `subhead`: "Log your hours as you go"
- `left_kicker`: "GET READY"
- `left_heading`: "Labs"
- `right_kicker`: "THEN DELIVER"
- `right_heading`: "EP 2"
### Left bullets
- Confirm your Kali VM works
- Create Module2_Screenshots
- Lab 2.1: screenshots 01 to 09, quiz
- Lab 2.2: screenshots 10 to 17, quiz
### Right bullets
- Set up the template
- Capture, fix, verify: 18 to 25
- Investigate, then write both parts
- Check, upload, confirm in Canvas
### Video Script
Your action items. Confirm your Kali machine works and create the Module2_Screenshots folder. Do Lab 2.1, with screenshots 01 through 09, and take the quiz. Do Lab 2.2, with screenshots 10 through 17, and take that quiz. Then set up your template, capture the expired certificate, fix it and verify it with screenshots 18 through 25, look for additional findings, write both parts of the packet, check it, upload it, and confirm it in Canvas. Log your hours as you go. All three assignments land on the E P 2 timesheet. Your first move is to start your Kali machine. Go make sure it still runs.
