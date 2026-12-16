# M4-L2 Slide Guide: Lab 4.2 Linux Password Cracking

**Deck ID:** M4-L2
**Title:** Module 4 • Lab 4.2: Linux Password Cracking
**Source structure:** DRAFT outline, 12 slides, built from the lab JSON's four checkpoints and the art plan in `M4-L1_L2_L3_image_prompts.md` (generated art on slides 2 and 5). Same shape as the Lab 4.1 deck. Needs John's review.
**Source content:** pages/labs/json/lab4_2_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 8 minutes narrated (the lab's own time guide is 3 to 4 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `lab 4.2`. Professor voice, no client, executive, mentor or character named (the JSON names all of them), no em-dashes. Commands, flags, file paths, hash mode numbers and the algorithm prefix characters are never read aloud and none appears on a slide: the assignment sheet owns them. No cracked password, account name or count of cracked accounts is stated, and no speed figure or "times slower" ratio is stated (the JSON's "roughly 100,000x" is not repeated; the sheet only says thousands versus millions or billions of hashes per second, and the deck says only "far slower"). Acronyms are spelled with spaces in the Video Script (SHA five twelve, N T L M, G P U, C P U, V M, A B C one two three) so ElevenLabs reads the letters; on-slide text collapses them. The title slide's notes are only the opening line. Slide 10 uses the table layout. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says. The Debian crypt manual page was used because the man7 copy of it would not load. SHA is the one exception to spelled acronyms: it is spoken as a word ("shah") and never spelled (John, 2026-12-03).

**Hostname rule.** The sheet says the V M name must be visible in captures 11, 12, 13, 14, 16, 17, 18 and 20. Captures 15 and 19 (the two `--show` outputs) do not say so on the sheet. Under John's 2026-12-03 ruling (hostname visible everywhere except Wireshark and browser shots) the deck tells students to show it in every capture. Flag: the sheet wording for 15 and 19 may want aligning.

**Client naming.** The required filenames contain the client's name (11 and 20), and the filed screenshot shows it in the prompt. Those are exact filenames students must use, so they appear in the table on slide 10. Nothing else names the client.

**Screenshot count.** Ten captures (11 to 20), per the JSON screenshot table. Module 4 numbering continues from Lab 4.1, which holds 01 to 10. One file is filed under Screenshots/Lab 4.2: `fig-01-alamo-hash-format.png`, which I treat as capture 11 (filename match, an assumption; the passwords in it are already blacked out and the salts and hashes are all that shows). Not filed: 12 through 20, so those steps are text-only on the slides.

**Contradiction to surface.** The sheet says in one place that you "may find fewer accounts were cracked than in Lab 4.1" and in another that the passwords the lab needs "crack fast even against SHA-512" and you are not expected to crack every one. The deck states neither as an outcome and says only that not every password will crack and that students record which did and which did not.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 4 • Lab 4.2: Linux Password Cracking"

### Video Script
Welcome to Lab 4.2. You run the same two cracking tools against Linux password hashes, and find out why the same attack feels completely different.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_2_Linux_Password_Cracking.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab42-02-shadow-capsules.png (see M4-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 4.2"
- `title`: "What This Deck Covers"
- `subhead`: "Same tools, harder target"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Compare how two platforms protect passwords."
- `lead`: "The client's plant-floor systems run Linux, so you audit a second hash format."
- (bullets below)

### Bullets
- Read the structure of a Linux password hash.
- Attack it with John the Ripper, then Hashcat.
- Compare the speed with Lab 4.1.
- Record which accounts are shared or service accounts.

### Video Script
In Lab 4.1 you audited Windows hashes. Now the same client's plant floor systems, the manufacturing and operational technology side, run Linux, so you audit those. You use the same two tools, the same wordlist, and a very different experience. There are four checkpoints. You set up the file and study the format. You attack it with John the Ripper. You attack it with Hashcat. And you build the results and the platform comparison that carry into your Engagement Packet. The lab's time guide runs three to four hours. Much of that is waiting, because this algorithm is deliberately slow, and that slowness is the lesson.

### Key Terms
- Operational technology: systems that run physical equipment, such as a plant floor.
- Platform comparison: judging how two systems differ in security strength.

### Think About This
1. Why would a plant floor run different systems than the office?
2. What do you expect to change when the hash format changes?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_2_Linux_Password_Cracking.html

---

## Slide 3: The Hash File

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-alamo-hash-format.png

### Card content
- `kicker`: "lab 4.2"
- `title`: "The Hash File"
- `subhead`: "Look at it before you attack it"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "A very different format from Lab 4.1."
- `lead`: "Linux keeps hashes in a shadow file, readable only by privileged users."
- (bullets below)

### Bullets
- Download the plant hash file into your working folder.
- Display it and compare it with the Lab 4.1 file.
- Each line carries a visible prefix and salt.
- Capture the full file with your VM name visible.

### Video Script
Checkpoint one is the hash file. Download it into your working folder in your Kali V M and display it. Compare it with what you saw in Lab 4.1, because the format is dramatically different. On a Linux system, password hashes live in the shadow file, and the manual page is blunt that regular users must not be able to read it if password security is to be maintained. That is why an attacker who gets a copy of it has real leverage. In this file each line has a prefix identifying the algorithm, then a salt, then the hash itself, so it describes itself, and there is no more raw string of hexadecimal characters. Capture the whole file with your V M name visible.

### Key Terms
- Shadow file: the Linux file that stores account password hashes.
- Prefix: the marker at the start of a hash that names its algorithm.

### Think About This
1. Why must regular users not be able to read the shadow file?
2. What does a self-describing hash tell an attacker?

**Source:** https://man7.org/linux/man-pages/man5/shadow.5.html

---

## Slide 4: Read One Entry

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 4.2"
- `title`: "Read One Entry"
- `subhead`: "Three parts in every hash"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "The algorithm, the salt and the hash."
- `lead`: "Isolate a single line and label its three components."
- (bullets below)

### Bullets
- Show just the first line of the file.
- The prefix identifies SHA 512.
- The salt sits between the second and third dollar signs.
- Label all three parts in your capture.

### Video Script
Next, isolate one entry so you can break its format apart without clutter. There are three components to find. The prefix at the front is the algorithm identifier, and for these hashes it marks SHA five twelve. After it comes the salt, the random characters the system added to this user's password, which sits between the second and third dollar signs. Then comes the hash itself. According to the Linux manual page, that scheme is acceptable for new hashes, with a salt of up to sixteen characters. Annotate your capture to label the three parts, and keep your V M name visible. The pitfalls on the sheet: the hash is the second field after the username, and you should say explicitly how this differs from N T L M, which has no salt and no prefix.

### Key Terms
- Salt: random data added to each password before hashing.
- SHA five twelve: a hash algorithm that produces a five hundred twelve bit result.

### Think About This
1. Why can the salt be stored in plain sight?
2. What would two users with the same password have in common here?

**Source:** https://manpages.debian.org/bookworm/libcrypt-dev/crypt.5.en.html

---

## Slide 5: Why Salting Matters

**Layout:** concept
**Image:** NEW: lab42-05-salt-crystals.png (see M4-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 4.2"
- `title`: "Why Salting Matters"
- `subhead`: "Every hash is unique"
- `section_kicker`: "CONCEPT"
- `card_heading`: "A unique salt means each hash must be cracked separately."
- `lead`: "The same password produces a different hash for every user."
- (bullets below)

### Bullets
- A unique salt defeats precomputed lookup tables.
- Identical passwords no longer produce matching hashes.
- The attacker must work on each hash individually.
- Salting slows the attack but does not stop it.

### Video Script
Here is the concept behind this lab. A unique salt added to every password protects against precomputed lookup tables, the so called rainbow tables, and because each salt is different, identical passwords produce different hashes. An attacker has to crack each hash individually, instead of checking one guess against every account at once the way you could in Lab 4.1. As the picture shows, every hash is its own crystal. But be careful with the lesson. Salting makes the work slower, not impossible. A weak password is still a weak password, and a good wordlist still finds it. The protection buys time, and what you do with that time is the defender's job.

### Key Terms
- Rainbow table: a precomputed table of hashes used to look up passwords.
- Per-user salt: a different random value for every account.

### Think About This
1. Why does a different salt per user make the attacker's job harder?
2. Does a salt help if the password is in the wordlist?

**Source:** https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

---

## Slide 6: John the Ripper

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 4.2"
- `title`: "John the Ripper"
- `subhead`: "Auto-detects the format"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "No format option this time."
- `lead`: "The prefix tells John which algorithm to use, so you only point it at the file and the wordlist."
- (bullets below)

### Bullets
- Run John against the file with the same wordlist as Lab 4.1.
- Capture the load message showing the salt count.
- Capture a status line showing the speed.
- Display what cracked, and capture it.

### Video Script
Checkpoint two is John the Ripper again, with the same wordlist as before. This time John works out the algorithm on its own, because the prefix identifies it, so do not add the format option from Lab 4.1. That is a pitfall, because adding it incorrectly can cause errors. First capture the load message at the start. It shows how many hashes loaded and how many different salts, which proves the detection worked. Then capture a status line while John runs, with the speed visible, and write that number down, because you need it in checkpoint four. Finally display the cracked passwords and capture them. Do not wait hours for the rest. If nothing cracks quickly, check the file path and that the wordlist is extracted, and run it again. You are not expected to crack every password. Keep your V M name visible in each capture.

### Key Terms
- Auto-detection: the tool identifying the algorithm from the hash itself.
- Status line: John's live report of progress and speed.

### Think About This
1. Why does the prefix make the format option unnecessary?
2. Why record the speed while it runs?

**Source:** https://www.openwall.com/john/

---

## Slide 7: Hashcat

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 4.2"
- `title`: "Hashcat"
- `subhead`: "Full lines, no extraction"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "A different mode, and a different input than Lab 4.1."
- `lead`: "Hashcat takes the whole shadow-format line if you tell it a username is present."
- (bullets below)

### Bullets
- Choose the SHA 512 hash mode, not the N T L M one.
- Tell Hashcat the file includes usernames.
- Use the C P U fallback in a virtual machine.
- Capture the manual pages, the speed and the results.

### Video Script
Checkpoint three is Hashcat. Two things change from Lab 4.1. First, the hash mode is different, so use the one for SHA five twelve crypt, not the N T L M mode. Second, you do not extract anything. Hashcat accepts the full line as long as you tell it that a username is present. Skip that option and you get an error about token length. A virtual machine has no G P U, so use the C P U fallback as before. Capture Hashcat running with the speed line visible, then display the results and capture those. This checkpoint also has you open two manual pages: the one for the shadow file format, and the one listing the supported algorithm prefixes. If the second reports no manual entry, the sheet gives the one install step that fixes it. Keep your V M name visible.

### Key Terms
- Hash mode: the setting that tells Hashcat which algorithm to attack.
- Token length exception: Hashcat's error when a line does not match the expected format.

### Think About This
1. Why does Hashcat need to be told about the username field?
2. Why check the manual page for the supported prefixes?

**Source:** https://hashcat.net/wiki/doku.php?id=example_hashes

---

## Slide 8: Expect Slower Results

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 4.2"
- `title`: "Expect Slower Results"
- `subhead`: "Slow is the design"
- `section_kicker`: "CONCEPT"
- `card_heading`: "A slow hash is a defense."
- `lead`: "This is the algorithm working as intended, not a problem with your setup."
- (bullets below)

### Bullets
- Expect thousands of guesses per second, not millions.
- Adding a G P U helps far less here than against N T L M.
- Fast hashes suit speed; password storage needs slow ones.
- Record both speeds for your comparison.

### Video Script
Your first reaction to these speeds may be that something is broken. It is not. The sheet is clear that where Lab 4.1 showed millions or billions of guesses per second, you should expect only thousands here. This algorithm is deliberately slow, and it repeats its work many times. The Linux manual page even says the default repeat count is too low for modern hardware, which tells you how seriously designers take the arms race. The general rule from the password storage guidance is that fast algorithms are not suitable for storing passwords, because they let attackers guess quickly. A slow hash is a defense, and it is the one reason the same wordlist behaves so differently. Write down both speeds, from John and from Hashcat. You need all four speeds, two tools against two formats, in checkpoint four.

### Key Terms
- Work factor: how much computation each guess costs.
- Rounds: how many times the hash is repeated.

### Think About This
1. Why would a designer want a hash to be slow?
2. Why does a G P U help less against a slow, repeated hash?

**Source:** https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

---

## Slide 9: Results and Platform Comparison

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 4.2"
- `title`: "Results and Comparison"
- `subhead`: "Two tables for your packet"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Accounts tell the client what; speeds tell them why."
- `lead`: "Build an account table and a speed comparison, then analyze both."
- (bullets below)

### Bullets
- List all eight accounts, cracked or not.
- Mark each as individual, shared or service.
- Record the four speeds across both tools and both labs.
- Explain what the shared and service accounts risk.

### Video Script
Checkpoint four is analysis. You build two tables. The first lists all eight accounts: the username, the cracked password or the words not cracked, and the account type. Individual accounts belong to one person, shared accounts are used by several, and service accounts belong to an application, not a human. Every cell gets filled, and a password that did not crack is still a finding. The second table is the speed comparison: both tools, both labs, four numbers. If you did not record the Lab 4.1 speeds, go back to those captures now, not during the Engagement Packet. Then think about what the types mean. A shared account cannot be traced to one person, and service accounts often carry elevated privileges and are rarely rotated. Those distinctions drive your recommendations. Capture your finished account table, with your V M name visible.

### Key Terms
- Shared account: one credential used by several people.
- Service account: a non-human account used by an application or process.

### Think About This
1. Why is a shared account an audit finding by itself?
2. Why do you need the Lab 4.1 speeds now?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_2_Linux_Password_Cracking.html

---

## Slide 10: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 4.2"
- `title`: "Required Screenshots"
- `subhead`: "VM name visible in every capture"
- `columns`: "File | What it shows"

### Rows
1. `11-alamo-hash-format.png` | the hash file with prefix and salt visible
2. `12-sha512-format-closeup.png` | one entry, three parts labeled
3. `13-john-linux-autodetect.png` | John's load message with the salt count
4. `14-john-linux-attack.png` | John running, speed visible
5. `15-john-linux-results.png` | John's cracked passwords
6. `16-man-shadow-format.png` | the shadow format manual page
7. `17-man-crypt-algorithms.png` | the supported algorithm prefixes
8. `18-hashcat-linux-attack.png` | Hashcat running, speed visible
9. `19-hashcat-linux-results.png` | Hashcat's cracked hashes
10. `20-alamo-results-table.png` | your eight-account results table

### Video Script
Here is the evidence list for Lab 4.2. Ten captures, numbered eleven through twenty, because the numbering continues from Lab 4.1 inside Module four. Name each one exactly as shown and save them in the same Module four screenshots folder as your first ten. Your V M name must be visible in each capture. The two attack captures need the speed line showing, and the last one needs all eight accounts in the table. Save as you go, because all twenty feed your Module four Engagement Packet.

### Key Terms
- None.

### Think About This
1. Which capture would you most likely forget to take?
2. Where will you save them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_2_Linux_Password_Cracking.html

---

## Slide 11: Submitting Lab 4.2

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "lab 4.2"
- `title`: "Submitting Lab 4.2"
- `subhead`: "Check the captures, then take the quiz"

### Callouts
1. `CAPTURES` | Check every capture | Your VM name is visible in all ten, and the speed shows in both attack captures.
2. `EVIDENCE` | Keep all twenty | Save these ten with your Lab 4.1 captures in your Module 4 screenshots folder.
3. `QUIZ` | Keep your VM running | The Lab 4.2 Quiz in Canvas asks about your own results.

### Video Script
Three things before you finish. First, check each capture: your V M name is visible in all ten, and the speed shows in both attack captures. Second, keep all twenty together in your Module four screenshots folder, because they go into your Engagement Packet. Third, take the quiz in Canvas, and keep your V M running while you do, because the quiz asks about the specific outputs from your own cracking session.

### Key Terms
- None.

### Think About This
1. Which capture would you re-check first?
2. What will you need from your V M during the quiz?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_2_Linux_Password_Cracking.html

---

## Slide 12: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 4.2"
- `title`: "What's Next"
- `subhead`: "EP 4 combines both platforms"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you write the client report."
- `philo_body`: "Engagement Packet 4 combines your Windows and Linux findings into one password security assessment."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-4-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Engagement Packet four, the password security assessment. You combine your Windows and Linux findings into one client deliverable, explain why the same wordlist behaved so differently on the two platforms, and recommend fixes for both environments. Algorithm choice buys the defender time, but password policy and account hygiene decide what that time is worth. The module four help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What will you recommend first for shared accounts?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab4_2_Linux_Password_Cracking.html
