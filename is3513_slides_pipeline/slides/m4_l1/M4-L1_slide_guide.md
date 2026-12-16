# M4-L1 Slide Guide: Lab 4.1 Windows Password Cracking

**Deck ID:** M4-L1
**Title:** Module 4 • Lab 4.1: Windows Password Cracking
**Source structure:** DRAFT outline, 12 slides, built from the lab JSON's four checkpoints and the art plan in `M4-L1_L2_L3_image_prompts.md` (generated art on slides 2 and 5). Same shape as the other lab decks. Needs John's review.
**Source content:** pages/labs/json/lab4_1_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 8 minutes narrated (the lab's own time guide is 2.5 to 4 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `lab 4.1`. Professor voice, no client, executive or mentor named (the JSON names the client, its IT manager and a mentor; labs name none), no em-dashes. Commands, flags, file paths and hash mode numbers are never read aloud and none appears on a slide: the assignment sheet owns them. No cracked password and no count of cracked accounts is stated; the sheet's "not all of them crack" is the only outcome claim. Acronyms are spelled with spaces in the Video Script (N T L M, M D four, G P U, V M, A B C one two three) so ElevenLabs reads the letters; on-slide text collapses them. The title slide's notes are only the opening line. Slide 10 uses the table layout. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says; claims about the hash format come from the lab sheet itself, not from an outside page.

**Screenshot count.** Ten captures (01 to 10), per the JSON screenshot table. Module 4 numbering restarts at 01. Five files are filed under Screenshots/Lab 4.1 and the passwords in them are already blacked out: `fig-01-hash-file-contents.png` is 01, `fig-03-rockyou-wordlist-count.png` is 02, `fig-04-john-attack.png` is 03, `fig-05-hashcat-attack.png` is 07 (the Hashcat capture also shows the extraction step that is 06). The mapping is by filename match, an assumption. `fig-02-kali-wordlists-menu.png` is filed but is not one of the ten. Not filed: 04, 05, 06, 08, 09 and 10, so those steps are text-only on the slides.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 4 • Lab 4.1: Windows Password Cracking"

### Video Script
Welcome to Lab 4.1. In this lab you audit a set of Windows password hashes with two industry-standard cracking tools, and learn what the results say about how passwords should be stored.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_1_Windows_Password_Cracking.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab41-02-hash-vault.png (see M4-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 4.1"
- `title`: "What This Deck Covers"
- `subhead`: "Audit the hashes, then explain the result"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "See what an attacker sees in a credential store."
- `lead`: "You work with a sample of Windows password hashes the way a security auditor would."
- (bullets below)

### Bullets
- Inspect a file of Windows password hashes.
- Crack them with John the Ripper, then with Hashcat.
- Compare the two tools.
- Document which passwords fell, which survived, and why.

### Video Script
This lab is a password audit. You are given a sample of password hashes pulled from a Windows environment, and your job is to find out how many of them an attacker could recover. There are four checkpoints. You set up the hash file and learn to read its format. You attack it with John the Ripper. You attack it again with Hashcat. And you analyze the results into a table you will reuse in the Engagement Packet. The lab's own time guide runs two and a half to four hours, and cracking time depends on your hardware. These hashes crack quickly even without a G P U. The point is not the cracking. The point is what the results tell a client about the way their passwords are stored.

### Key Terms
- Hash: a fixed-length fingerprint of a password, stored instead of the password itself.
- Password audit: testing stored credentials to see how many can be recovered.

### Think About This
1. Why would a company hand its password hashes to an auditor?
2. What does a hash that cracks in seconds tell you about how it was protected?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_1_Windows_Password_Cracking.html

---

## Slide 3: The Hash File

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-hash-file-contents.png

### Card content
- `kicker`: "lab 4.1"
- `title`: "The Hash File"
- `subhead`: "Read the format before you attack it"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Know what you are attacking."
- `lead`: "The file holds eight accounts in a standard Windows dump format."
- (bullets below)

### Bullets
- Download the hash file into a working folder.
- Each line has a username, an ID and two hashes.
- The N T L M hash is the fourth field.
- Capture the full file with your VM name visible.

### Video Script
Checkpoint one is the hash file. Download it into a working folder in your Kali V M, and look at it before you attack it. Each line is a Windows credential dump entry: a username, an I D, an old legacy hash, and the N T L M hash, in that order. The N T L M hash is the fourth field, a thirty two character string of hexadecimal characters. There is no salt and no label for the algorithm, just the raw hash. Count the lines to scope the job, because on a real engagement, knowing how many accounts you are targeting tells you how much time to plan. Capture the file with all eight entries visible and your V M name showing.

### Key Terms
- N T L M: a legacy Windows authentication hash.
- Salt: random data added to a password before hashing, so identical passwords hash differently.

### Think About This
1. Why look at the format before you pick a tool option?
2. What does the lack of a salt mean for two users with the same password?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_1_Windows_Password_Cracking.html

---

## Slide 4: The Wordlist

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-03-rockyou-wordlist-count.png

### Card content
- `kicker`: "lab 4.1"
- `title`: "The Wordlist"
- `subhead`: "Fourteen million real passwords"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "The dictionary is the attack."
- `lead`: "The most commonly used wordlist in password auditing comes from a real breach."
- (bullets below)

### Bullets
- It holds over fourteen million leaked passwords.
- It comes from a real breach in 2009.
- If it is still compressed, extract it first.
- Capture the line count with your VM name visible.

### Video Script
The other half of the setup is the wordlist. The one the lab uses is called rock you, and it holds over fourteen million passwords leaked in a real breach in two thousand nine. It is the most commonly used wordlist in password auditing because it reflects what real people actually choose. Check that it is available and how large it is. If you get an error saying the file is missing, it is probably still compressed, and the sheet gives the one step to extract it. Capture the line count, with your V M name visible. Understand what this means: the attack you are about to run is not clever. It simply tries what people have already been known to pick.

### Key Terms
- Wordlist: a file of candidate passwords an attack tries one by one.
- Breach: an incident in which data was stolen or leaked.

### Think About This
1. Why does a list of real leaked passwords work so well?
2. What kind of password would a list like this never contain?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_1_Windows_Password_Cracking.html

---

## Slide 5: How a Dictionary Attack Works

**Layout:** concept
**Image:** NEW: lab41-05-dictionary-match.png (see M4-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 4.1"
- `title`: "How a Dictionary Attack Works"
- `subhead`: "Hash each guess and compare"
- `section_kicker`: "CONCEPT"
- `card_heading`: "A hash cannot be reversed, but it can be matched."
- `lead`: "The tool hashes every candidate and checks whether any result equals a stored hash."
- (bullets below)

### Bullets
- Take a word from the list and hash it.
- Compare the result with every stored hash.
- A match reveals the password.
- No salt means one guess is checked against all accounts at once.

### Video Script
Here is the idea behind every attack in this lab. A hash cannot be run backwards, but it can be matched. The tool takes a word from the list, hashes it the same way Windows did, and compares the result with the stored hashes. When one matches, the password is revealed, as the picture shows: a guess that fits the lock. Now think about the missing salt. Because every account is hashed the same way with nothing random added, one guess can be checked against all eight accounts at once, and two people with the same password have the same hash. A unique salt per password is the standard defense, because it forces an attacker to crack each hash separately. Without it, a fast hash falls quickly.

### Key Terms
- Dictionary attack: trying a list of likely passwords against stored hashes.
- Hash match: a computed hash equal to a stored one, revealing the password.

### Think About This
1. Why does a salt make an attacker work harder?
2. Why does the same password produce the same hash without one?

**Source:** https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

---

## Slide 6: John the Ripper

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-04-john-attack.png

### Card content
- `kicker`: "lab 4.1"
- `title`: "John the Ripper"
- `subhead`: "The long-standing auditing tool"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Run the attack, then read what it stored."
- `lead`: "John is a password security auditing tool that supports hundreds of hash types."
- (bullets below)

### Bullets
- Point John at the wordlist and tell it the hash format.
- Capture the attack running or finished.
- Display the cracked passwords, then look at the potfile.
- Not every password will crack, and that is expected.

### Video Script
Checkpoint two is John the Ripper, a password security auditing and recovery tool that has been an industry standard for decades. You run it against your hash file with the wordlist, telling it which hash format to expect, and capture it working. Pay attention to the speed, because these hashes crack very quickly. Then use John's option to display everything it cracked, and capture that. Finally, look at the potfile, the plain text file where John stores every result, which is why the display option works afterward. On a real engagement that file is sensitive, because it holds recovered passwords. Do not worry if some passwords survive. That is by design, and the ones that survive are part of your analysis. The pitfalls on the sheet: use the exact format name it gives, and if you have run John before, clear the old potfile so it does not skip hashes.

### Key Terms
- Potfile: the file where a cracking tool stores recovered passwords.
- Plaintext: the readable password recovered from a hash.

### Think About This
1. Why is a potfile sensitive on a real engagement?
2. What would you learn from a password that survives?

**Source:** https://www.openwall.com/john/

---

## Slide 7: Hashcat

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-05-hashcat-attack.png

### Card content
- `kicker`: "lab 4.1"
- `title`: "Hashcat"
- `subhead`: "The GPU-accelerated standard"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Same hashes, a different tool, a different input."
- `lead`: "Hashcat wants the raw hash alone, so you extract it from the dump first."
- (bullets below)

### Bullets
- Pull just the N T L M hash from each line into a new file.
- Run a dictionary attack, choosing the right hash mode.
- A virtual machine usually has no G P U, so use the C P U fallback.
- Capture the speed and compare it with John's.

### Video Script
Checkpoint three is Hashcat, the modern standard for high speed recovery. It wants the raw hash only, not the whole dump line, so first extract the fourth field into a new file, and check it. Inspect a line before you cut, because the wrong field gives you the numeric I D instead of a hash. Capture the extracted file with your V M name visible. Then run a dictionary attack with the same wordlist, choosing the hash mode for N T L M. A virtual machine typically has no G P U, so the sheet has you force the C P U fallback. That is fine. Capture the speed line, because you will compare it with John's rate in your analysis. Then display the results and look at Hashcat's own potfile, and note that it stores the same data in a different place.

### Key Terms
- Hash mode: the option telling Hashcat which algorithm to attack.
- G P U: a graphics processor, far faster than a C P U at this work.

### Think About This
1. Why does Hashcat need a different input file than John?
2. Why does a G P U change how fast an attack can run?

**Source:** https://hashcat.net/wiki/doku.php?id=example_hashes

---

## Slide 8: Compare the Tools

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 4.1"
- `title`: "Compare the Tools"
- `subhead`: "Speed is a security fact"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Guess speed decides password strength."
- `lead`: "Document the speed difference between the two tools in your own results."
- (bullets below)

### Bullets
- John reports one rate and Hashcat another.
- Adding a G P U raises the rate dramatically.
- Weak passwords fall in seconds whatever the algorithm.
- Record both rates for your analysis.

### Video Script
Take a moment to think about the numbers you are collecting. John reports a rate in candidates per second, and Hashcat reports one in hashes per second, and the two tools will not agree. On hardware with a G P U, Hashcat can test billions of N T L M hashes a second. The lesson is about the defender. When an attacker can guess this fast, a weak password falls in seconds no matter which algorithm is used, and a password that takes hours requires different defensive controls than one that takes seconds. Both the passwords that cracked and the ones that did not tell the client something, so record both rates and carry them into your analysis.

### Key Terms
- Cracking rate: how many guesses per second a tool can test.
- Parallelization: doing many guesses at once, which is what a G P U excels at.

### Think About This
1. Why does a faster guess rate change the defense?
2. Which rate would an attacker with a G P U care about?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_1_Windows_Password_Cracking.html

---

## Slide 9: Results and Analysis

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 4.1"
- `title`: "Results and Analysis"
- `subhead`: "Every account, cracked or not"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Explain why, not just what."
- `lead`: "Your results table becomes the foundation of the engagement packet."
- (bullets below)

### Bullets
- List all eight accounts, not just the ones that cracked.
- For cracked ones, note the password and how long it took.
- Mark survivors, and say what helped them resist.
- Explain what made the cracked ones weak.

### Video Script
Checkpoint four is the analysis, and it is where the lab becomes a client deliverable. Build a results table with every account in it, cracked or not. For each cracked password, note the plaintext and about how long it took. For each survivor, mark it as having survived the wordlist. Then analyze the pattern. Saying that a password was cracked is not enough. Explain why it was weak: a common word, too short, too predictable. And explain what helped the survivors resist. This is the reasoning a client pays for. Standards bodies recommend checking new passwords against lists of commonly used and compromised values for exactly this reason. Save your notes. They carry straight into the Engagement Packet.

### Key Terms
- Results table: a record of every account tested and the outcome.
- Entropy: a measure of how unpredictable a password is.

### Think About This
1. Why record the accounts that did not crack?
2. What makes a password resist a dictionary attack?

**Source:** https://pages.nist.gov/800-63-3/sp800-63b.html

---

## Slide 10: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 4.1"
- `title`: "Required Screenshots"
- `subhead`: "VM name visible where the sheet says so"
- `columns`: "File | What it shows"

### Rows
1. `01-hash-file-contents.png` | the hash file, all eight entries
2. `02-rockyou-wordlist-count.png` | the wordlist line count
3. `03-john-attack.png` | John running or finished
4. `04-john-results.png` | John's cracked passwords
5. `05-john-potfile.png` | John's potfile contents
6. `06-hashes-only-format.png` | the hash-only file for Hashcat
7. `07-hashcat-attack.png` | Hashcat running, speed visible
8. `08-hashcat-results.png` | Hashcat's cracked hashes
9. `09-hashcat-potfile.png` | Hashcat's potfile contents
10. `10-results-table.png` | your completed results table

### Video Script
Here is the evidence list for Lab 4.1. Ten captures, numbered one through ten, named exactly as shown. Numbering starts over at one in each module, so these are the first ten of Module four. Where the sheet says your V M name must be visible, make sure it is in the picture. The speed capture needs the speed line showing, and the last one is your own results table, which can be terminal notes, a text file or a spreadsheet. Create your Module four screenshots folder now and save each one as you go, because they all go into your Module four Engagement Packet.

### Key Terms
- None.

### Think About This
1. Which capture would you most likely forget to take?
2. Where will you save them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_1_Windows_Password_Cracking.html

---

## Slide 11: Submitting Lab 4.1

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "lab 4.1"
- `title`: "Submitting Lab 4.1"
- `subhead`: "Check the captures, then take the quiz"

### Callouts
1. `CAPTURES` | Check every capture | Your VM name is visible where the sheet requires it, and the speed shows in the Hashcat one.
2. `EVIDENCE` | Keep them together | Save all ten in your Module 4 screenshots folder. They go into your Engagement Packet.
3. `QUIZ` | Take the quiz | Take the Lab 4.1 Quiz in Canvas.

### Video Script
Three things to confirm before you finish. First, check each capture: your V M name is visible where the sheet requires it, and the speed shows in the Hashcat capture. Second, keep all ten together in your Module four screenshots folder, because they go into your Engagement Packet. Third, take the quiz in Canvas.

### Key Terms
- None.

### Think About This
1. Which capture would you re-check first?
2. What will you carry into the engagement packet?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_1_Windows_Password_Cracking.html

---

## Slide 12: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 4.1"
- `title`: "What's Next"
- `subhead`: "Lab 4.2 changes the hash format"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you crack a different kind of hash."
- `philo_body`: "Lab 4.2 uses the same tools on Linux password hashes, and the experience is very different."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-4-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Lab 4.2, where you use the same tools on Linux password hashes. Same tools, different hash format, and a very different experience, and you will document both labs for your Module four packet. Password cracking bridges offense and defense: attackers use these tools to exploit weak credentials, and defenders use the same tools to audit password strength before an attacker does. The module four help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. Why would a defender run a cracking tool?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_1_Windows_Password_Cracking.html
