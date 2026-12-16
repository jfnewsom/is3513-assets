# M2-L1 Slide Guide: Lab 2.1 Cryptographic Foundations

**Deck ID:** M2-L1
**Title:** Module 2 • Lab 2.1: Cryptographic Foundations
**Source structure:** DRAFT outline, 10 slides, built from the lab JSON's four checkpoints and shaped to the art plan in `M2-L1_L2_L3_image_prompts.md` (generated art on slides 2 and 5, real screenshots on every step slide). Needs John's review.
**Source content:** pages/labs/json/lab2_1_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 7 minutes narrated (the lab's own time guide is 2 to 3 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `lab 2.1`. Professor voice, no character or client named, no em-dashes. Commands are never read aloud and none appears on a slide: the assignment sheet owns them. Acronyms are spelled with spaces in the Video Script (SHA, A E S, R S A, M D five) so ElevenLabs reads the letters; on-slide text collapses them. The title slide's notes are only the opening line. Slide 8 uses the table layout. Sources live only in this guide, as a Source line under each slide. Nothing is printed on the slides and nothing goes in the speaker notes. Where an outside page backs the slide the Source is that page, otherwise it is this lab's own page on the course site. The five outside pages were opened and checked on 12-03, and each Source line backs only what that page says. The lab's claim that M D five and SHA one are deprecated is the lab's own, so those slides cite the lab page. SHA is the one exception to spelled acronyms: it is spoken as a word ("shah") and never spelled (John, 2026-12-03).

**Screenshot count.** Nine captures (01 to 09), per the lab JSON screenshot table: two for hashing, two for symmetric encryption, three for asymmetric encryption, two for signatures. Module 2 numbering restarts at 01. All nine figures are filed under Screenshots/Lab 2.1.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 2 • Lab 2.1: Cryptographic Foundations"

### Video Script
Welcome to Lab 2.1. In this lab you will work through the four basic operations of cryptography, hashing, symmetric encryption, asymmetric encryption and digital signatures, and learn what each one proves.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_1_Cryptographic_Foundations.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab21-02-crypto-workbench.png (see M2-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 2.1"
- `title`: "What This Deck Covers"
- `subhead`: "Four operations, one toolbox"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Each operation answers a different question."
- `lead`: "Has it changed? Who can read it? How do we share keys? Who signed it?"
- (bullets below)

### Bullets
- Hash a file and see why one changed character matters.
- Encrypt and decrypt with a single shared key.
- Use a keypair to encrypt, then to sign.
- Capture nine screenshots as evidence.

### Video Script
This lab is the foundation for everything cryptographic in the course. You will do four things by hand, and each one answers a different question. Hashing answers whether data has changed. Symmetric encryption answers who can read it, when everyone shares one key. Asymmetric encryption answers how you share a secret with someone you have never met. And digital signatures answer who vouched for a document. Real systems combine all four, so seeing each one alone first makes the combinations make sense later. The lab's own time guide runs two to three hours. Take a screenshot at every checkpoint, because auditors do not care what you did. They care what you can prove you did.

### Key Terms
- Cryptography: protecting information using mathematics.
- Integrity: assurance that data has not been changed.

### Think About This
1. Which of the four questions matters most for a patient record?
2. Why practice each operation alone before combining them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_1_Cryptographic_Foundations.html

---

## Slide 3: Hashing: SHA two fifty six

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-sha256-hash.png and fig-02-hash-comparison.png side by side

### Card content
- `kicker`: "lab 2.1"
- `title`: "Hashing: SHA-256"
- `subhead`: "A fingerprint for data"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "A hash shows whether data has changed."
- `lead`: "A hash is a fixed-length fingerprint of a file. The same input always gives the same fingerprint."
- (bullets below)

### Bullets
- Hash a small file and record the fingerprint.
- Change one character and hash it again.
- Compare the two results side by side.
- Two screenshots come out of this checkpoint.

### Video Script
Checkpoint one is hashing. A hash function reads a file of any size and produces a short fingerprint of fixed length. The same file always gives the same fingerprint, so if the fingerprint changes, the file changed. You will hash a small file, change a single character, and hash it again. Look closely at the two results. They are not slightly different. They are completely different, and that is called the avalanche effect. It is why a hash can catch even the tiniest tampering. Two pitfalls to avoid. A hash is not encryption: it is one way, and you cannot reverse it to get the original data back. And the older algorithms, M D five and SHA one, are deprecated for security purposes, so always use SHA two fifty six or stronger. Type each command exactly as it appears in the assignment sheet, or copy and paste it.

### Key Terms
- Hash: a fixed-length fingerprint computed from data.
- Avalanche effect: a tiny change in input producing a completely different hash.

### Think About This
1. Why is a hash not a form of encryption?
2. What would a one-character change look like to someone checking a download?

**Source:** https://csrc.nist.gov/pubs/fips/180-4/upd1/final

---

## Slide 4: Symmetric Encryption: A E S two fifty six

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-03-symmetric-encrypt.png and fig-04-symmetric-decrypt.png side by side

### Card content
- `kicker`: "lab 2.1"
- `title`: "Symmetric Encryption: AES-256"
- `subhead`: "One key locks and unlocks"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "The same key locks it and unlocks it."
- `lead`: "AES-256 is the standard for protecting data at rest, including health records."
- (bullets below)

### Bullets
- Encrypt the file using a password.
- Look at the result as raw bytes: no readable text.
- Decrypt with the same settings and compare to the original.
- Two screenshots come out of this checkpoint.

### Video Script
Checkpoint two is symmetric encryption, using A E S with a two hundred fifty six bit key. Symmetric means one secret does both jobs: the same password that locks the file unlocks it. You will encrypt your file, then look at the result as raw bytes. You should see nothing readable, just what looks like random data. Then you will decrypt it and confirm that it matches the original. The pitfalls here are small but they cost people time. Forget the password and the data is gone. Use the same settings to decrypt that you used to encrypt, or the tool reports a bad decrypt error. The key stretching setting matters too: leave it out and the tool falls back to a weaker way of turning your password into a key. Notice also where the hard problem lives. The algorithm is strong, and the weak point is almost always how the key is handled.

### Key Terms
- Symmetric encryption: encryption where one shared secret both locks and unlocks.
- Key stretching: making a password harder to guess by slowing down each attempt.

### Think About This
1. What happens to protected data if the only copy of the key is lost?
2. Why do attackers go after keys instead of the algorithm?

**Source:** https://csrc.nist.gov/pubs/fips/197/final

---

## Slide 5: Two Keys, One Lock

**Layout:** concept
**Image:** NEW: lab21-05-two-keys-one-lock.png (see M2-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 2.1"
- `title`: "Two Keys, One Lock"
- `subhead`: "Why a matched pair solves sharing"
- `section_kicker`: "CONCEPT"
- `card_heading`: "A matched pair of keys solves the sharing problem."
- `lead`: "With one shared key, you must deliver the key safely before you can send anything secret."
- (bullets below)

### Bullets
- The public key can be given to anyone, and it locks data.
- The private key stays with you, and it unlocks that data.
- For signatures the roles swap: private signs, public verifies.
- Asymmetric is slow, so it protects small things like keys.

### Video Script
Before the next checkpoint, one idea. Symmetric encryption has a problem: to send someone a secret, you first have to get them the key, and you cannot send the key over the very channel you are trying to protect. Asymmetric encryption solves this with a matched pair of keys. You publish one, the public key, and keep the other, the private key, to yourself. Anyone can use your public key to lock something for you, but only your private key can open it. The two are mathematically related, yet you cannot work out the private key from the public one. This is slower than symmetric encryption, which is why real systems use it for small items, usually to protect a symmetric key, and use the faster method for the bulk of the data. Hold on to one more detail: for signatures the roles swap, and that is checkpoint four.

### Key Terms
- Public key: the half of a keypair you can share with anyone.
- Private key: the half you never share.

### Think About This
1. Why can you safely publish a public key?
2. Why is asymmetric encryption used for keys and not for whole files?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_1_Cryptographic_Foundations.html

---

## Slide 6: R S A: Asymmetric Encryption

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-05-rsa-keypair.png, fig-06-rsa-encrypt.png and fig-07-rsa-decrypt.png (confirm the three-up framing at build; fall back to two if unreadable)

### Card content
- `kicker`: "lab 2.1"
- `title`: "RSA: Asymmetric Encryption"
- `subhead`: "Lock with public, unlock with private"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Encrypt with the public key, decrypt with the private key."
- `lead`: "You generate the pair, then use each half for the job it was made for."
- (bullets below)

### Bullets
- Generate a 2048-bit keypair and extract the public half.
- Encrypt a short message with the public key.
- Decrypt it with the private key.
- Three screenshots come out of this checkpoint.

### Video Script
Checkpoint three puts the keypair to work. You will generate an R S A keypair, extract the public half, encrypt a short message with the public key, and decrypt it with the private key. Three screenshots come out of this one, one for each stage. Mixing up the halves is the most common mistake: for confidentiality you encrypt with the public key and decrypt with the private key. R S A can only handle small amounts of data directly, so a large file will not work, and that is by design. And the private key is the whole secret. Never share it, never commit it to a repository, and remember that every key you make in this lab is for training only. Do not reuse them anywhere real.

### Key Terms
- RSA: a widely used asymmetric algorithm built on a keypair.
- Key length: the size of the key in bits, which sets how hard it is to break.

### Think About This
1. What goes wrong if you encrypt with the private key and hand out the public key as a secret?
2. Where would a private key accidentally leak in a real project?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_1_Cryptographic_Foundations.html

---

## Slide 7: Digital Signatures

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-08-signature-create.png and fig-09-signature-verify.png side by side

### Card content
- `kicker`: "lab 2.1"
- `title`: "Digital Signatures"
- `subhead`: "Sign with private, verify with public"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "A signature shows who signed and that nothing changed."
- `lead`: "Signing uses the keypair in reverse: you sign with the private key and anyone verifies with the public one."
- (bullets below)

### Bullets
- Sign a document and keep the signature as its own file.
- Verify it with the public key.
- Look for the verified message: that is the proof.
- Two screenshots, and this is your last one.

### Video Script
Checkpoint four is digital signatures. You sign a document with your private key, which creates a separate signature file, then verify it with your public key. When verification succeeds, it proves three things at once: the document has not changed since it was signed, the signature came from the holder of that private key, and the signer cannot later deny it. That last property is called non-repudiation, and it is why a signed medication order is legally meaningful. Anything that changes the document, even one character, makes verification fail, which connects straight back to the hash you made in checkpoint one, because signing works on a hash of the document. Two screenshots here, and the second is the last of the lab. The pitfall to avoid is mixing up the roles: you sign with the private key and verify with the public key.

### Key Terms
- Digital signature: proof of who signed a document and that it is unchanged.
- Non-repudiation: the signer cannot credibly deny signing.

### Think About This
1. Why does editing a signed document break the signature?
2. Where would a signed document matter in your own work?

**Source:** https://csrc.nist.gov/pubs/fips/186-5/final

---

## Slide 8: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 2.1"
- `title`: "Required Screenshots"
- `subhead`: "Your hostname visible in every terminal one"
- `columns`: "File | What it shows"

### Rows
1. `01-hash-sha256.png` | SHA-256 hash generation
2. `02-hash-comparison.png` | avalanche effect demonstration
3. `03-symmetric-encrypt.png` | AES-256 encryption
4. `04-symmetric-decrypt.png` | AES-256 decryption
5. `05-rsa-keypair.png` | RSA keypair generation
6. `06-rsa-encrypt.png` | public key encryption
7. `07-rsa-decrypt.png` | private key decryption
8. `08-signature-create.png` | digital signature creation
9. `09-signature-verify.png` | signature verification

### Video Script
Here is the evidence list for Lab 2.1. Nine captures, numbered one through nine, named exactly as shown. Numbering starts over at one in each module, so these are the first nine of Module 2. Your hostname has to be visible in the terminal ones. Create a folder for them now, before the first checkpoint, and save each one as you go, because all of them go into your Module 2 Engagement Packet.

### Key Terms
- None.

### Think About This
1. Which capture is easiest to forget at the time?
2. Where will you save them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_1_Cryptographic_Foundations.html

---

## Slide 9: Submitting Lab 2.1

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "lab 2.1"
- `title`: "Submitting Lab 2.1"
- `subhead`: "Check the captures, then take the quiz"

### Callouts
1. `CAPTURES` | Check every screenshot | Your hostname is visible in the terminal ones, and each image is clear and readable.
2. `EVIDENCE` | Keep them together | Save all nine in your Module 2 screenshots folder. They go into your Engagement Packet.
3. `QUIZ` | Keep the VM running | Take the Lab 2.1 Quiz in Canvas. Questions ask about specific outputs you should have seen.

### Video Script
Three things to confirm before you finish. First, check each screenshot: your hostname is visible in the terminal ones, and every image is clear enough to read. Second, keep all nine together in your Module 2 screenshots folder, because they go into your Engagement Packet. Third, take the quiz in Canvas, and keep your virtual machine running while you do, because the questions ask about specific outputs you should have seen.

### Key Terms
- None.

### Think About This
1. Which capture would you re-check first?
2. How will you know you have all nine?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_1_Cryptographic_Foundations.html

---

## Slide 10: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 2.1"
- `title`: "What's Next"
- `subhead`: "Lab 2.2 builds on these keys"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you use keys to prove who you are."
- `philo_body`: "Lab 2.2 covers SSH keypairs, key file permissions and multi-factor authentication."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-2-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Lab 2.2, where you build on the asymmetric cryptography from this lab. You will generate keypairs for remote logins, set the permissions that protect the private half, and add multi-factor authentication. The module two help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What from this lab will you review before Lab 2.2?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab2_1_Cryptographic_Foundations.html
