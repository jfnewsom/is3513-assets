# M2-L2 Slide Guide: Lab 2.2 Authentication Systems

**Deck ID:** M2-L2
**Title:** Module 2 • Lab 2.2: Authentication Systems
**Source structure:** DRAFT outline, 10 slides, built from the lab JSON's four checkpoints and the art plan in `M2-L1_L2_L3_image_prompts.md` (generated art on slides 2 and 4, real screenshots on every step slide). Same shape as the Lab 2.1 deck. The permissions concept art is slide 4 here, so the concept slide sits right before the break and fix checkpoint it sets up. Needs John's review.
**Source content:** pages/labs/json/lab2_2_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 7 minutes narrated (the lab's own time guide is 2 to 3 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `lab 2.2`. Professor voice, no character or client named, no em-dashes. Commands, passphrases and file contents are never read aloud and none appears on a slide: the assignment sheet owns them. Acronyms are spelled with spaces in the Video Script (S S H, R S A, M F A) so ElevenLabs reads the letters; on-slide text collapses them. ED25519 is spoken as "E D two five five one nine" and the tool names ssh-keygen and sshd should be checked in the pronunciation test, because neither is in `pronunciation.json` yet. The title slide's notes are only the opening line. Slide 8 uses the table layout. Sources live only in this guide, as a Source line under each slide. Nothing is printed on the slides and nothing goes in the speaker notes. Where an outside page backs the slide the Source is that page, otherwise it is this lab's own page on the course site. The four outside pages were opened and checked on 12-03, and each Source line backs only what that page says. Claims that come only from the lab (comparable security of the two key types, the roughly 750 and 100 byte sizes, and the 600, 644 and 700 modes) cite the lab page.

**Screenshot count.** Eight captures (10 to 17), per the lab JSON screenshot table: two for key generation, two for permissions, three for SSH setup and login, one for the MFA login. Numbering continues from Lab 2.1, which used 01 to 09.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 2 • Lab 2.2: Authentication Systems"

### Video Script
Welcome to Lab 2.2. In this lab you will build the key based login that real servers use, find out why file permissions decide whether that login is safe, and then add a second factor.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_2_Authentication_Systems.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab22-02-key-gate.png (see M2-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 2.2"
- `title`: "What This Deck Covers"
- `subhead`: "Keys, permissions, two factors"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Prove who you are without a password."
- `lead`: "Key based login is the industry standard for remote access, and every layer of it can be misconfigured."
- (bullets below)

### Bullets
- Generate two kinds of SSH keypair and compare them.
- Break and fix the permissions that protect a private key.
- Set up key based login and a connection shortcut.
- Require a key and a password together.

### Video Script
Lab 2.1 gave you keypairs for encryption and signing. This lab uses the same idea for something you will do constantly in this field: logging in to a remote machine. You will generate S S H keys, and you will see why the permissions on the private half matter so much that the software refuses to use a key that is too exposed. You will set up key based login to your own machine and a shortcut for connecting. Then you will turn on a second factor, so that a stolen key alone is not enough. The lab's own time guide runs two to three hours. Each of these layers is simple, and every one of them can be misconfigured, which is exactly what attackers look for.

### Key Terms
- Authentication: proving you are who you claim to be.
- SSH: a protocol for secure remote login.

### Think About This
1. Why is a key harder to guess than a password?
2. Which layer of key based login would an attacker check first?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_2_Authentication_Systems.html

---

## Slide 3: SSH Key Generation

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-keygen-rsa.png and fig-02-keygen-ed25519.png, stacked

### Card content
- `kicker`: "lab 2.2"
- `title`: "SSH Key Generation"
- `subhead`: "Two key types, one job"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "A keypair replaces the password."
- `lead`: "The private key stays on your machine. The public key goes on any server you want to reach."
- (bullets below)

### Bullets
- Generate a 4096-bit RSA keypair with a passphrase.
- Generate an ED25519 keypair and compare the two public keys.
- The smaller ED25519 key offers comparable security.
- Two screenshots come out of this checkpoint.

### Video Script
Checkpoint one is generating keys. You will make two keypairs. The first uses R S A, which you met in Lab 2.1, with a four thousand ninety six bit key. The second uses E D two five five one nine, a newer algorithm. Put a passphrase on both. An empty passphrase leaves the key unprotected if someone steals it. When you compare the two public keys, notice the size difference. The newer one is roughly a seventh the size, yet the lab describes the security as comparable, which is why most professionals now recommend it for new systems. You will still meet R S A on older systems, and some of them cannot use the newer type, so know your target. Also check for existing keys before you generate new ones, so you do not overwrite something you need. Type each command exactly as it appears in the assignment sheet, or copy and paste it.

### Key Terms
- Passphrase: a secret that encrypts your private key file.
- ED25519: a modern key type with small keys and fast operations.

### Think About This
1. What happens to an unprotected private key if your laptop is stolen?
2. Why might you still need an R S A key?

**Source:** https://man.openbsd.org/ssh-keygen

---

## Slide 4: Open Vault, Locked Vault

**Layout:** concept
**Image:** NEW: lab22-05-open-vs-locked-key.png (see M2-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 2.2"
- `title`: "Open Vault, Locked Vault"
- `subhead`: "Permissions guard the private key"
- `section_kicker`: "CONCEPT"
- `card_heading`: "A private key is only as safe as its permissions."
- `lead`: "Every file has an owner, a group and everyone else, and each gets its own read, write and execute rights."
- (bullets below)

### Bullets
- Private keys belong to the owner alone, mode 600.
- Public keys can be readable by others, mode 644.
- The .ssh folder itself should be 700.
- SSH refuses a private key that others can access.

### Video Script
Before the checkpoint, the idea behind it. On a Linux system every file has three sets of permissions, one for the owner, one for the group, and one for everyone else, and each set grants read, write or execute. Those combine into the short numbers you will see. A private key should be six hundred: the owner can read and write, and nobody else can do anything. A public key can be six forty four, because it is meant to be shared. The folder that holds your keys should be seven hundred. This is not just good practice. The S S H client refuses to use a private key that others can access, and attackers look for exactly that mistake, a private key that any process on the machine can read. The picture shows the idea: same key, same people walking up, and the only difference is the lock.

### Key Terms
- Permissions: the read, write and execute rights on a file.
- Least privilege: giving access only to what is needed.

### Think About This
1. Why must a private key be unreadable to other accounts on the same machine?
2. What is the cost of leaving it open for just a minute?

**Source:** https://man.openbsd.org/ssh#FILES

---

## Slide 5: Key Permissions: Break and Fix

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-03-permission-open.png and fig-04-permission-fixed.png, stacked

### Card content
- `kicker`: "lab 2.2"
- `title`: "Key Permissions: Break and Fix"
- `subhead`: "See the risk, then remove it"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Three digits are the difference."
- `lead`: "You expose a copy of a key on purpose, prove another account can read it, then lock it again."
- (bullets below)

### Bullets
- Check the permissions on your own keys first.
- Make a copy readable by everyone and read it as another user.
- Restore owner-only access and confirm it is denied.
- Delete the copy. Two screenshots come out of this.

### Video Script
Checkpoint two is the break and fix cycle. First you check the permissions on the keys you just made. Then, on a copy only, you make the file readable by everyone and read it as a different, unprivileged account. Seeing the whole private key print out for an account that has no business reading it is the point of the exercise. Then you change three digits, read it as that account again, and the answer is permission denied. Same command, same user, same file. That is least privilege at work. Two cautions. Do this only on the copy, and delete the copy when you finish, because a key left in a shared folder is a real finding even in a lab. And check that your original keys still show the correct modes, because the demonstration should never touch them.

### Key Terms
- Unprivileged account: an account with no special access to other users' files.
- Defense in depth: protecting with more than one layer.

### Think About This
1. Why do shared folders matter so much for leaked keys?
2. Which two layers should you set correctly, the folder or the file?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_2_Authentication_Systems.html

---

## Slide 6: SSH Configuration

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-05-authorized-keys.png, fig-06-ssh-keyauth.png and fig-07-ssh-config.png, stacked (fig-06a-ssh-service-status.png is filed but not used)

### Card content
- `kicker`: "lab 2.2"
- `title`: "SSH Configuration"
- `subhead`: "Who may log in, and how"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "The authorized keys file is the access list."
- `lead`: "Every public key listed there can log in as that user, so it deserves the same care as a password file."
- (bullets below)

### Bullets
- Add your public key to the authorized keys file.
- Log in to your own machine with the key alone.
- Write a config file so a short alias replaces the long command.
- Three screenshots come out of this checkpoint.

### Video Script
Checkpoint three sets up the login itself. The authorized keys file is an access control list: any public key in it can authenticate as that user. You will add your public key, lock down the permissions on the folder and file, and then log in to your own machine using only the key. The passphrase you type unlocks the key file on your machine. It is not an account password, and you should never be asked for one. Then you will write a config file with a short alias, so one word replaces a long command. One heads up. The target container from Engagement Packet one holds the same network port your S S H server needs, so stop it first, or you will connect to the wrong thing. The pitfalls are all small: add the public file and never the private key, keep each key on one line, put each setting on its own line, and make sure the username in the config matches your own account exactly. When a login fails, those are the first four things to check.

### Key Terms
- Authorized keys: the list of public keys allowed to log in as a user.
- Alias: a short name that stands in for a longer connection command.

### Think About This
1. Why must the public key be on one line?
2. What would a stray key in the authorized keys file mean for a defender?

**Source:** https://man.openbsd.org/ssh#FILES

---

## Slide 7: Multi-Factor Authentication

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-08-mfa-login.png (one capture)

### Card content
- `kicker`: "lab 2.2"
- `title`: "Multi-Factor Authentication"
- `subhead`: "Two different kinds of proof"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "A stolen key alone is no longer enough."
- `lead`: "The server now needs something you have, the key, and something you know, the password."
- (bullets below)

### Bullets
- Check which methods the server accepts today.
- Require the key and the password together.
- Log in and see both prompts, one after the other.
- Then revert, so later labs are not affected.

### Video Script
Checkpoint four is multi-factor authentication. Right now your server accepts the key by itself, and that is single factor. You will change the server so it requires both the key and your account password. The syntax is the trap. A comma between the two methods means both are required. A space means either one is enough, which looks similar and is not multi-factor at all. Restart the service, because the change does nothing until you do. Then log in and watch for two prompts in order: first the passphrase that unlocks your key locally, then the account password the server checks. Those are two different secrets, and two different kinds of factor: something you have and something you know. One screenshot comes out of this one, and it is the last of the lab. Then revert the change. If you leave it on, later labs fail in confusing ways.

### Key Terms
- Authentication factor: a category of proof, such as something you know, have or are.
- Multi-factor authentication: requiring proof from more than one category.

### Think About This
1. Why is a passphrase on the key not the same as a second factor?
2. Why does a comma versus a space change the whole policy?

**Source:** https://man.openbsd.org/sshd_config

---

## Slide 8: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 2.2"
- `title`: "Required Screenshots"
- `subhead`: "Your hostname visible in every terminal one"
- `columns`: "File | What it shows"

### Rows
1. `10-keygen-rsa.png` | RSA key generation
2. `11-keygen-ed25519.png` | ED25519 generation and size comparison
3. `12-permission-error.png` | another account reading the private key
4. `13-permission-fixed.png` | permission denied after the fix
5. `14-authorized-keys.png` | authorized keys setup
6. `15-ssh-keyauth.png` | successful key based login
7. `16-ssh-config.png` | config file and alias login
8. `17-mfa-login.png` | MFA login showing both prompts

### Video Script
Here is the evidence list for Lab 2.2. Eight captures, numbered ten through seventeen, named exactly as shown. The numbering continues from Lab 2.1, so your Module 2 folder should now hold one through seventeen. Your hostname has to be visible in the terminal ones. Add these to the same screenshots folder you started in Lab 2.1, and save each one as you go, because all of them go into your Module 2 Engagement Packet.

### Key Terms
- None.

### Think About This
1. Which capture is easiest to forget at the time?
2. Is your Lab 2.1 folder already in place?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_2_Authentication_Systems.html

---

## Slide 9: Submitting Lab 2.2

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "lab 2.2"
- `title`: "Submitting Lab 2.2"
- `subhead`: "Check the captures, then take the quiz"

### Callouts
1. `CAPTURES` | Check every screenshot | Your hostname is visible in the terminal ones, and each image is clear and readable.
2. `EVIDENCE` | Keep them together | Add all eight to your Module 2 screenshots folder, beside the Lab 2.1 captures.
3. `QUIZ` | Keep the VM running | Take the Lab 2.2 Quiz in Canvas. Questions ask about specific outputs you should have seen.

### Video Script
Three things to confirm before you finish. First, check each screenshot: your hostname is visible in the terminal ones, and every image is clear enough to read. Second, add all eight to the Module 2 screenshots folder, next to your Lab 2.1 captures, because they go into your Engagement Packet. Third, take the quiz in Canvas, and keep your virtual machine running while you do, because the questions ask about specific outputs you should have seen. Before you close up, make sure you reverted the multi-factor change, so your server is back to key only login.

### Key Terms
- None.

### Think About This
1. Which capture would you re-check first?
2. How will you know the MFA change is reverted?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_2_Authentication_Systems.html

---

## Slide 10: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 2.2"
- `title`: "What's Next"
- `subhead`: "EP 2 puts both labs to work"
- `philo_kicker`: "PRACTICE, THEN APPLY"
- `philo_heading`: "Next is a real client engagement."
- `philo_body`: "You will log in remotely with the skills from this lab and fix a certificate with the skills from Lab 2.1."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-2-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Engagement Packet two. You will use the key based login from this lab to reach a client server, diagnose an expired certificate using what you learned in Lab 2.1, and fix it. Then you will compile all three Module 2 assignments into one packet. The module two help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What from these two labs will you review before the engagement?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_2_Authentication_Systems.html
