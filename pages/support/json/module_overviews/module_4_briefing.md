## The client

Alamo Industries is a San Antonio aerospace and defense manufacturer with about 2,500 employees. To keep their Department of Defense contracts, they need CMMC Level 2 certification, and passwords are going to come up.

They run two very different environments: a Windows corporate office and a Linux plant floor.

@elena-vasquez|Elena Vasquez|IT Manager, Alamo Industries|I own both the corporate domain and the plant-floor systems, and I already know they are not in the same shape. Show me the gap and tell me what to fix first for CMMC.

@bobby-alamo|Bobby Alamo III|President & CEO, Alamo Industries|We can't afford a production-floor incident. Show me where the credential gaps are and what fixing them costs.

Elena needs priorities. Bobby needs to know what it costs him.

## What we owe them

A password security assessment: which accounts fall, why they fall, how the two environments compare and what to fix first. You get there in three parts, each graded on its own: two training labs, then the engagement.

## Ground rules

This is offense. These tools are for authorized work only, with written permission. In this module you crack the Alamo hash files we give you and nothing else. Never a real account, not even a friend's who asked you to.

You need your Kali VM. Put every capture in one folder, Module4_Screenshots. Your abc123 has to show in them.

## Lab 4.1: Windows Password Cracking (about 2 and a half to 4 hours)

Systems don't store your password. They store a fingerprint of it, called a hash. Cracking means guessing words, hashing each guess and looking for a match.

Windows NTLM hashes have no salt, so the same password always produces the same hash. That makes them fast to attack.

@maya-rodriguez|Maya Rodriguez|Senior Penetration Tester, NEXUS Security|People are predictable. Sports teams, kids' names, graduation years.

You'll do this:

1. Download the corporate hash file, eight accounts, and unzip the rockyou wordlist if it's still compressed.
2. Attack it with John the Ripper. Tell it the format is NT.
3. Attack it again with Hashcat, mode 1000. Hashcat wants bare hashes, so cut out the fourth field first.
4. Build a results table for all eight, cracked or not.

Not every password will crack. That's by design, and a survivor is a finding too. If nothing cracks quickly, something is set up wrong.

This is screenshots 01 through 10, plus a Canvas quiz about your own results.

## Lab 4.2: Linux Password Cracking (about 3 to 4 hours)

Now the plant floor. Linux uses SHA-512 with a salt: random text mixed into each password before hashing. It's also built to be slow.

1. Look at the hash format and pick out its three parts: algorithm, salt and hash.
2. Read the two manual pages the lab asks for.
3. Run John. It recognizes the format on its own.
4. Run Hashcat in mode 1800, and tell it the file has usernames.
5. Build the results table for these eight accounts, and mark which are individual, shared or service accounts.

Your speeds will drop from millions or billions of guesses a second to thousands. Nothing is broken. That's the lesson.

**Write down all four speeds:** John and Hashcat, on both Windows and Linux. You'll need every one.

This is screenshots 11 through 20, and its own quiz.

**Optional bonus:** our OSINT analyst, Carmen Vega, built dossiers on Alamo's employees. Build your own wordlist from them and see who else falls.

## EP 4: the engagement (about 3 to 4 and a half hours)

This time is billable. There's no new cracking. This is where you turn results into advice.

**Set up the document first.** Download the EP 4 template, open it in desktop Word, turn on the Navigation Pane, set your name and abc123 in the document properties, and fill in the cover page.

**Bring in your lab work.** Then compare the two environments: a speed table from your own numbers, and how many times faster Windows cracked. Then answer four questions.

- Why did NTLM crack faster?
- What protects Linux that NTLM doesn't have?
- Which environment is at greater risk, and why? Look at the passwords people chose, not just the algorithm.
- What should each one fix first?

**Recommend by environment.** The office can push a password policy tomorrow. The plant floor has shared accounts, old service accounts and a man named Frank who fights every change. Give Elena the evidence.

## The packet

@marcus-chen|Marcus Chen|Founder, NEXUS Security|Your executive summary has to make the gap between them obvious.

One .docx file, two parts.

**Part I is for us, and it's 40 percent.** A timesheet with the two labs as internal training and EP 4 as billable, with a subtotal for each. A Runbook entry for every tool. An honest Analyst Reflection.

**Part II is for Alamo, and it's 60 percent.** Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

- The **Executive Summary** is one page at most. No hashes and no jargon.
- **Findings** are numbered, highest severity first, each naming the environment, the crack time and the method that worked. The platform comparison goes after your last numbered finding.
- **Risk Analysis** weighs likelihood against impact under Alamo's CMMC obligations.
- **Recommendations** separate Monday morning from next quarter, and office from plant floor.

## Where people lose points

- **Claiming a crack you can't show.** Every password you report has to appear in a John or Hashcat capture. A table you typed is not proof.
- Fewer than 20 qualifying screenshots. The labs give you exactly 20, so you have none to spare.
- Fewer than 10 references, each cited in the text. The textbook doesn't count.
- A leftover duck. One costs 10 percent.
- Hand-typed captions or references, fields not updated, or a PDF.

Submit at least ten minutes early, then open the file in Canvas to confirm it's the right one. Late work is not accepted.

## Help

AI can explain a flag or decode an error. It doesn't write your report or fake your results. When you're stuck: #module-4-help on Discord, email for anything private, a one-on-one, or the Tuesday drop-in at 6:00 p.m. Central.

## Action items

1. **Get ready:** confirm your Kali VM works and create Module4_Screenshots.
2. **Lab 4.1:** crack the corporate hashes with John and Hashcat. Screenshots 01 through 10, then the quiz.
3. **Lab 4.2:** crack the plant hashes and record all four speeds. Screenshots 11 through 20, then the quiz.
4. **EP 4 setup:** download the template, set the document properties, fill in the cover.
5. **Compare:** speed table and four questions.
6. **Advise:** findings, risk and recommendations for each environment.
7. **Write the packet:** internal section for us, client deliverable for Alamo.
8. **Check and submit:** every crack backed by a capture, references, ducks, fields, Word format, then confirm the upload.

Log your hours as you go. All three assignments land on the EP 4 timesheet.
