# M2-CH06 Slide Guide: Applied Cryptography

**Deck ID:** M2-CH06
**Title:** Module 2 • Chapter 6: Applied Cryptography
**Source structure:** Approved outline v2 (24 slides, one video)
**Source content:** John's 2022 CH06 deck (topics only); Lab 2.1 (Cryptographic Foundations: hash functions, symmetric encryption, asymmetric encryption, digital signatures, algorithm deprecation)
**Target length:** about 16 to 18 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch06`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script (A E S, T L S) so ElevenLabs reads the letters; the build collapses them on the slide. Text limits at the larger slide size: heading about 48 characters, lead one or two lines, each bullet one line. Slide 4 reuses lab-2-1; slides 9, 17 and 18 are two-column and carry no image. SHA is the one exception to spelled acronyms: it is spoken as a word ("shah") and never spelled (John, 2026-12-03).

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 2 • Chapter 6: Applied Cryptography"

### Video Script
Welcome to chapter six. Cryptography is one of the few places in security where the math really does protect you, as long as you use it correctly. Most real failures are not broken math. They are a weak algorithm left switched on, a key kept in the wrong place, or a protocol quietly talked down to something old. This chapter is about using cryptography correctly, and about how it gets attacked when it is not.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: ch06-02-roadmap

### Card content
- `kicker`: "ch06"
- `title`: "What This Deck Covers"
- `subhead`: "Use it correctly, then see how it breaks"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Three jobs: use it, apply it, defend it."
- `lead`: "Knowing the algorithms is the easy part. Using them correctly is the skill."

### Bullets
- The elements of using cryptography correctly.
- Cipher suites and where cryptography shows up.
- Secure protocols that replace plaintext ones.
- How cryptography gets attacked.

### Video Script
Here is the map for this deck. First, what correct use looks like: which goal each tool serves, how keys are handled, and why proven technology beats clever invention. Second, where cryptography actually shows up: cipher suites, the protocols that protect data in motion, and tools for email and files. Third, how it gets attacked, because every control in this chapter has a known way to fail. You already started this in the lab, where you hash, encrypt and sign real files. This deck gives you the reasons behind each of those steps.

### Key Terms
- Cipher suite: an arranged group of algorithms used together.

### Think About This
1. Which piece of cryptography do you use every day without noticing?
2. Where might correct use matter more than the strength of the algorithm?

**Source:** https://csrc.nist.gov/pubs/sp/800/175/b/r1/final

---

## Slide 3: The Five Security Goals

**Layout:** concept
**Image:** NEW: ch06-03-five-goals

### Card content
- `kicker`: "ch06"
- `title`: "The Five Security Goals"
- `subhead`: "What cryptography is for"
- `section_kicker`: "GOALS"
- `card_heading`: "Encryption serves four goals, not all five."
- `lead`: "Name the goal first. The goal tells you which tool to reach for."

### Bullets
- Confidentiality: only the right people can read it.
- Integrity: it was not changed along the way.
- Authentication and nonrepudiation: who, no denial.
- Availability is the one encryption does not provide.

### Video Script
Five goals sit behind almost every security decision. Confidentiality means only the right people can read the data. Integrity means it was not altered. Authentication means matching a user to an account through credentials that were shared earlier. Nonrepudiation means a sender cannot later deny sending. And availability means the data is there when you need it. Cryptography helps with the first four. It does nothing to keep a server running, and encrypting a file the owner can no longer unlock actually hurts availability. So before you choose a tool, say which goal you are serving.

### Key Terms
- Nonrepudiation: the sender cannot later deny having sent the message.
- Integrity: assurance that data was not altered.

### Think About This
1. Which of the five goals matters most for a hospital record, and why?
2. Can encryption ever make availability worse? Give an example.

**Source:** https://csrc.nist.gov/pubs/sp/800/175/b/r1/final

---

## Slide 4: Confidentiality: Pick the Right Cipher

**Layout:** concept
**Image:** REUSE lab-2-1

### Card content
- `kicker`: "ch06"
- `title`: "Confidentiality: Pick the Right Cipher"
- `subhead`: "Two families, two jobs"
- `section_kicker`: "CONFIDENTIALITY"
- `card_heading`: "Symmetric moves the data. Asymmetric moves keys."
- `lead`: "Encryption excels at confidentiality, but the two families do different work."

### Bullets
- Symmetric: fast, and the choice for bulk data.
- Asymmetric: bigger and slower, best on small things.
- Key exchange is the classic job for asymmetric.
- Secrecy rests on algorithm strength and key length.

### Video Script
Encryption is the best tool we have for confidentiality, and there are two families. Symmetric encryption uses one shared key. It is fast and the output stays small, so it is what you use for bulk data, which is why you will encrypt a real file in the lab with A E S. Asymmetric encryption uses a keypair. It is slower and its output grows, so it is best on small things, like protecting the key that the symmetric cipher will use. Real systems combine them. In both cases, secrecy rests on two things: the strength of the algorithm and the length of the key.

### Key Terms
- Symmetric encryption: one shared key encrypts and decrypts.
- Asymmetric encryption: a public key and a private key as a pair.

### Think About This
1. Why not encrypt everything with the asymmetric method?
2. What does a longer key buy you, and what does it cost?

**Source:** https://csrc.nist.gov/pubs/fips/197/final

---

## Slide 5: Integrity: Hashing

**Layout:** concept
**Image:** NEW: ch06-05-hashing

### Card content
- `kicker`: "ch06"
- `title`: "Integrity: Hashing"
- `subhead`: "A fingerprint for data"
- `section_kicker`: "INTEGRITY"
- `card_heading`: "A hash is a fingerprint of a message."
- `lead`: "If the message changes, its fingerprint changes. That is how tampering shows up."

### Bullets
- A hash function turns any input into a digest.
- The same input always gives the same digest.
- Anyone can recompute it to check the message.
- Hashing is not encryption. There is no key.

### Video Script
Integrity is about answering one question: is this the same thing that was sent? A hash function does that. You feed in a message of any size and get back a fixed-size digest. The same input always gives the same digest, so anyone can recompute it and compare. If the two digests differ, something changed. That is why hashing matters so much for contracts, downloads and logs. And do not confuse it with encryption. Nothing is hidden and there is no key to unlock; a hash only fingerprints. In the lab you will compare digests and see for yourself how little it takes to make them differ.

### Key Terms
- Hash function: turns input of any size into a fixed-size digest.
- Message digest: the output of a hash function.

### Think About This
1. Why can you use a hash to check a download but not to hide a secret?
2. Where in your own computing might digests be checked for you?

**Source:** https://csrc.nist.gov/pubs/fips/180-4/upd1/final

---

## Slide 6: What Good Hashes Look Like

**Layout:** concept
**Image:** NEW: ch06-06-avalanche

### Card content
- `kicker`: "ch06"
- `title`: "What Good Hashes Look Like"
- `subhead`: "Small change in, big change out"
- `section_kicker`: "INTEGRITY"
- `card_heading`: "A good hash changes completely when input changes."
- `lead`: "One character in, a wildly different digest out. This is the avalanche effect."

### Bullets
- Avalanche: one character changes the digest.
- One way: you cannot work back to the input.
- Collision resistant: no two inputs should match.
- MD5 and SHA-1 are retired. Use SHA-256 or stronger.

### Video Script
You will see this in the lab: change a single character and the digest looks completely different. That is the avalanche effect, and it is what makes tampering obvious. Two more properties matter. A hash should be one way, so you cannot work backward from the digest to the message. And it should resist collisions, meaning it should be impractical to find two different inputs with the same digest. Older hashes, M D five and SHA one, have fallen short on collisions, so they are deprecated for security purposes. The lab says it plainly: use SHA two fifty six or stronger.

### Key Terms
- Avalanche effect: a tiny change in input produces a very different digest.
- Collision: two different inputs that produce the same digest.
- Deprecated: still exists, but no longer trusted for security.

### Think About This
1. What would an attacker gain if two files could share one digest?
2. Why does a retired algorithm sometimes stay in use for years?

**Source:** https://csrc.nist.gov/pubs/sp/800/107/r1/final

---

## Slide 7: Authentication Through Cryptography

**Layout:** concept
**Image:** NEW: ch06-07-authentication

### Card content
- `kicker`: "ch06"
- `title`: "Authentication Through Cryptography"
- `subhead`: "Many techniques behind one login"
- `section_kicker`: "AUTHENTICATION"
- `card_heading`: "Authentication matches a user to an account."
- `lead`: "It uses previously shared credentials, and cryptography protects them at every step."

### Bullets
- Hashing protects stored credentials.
- Key stretching slows down guessing.
- Encryption protects them in transit.
- Digital signatures prove who sent a message.

### Video Script
Authentication means matching a user to an account using credentials that were shared earlier, and it rarely uses one technique. A system stores a hash instead of the password itself. It stretches that hash so guessing is slow. It encrypts the login while it travels across the network. And it may use digital signatures to prove who sent a message. Each layer covers a weakness of the others. The next chapter in this module builds on this: you will use key pairs to log in to a server, and everything you learn here about keys carries straight over.

### Key Terms
- Authentication: matching a user to an account through previously shared credentials.

### Think About This
1. Which of the four techniques protects a password that is stored on a server?
2. Which protects it while it crosses the network?

**Source:** https://pages.nist.gov/800-63-4/sp800-63b.html

---

## Slide 8: Digital Signatures and Nonrepudiation

**Layout:** concept
**Image:** NEW: ch06-08-digital-signature

### Card content
- `kicker`: "ch06"
- `title`: "Digital Signatures and Nonrepudiation"
- `subhead`: "Proof of who, and that it is unchanged"
- `section_kicker`: "SIGNATURES"
- `card_heading`: "A signature ties a message to one private key."
- `lead`: "Built from a hash and a keypair, so it proves origin and integrity together."

### Bullets
- Hash the message, then sign the digest.
- The private key signs. The public key verifies.
- Any change to the message breaks the signature.
- Only asymmetric keys can give nonrepudiation.

### Video Script
A digital signature combines two things you already know. First the message is hashed. Then the digest is signed with the sender's private key. Anyone with the matching public key can verify it. If the message changed even slightly, verification fails, so you get integrity. And because only the sender holds the private key, you get origin. That is nonrepudiation: they cannot later claim someone else signed it. Symmetric keys cannot do this, because both sides share the same key, so either one could have produced the result. In the lab you sign an order and then verify it, and then you see what happens when the file changes.

### Key Terms
- Digital signature: a hash signed with a private key to prove origin and integrity.
- Verification: checking a signature with the matching public key.

### Think About This
1. Why can a shared symmetric key not prove who sent a message?
2. What exactly fails if someone edits one word of a signed contract?

**Source:** https://csrc.nist.gov/pubs/fips/186-5/final

---

## Slide 9: Signing vs Encrypting

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch06"
- `title`: "Signing vs Encrypting"
- `subhead`: "Same keys, opposite directions"
- `left_kicker`: "PROVES WHO"
- `left_heading`: "Signing"
- `right_kicker`: "HIDES WHAT"
- `right_heading`: "Encrypting"

### Left bullets
- Goal: authenticity and integrity.
- The sender signs with their private key.
- Anyone can verify with the public key.
- The message itself is not hidden.

### Right bullets
- Goal: confidentiality.
- The sender locks with the recipient's public key.
- Only the recipient's private key can open it.
- Anyone can send, but only one person reads.

### Video Script
Students mix these up, so let me put them side by side. Signing is about who and whether it changed. The sender uses their private key, and anyone can verify with the public key. The message is not secret at all. Encrypting is about who can read it. The sender uses the recipient's public key, and only the recipient's private key opens it. Same keypair idea, opposite directions. Notice what is secret in each case: with a signature, the private key is the secret; with encryption, it is the message. When you need both, you do both: sign, then encrypt.

### Key Terms
- Public key: shared freely.
- Private key: known only to its owner.

### Think About This
1. When would you want to sign a message but not encrypt it?
2. When would you want to do both?

**Source:** https://csrc.nist.gov/pubs/sp/800/175/b/r1/final

---

## Slide 10: Use Proven Technology

**Layout:** concept
**Image:** NEW: ch06-10-proven-technology

### Card content
- `kicker`: "ch06"
- `title`: "Use Proven Technology"
- `subhead`: "Do not invent your own"
- `section_kicker`: "GOOD PRACTICE"
- `card_heading`: "Choose algorithms that survived public review."
- `lead`: "A solid program rests on proven building blocks, not clever homemade ones."

### Bullets
- Use proven cryptographic libraries.
- Use proven random number generators.
- Good algorithms are approved after public testing.
- A secret algorithm is a warning sign.

### Video Script
The rule is simple: do not write your own cryptography. A solid program rests on proven libraries and on proven random number generators, because weak randomness quietly weakens everything built on it. Algorithms that deserve trust have been approved only after a long period of testing and public review. Secrecy can slow reverse engineering, but the best algorithms are published so that experts can attack them, and the ones that survive are the ones we rely on. When a vendor says their algorithm is secret, treat that as a reason for suspicion. A crypto service provider or a crypto module is simply how those proven functions get delivered to your software.

### Key Terms
- Cryptographic service provider: a software library that implements cryptographic functions.
- Crypto module: a hardware or software engine whose keys never leave its boundary.

### Think About This
1. Why does a published algorithm tend to be safer than a secret one?
2. What goes wrong when a random number generator is predictable?

**Source:** https://csrc.nist.gov/pubs/sp/800/175/b/r1/final

---

## Slide 11: Cipher Suites

**Layout:** concept
**Image:** NEW: ch06-11-cipher-suite

### Card content
- `kicker`: "ch06"
- `title`: "Cipher Suites"
- `subhead`: "Algorithms that travel together"
- `section_kicker`: "COMBINING TOOLS"
- `card_heading`: "A cipher suite is a set of algorithms in a team."
- `lead`: "Real systems need several functions at once, so they agree on a package."

### Bullets
- One suite can cover authentication and key exchange.
- It also names the encryption and the hashing.
- Over time, individual ciphers become vulnerable.
- Choose and retire suites on purpose.

### Video Script
Real systems rarely use one algorithm. A single connection might need one to authenticate, one to agree on keys, one to encrypt the data and one to hash it. A cipher suite is the arranged group of those algorithms, and the two ends agree on a suite when they connect. That agreement is where problems start. Ciphers age. One that was fine a decade ago may be vulnerable today, so a suite is only as safe as its weakest member. Choose suites deliberately, retire the old ones, and remember the lab lesson about deprecated algorithms: a retired algorithm that is still enabled is still a risk.

### Key Terms
- Cipher suite: an arranged group of algorithms used together.

### Think About This
1. What could happen if a server still offers an old, weak suite?
2. Who should decide which suites a server allows?

**Source:** https://www.rfc-editor.org/rfc/rfc8446

---

## Slide 12: Key Exchange and Session Keys

**Layout:** concept
**Image:** NEW: ch06-12-key-exchange

### Card content
- `kicker`: "ch06"
- `title`: "Key Exchange and Session Keys"
- `subhead`: "Getting the same key to both ends"
- `section_kicker`: "KEYS"
- `card_heading`: "Two sides must end up holding the same key."
- `lead`: "Key exchange is the central problem of symmetric systems."

### Bullets
- Diffie-Hellman builds a shared key in the open.
- A session key is symmetric and lasts one session.
- Ephemeral keys are used once, then discarded.
- Fast encryption, with fresh keys each time.

### Video Script
Symmetric encryption is fast, but both sides need the same secret key, and getting it there safely is the hard part. Diffie-Hellman is a classic answer: two parties exchange public pieces over an open channel and each combines them with a private value, ending up with the same shared secret without ever sending it. The result is typically a session key, a symmetric key generated from random seeds and used only for the length of one session. Ephemeral keys go further and are used once, which means stealing one later exposes very little. You get the speed of symmetric encryption with fresh keys every time.

### Key Terms
- Key exchange: the process of getting a shared key to both parties.
- Session key: a symmetric key used for one communication session.
- Ephemeral key: a key used only once after it is generated.

### Think About This
1. Why is a fresh key per session safer than one long-lived key?
2. What would an attacker learn from stealing one ephemeral key?

**Source:** https://csrc.nist.gov/pubs/sp/800/56/a/r3/final

---

## Slide 13: Key Escrow

**Layout:** concept
**Image:** NEW: ch06-13-key-escrow

### Card content
- `kicker`: "ch06"
- `title`: "Key Escrow"
- `subhead`: "A spare key with a trusted third party"
- `section_kicker`: "KEYS"
- `card_heading`: "Escrow trades recovery for a new thing to attack."
- `lead`: "A key can be lost, its holder can be gone, or the device can fail."

### Bullets
- A copy of the key is kept by a trusted third party.
- It lets you recover data when the key is lost.
- It can also be used for lawful access.
- It can weaken security if the escrow is compromised.

### Video Script
Keys get lost. The holder might forget it, be unavailable, or the hardware might fail, and then encrypted data is gone for good. Key escrow is the answer: a copy of the key is held by a trusted third party. That gives you a way to recover in an emergency, and it is also how law enforcement access can be arranged. But notice the tradeoff. You have created a second place where the key exists, and anyone who breaks into that place can read everything. Escrow is a decision about risk, not a free safety net.

### Key Terms
- Key escrow: keeping a copy of an encryption key with a trusted third party.

### Think About This
1. When is key recovery worth the added risk of escrow?
2. How would you protect the escrowed copy itself?

**Source:** https://csrc.nist.gov/glossary/term/key_escrow

---

## Slide 14: Key Stretching

**Layout:** concept
**Image:** NEW: ch06-14-key-stretching

### Card content
- `kicker`: "ch06"
- `title`: "Key Stretching"
- `subhead`: "Make guessing expensive"
- `section_kicker`: "KEYS"
- `card_heading`: "Stretching makes every password guess cost more."
- `lead`: "It does not fix a weak password. It makes every guess slower for the attacker."

### Bullets
- Many extra rounds of computation per guess.
- Slows brute-force attacks down a great deal.
- PBKDF2 and bcrypt are the common forms.
- Legitimate logins barely notice the delay.

### Video Script
People choose passwords that are easy to remember, and that means easy to guess. Key stretching takes what would be a weak key and runs it through many rounds of computation. One legitimate login pays that cost once, and it is hardly noticeable. An attacker trying millions of guesses pays it millions of times, and that is the point. The common methods are P B K D F two and bcrypt. Stretching does not rescue a terrible password, but it turns a fast attack into a slow and expensive one, and expensive attacks are often abandoned.

### Key Terms
- Key stretching: adding rounds of computation so each guess costs more.
- PBKDF2 and bcrypt: common key stretching methods.

### Think About This
1. Why is a delay of a fraction of a second fine for you but painful for an attacker?
2. Does stretching help a user who picks the password 'password'?

**Source:** https://www.rfc-editor.org/rfc/rfc8018

---

## Slide 15: Three States of Data

**Layout:** concept
**Image:** NEW: ch06-15-data-states

### Card content
- `kicker`: "ch06"
- `title`: "Three States of Data"
- `subhead`: "Protect it where it lives"
- `section_kicker`: "DATA"
- `card_heading`: "Data needs protection at rest, in transit, in use."
- `lead`: "The right control depends on what state the data is in."

### Bullets
- At rest: stored on a disk or in a database.
- In transit: moving across a network.
- In use: being processed in memory.
- Data can also be in block form or stream form.

### Video Script
Data lives in three states, and each one needs different protection. At rest means it is stored, on a disk, a drive or a database, and the answer is storage encryption. In transit means it is moving across a network and is exposed to interception, and the answer is transport encryption. In use means the system is actively processing it in memory, which is the hardest state to protect because the data has to be readable to be used. Data can also be handled in blocks or as a stream, and that affects which cipher fits. Always ask which state you are protecting before choosing a control.

### Key Terms
- Data at rest: stored data.
- Data in transit: data moving across a network.
- Data in use: data being processed.

### Think About This
1. Which state is a laptop's hard drive in, and what protects it?
2. Why is data in use the hardest to protect?

**Source:** https://csrc.nist.gov/pubs/sp/800/175/b/r1/final

---

## Slide 16: TLS, HTTPS and IPsec

**Layout:** concept
**Image:** NEW: ch06-16-tls-tunnel

### Card content
- `kicker`: "ch06"
- `title`: "TLS, HTTPS and IPsec"
- `subhead`: "Protecting data in motion"
- `section_kicker`: "TRANSPORT"
- `card_heading`: "Transport encryption protects data on the wire."
- `lead`: "Data crossing a network can be intercepted, so it travels encrypted."

### Bullets
- TLS is the preferred way to secure a TCP session.
- TLS replaced SSL. HTTPS is HTTP over TLS.
- IPsec secures traffic at the packet layer.
- IPsec runs in transport mode or tunnel mode.

### Video Script
Data in motion is exposed, so we wrap it. T L S is the preferred way to secure a connection over T C P. It replaced S S L, which is retired, so when you hear S S L today, think T L S. H T T P S is simply ordinary web traffic carried over T L S. I P sec works lower down, at the network or packet layer. In transport mode it protects the payload between two hosts, and in tunnel mode it wraps the whole packet, which is common in site to site V P Ns. Different layers, same goal: someone listening on the wire sees only scrambled data.

### Key Terms
- TLS: the standard for encrypting data in transit; the successor to SSL.
- HTTPS: HTTP carried over TLS.
- IPsec: network-layer security, in transport or tunnel mode.

### Think About This
1. What does a browser padlock tell you, and what does it not tell you?
2. When would a tunnel be a better choice than transport mode?

**Source:** https://www.rfc-editor.org/rfc/rfc8446

---

## Slide 17: Secure Protocols Replace Plaintext

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch06"
- `title`: "Secure Protocols Replace Plaintext"
- `subhead`: "Same job, protected channel"
- `left_kicker`: "BEFORE"
- `left_heading`: "Plaintext protocols"
- `right_kicker`: "AFTER"
- `right_heading`: "Secured counterparts"

### Left bullets
- FTP sends files and logins in the clear.
- LDAP directory traffic is readable on the wire.
- POP3 and IMAP mail travels in plaintext.
- DNS answers can be spoofed.

### Right bullets
- FTPS (over TLS) or SFTP (over SSH).
- LDAPS, LDAP inside a TLS tunnel.
- Secure POP3 on port 995, secure IMAP on port 993.
- DNSSEC authenticates DNS data.

### Video Script
Many of the internet's original protocols were built in plaintext, so each has a secure replacement. F T P becomes F T P S, which runs over T L S, or S F T P, which runs over S S H. L D A P becomes L D A P S. Mail retrievals, P O P three and I M A P, run over T L S on ports nine nine five and nine nine three. S N M P version three secures device management, and S R T P secures voice and video streams. D N S is the odd one out. D N S S E C adds origin authentication and integrity to D N S data, but it does not hide anything, and adoption is still uneven. Know the pairs: you will see them in real networks.

### Key Terms
- FTPS and SFTP: two ways to secure file transfer, over TLS and over SSH.
- DNSSEC: DNS extensions that authenticate data and check integrity.

### Think About This
1. Which plaintext protocols do you still see on networks you know?
2. Why does DNSSEC not make DNS confidential?

**Source:** https://www.rfc-editor.org/rfc/rfc8314

---

## Slide 18: Secure Email and Files

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch06"
- `title`: "Secure Email and Files"
- `subhead`: "Two ways to sign and encrypt"
- `left_kicker`: "STANDARD"
- `left_heading`: "S/MIME"
- `right_kicker`: "KEYS YOU MAKE"
- `right_heading`: "PGP"

### Left bullets
- An extension to the MIME email standard.
- Sends and receives signed and encrypted data.
- Built around certificates.
- Common in managed enterprise email.

### Right bullets
- Encrypts and decrypts email and files.
- You create your own public and private keys.
- Give the public key to anyone freely.
- Keep the private key to yourself.

### Video Script
Two long-standing ways to protect email and files. S slash MIME is a standard that extends the M I M E email format so that messages and attachments can be signed and encrypted, and it relies on certificates, which suits managed corporate environments. P G P, Pretty Good Privacy, takes a more personal approach. You create your own pair of keys, hand out the public one freely, and keep the private one secret, then use them to encrypt and decrypt email and files. Both rest on the asymmetric ideas from the lab. The difference is who vouches for the keys: a managed certificate process on one side, the people who choose to trust your key on the other.

### Key Terms
- S/MIME: a standard for signed and encrypted email data.
- PGP: Pretty Good Privacy, a tool for encrypting email and files.

### Think About This
1. Which approach would your employer more likely roll out, and why?
2. How would a stranger decide whether to trust your PGP public key?

**Source:** https://www.rfc-editor.org/rfc/rfc8551

---

## Slide 19: Steganography

**Layout:** concept
**Image:** NEW: ch06-19-steganography

### Card content
- `kicker`: "ch06"
- `title`: "Steganography"
- `subhead`: "Hiding that a message exists"
- `section_kicker`: "HIDING DATA"
- `card_heading`: "Encryption hides the content. This hides the fact."
- `lead`: "The word comes from the Greek for covered. It is an offshoot of cryptography."

### Bullets
- A message hidden inside an ordinary image or file.
- The carrier does not attract attention.
- Detection is difficult without the right tools.
- The hidden message can also be encrypted.

### Video Script
Steganography is the practice of hiding that a message exists at all. The name comes from a Greek word meaning covered. The most common example is hiding text inside a picture file. The picture looks ordinary, nobody gets curious about it, and detection is difficult. Compare that with encryption. An encrypted message is obviously a secret, even if nobody can read it. A hidden message does not even look like one. You can combine them: encrypt first, then hide the result. As a defender, there are detection tools, but the practical lesson is that unusual traffic or files with odd size and no clear purpose deserve a second look.

### Key Terms
- Steganography: hiding a message inside another file, such as an image.

### Think About This
1. When would hiding the existence of a message matter more than hiding its content?
2. What might make an image file look unusual to a defender?

**Source:** https://csrc.nist.gov/glossary/term/steganography

---

## Slide 20: Attacks on Hashes and Keys

**Layout:** concept
**Image:** NEW: ch06-20-hash-collision

### Card content
- `kicker`: "ch06"
- `title`: "Attacks on Hashes and Keys"
- `subhead`: "How the math gets attacked"
- `section_kicker`: "ATTACKS"
- `card_heading`: "Most attacks aim at structure, not raw strength."
- `lead`: "Each of these exploits how a system uses a hash or a key."

### Bullets
- Birthday attack: collisions come sooner.
- Collision attack: two inputs, one output.
- Known plaintext: both texts can reveal the key.
- Meet in the middle: attack from both ends and match.

### Video Script
Now the attacker's side. The birthday attack is named for a surprising fact: in a group of just twenty three people, the chance that two share a birthday is already better than fifty percent. The same logic means hash collisions turn up far sooner than brute force would suggest, which is why hash outputs need to be long. A collision attack is the result: two different inputs with the same output. In a known plaintext attack, the attacker has both the original message and its ciphertext and uses them to work out the key. And in a meet in the middle attack, the attacker works the problem from two directions and looks for a match.

### Key Terms
- Birthday attack: exploits the birthday paradox to find hash collisions faster.
- Known plaintext attack: uses a known message and its ciphertext to find the key.

### Think About This
1. Why do longer hash outputs help against the birthday attack?
2. What would a collision allow an attacker to do with a signed document?

**Source:** https://csrc.nist.gov/pubs/sp/800/107/r1/final

---

## Slide 21: Attacks on Passwords and Protocols

**Layout:** concept
**Image:** NEW: ch06-21-password-attacks

### Card content
- `kicker`: "ch06"
- `title`: "Attacks on Passwords and Protocols"
- `subhead`: "The easy ways in"
- `section_kicker`: "ATTACKS"
- `card_heading`: "The easy attacks target people and defaults."
- `lead`: "Rainbow tables turn a calculation into a lookup, which is why stretching matters."

### Bullets
- Guessing, dictionary lists and brute force.
- Rainbow tables: precomputed hashes to look up.
- Downgrade: forcing an older, weaker mode.
- Replay and weak implementations of good algorithms.

### Video Script
The least technical attack is just guessing a password. Next come dictionary attacks, which try lists of likely words, and brute force, which tries every combination, online or against a stolen file. Rainbow tables are precomputed tables of passwords and their hash values, which turn the hard job of calculating into the easy job of looking up. This is exactly why salting and key stretching exist. Then there are protocol attacks. In a downgrade attack, the attacker uses backward compatibility to push a connection to a weaker state. A replay attack records a valid exchange and plays it back later. And weak implementations undo strong algorithms, which is why proven libraries matter.

### Key Terms
- Rainbow table: precomputed hash values for looking up passwords.
- Downgrade attack: forcing a system into a weaker, older mode.
- Replay attack: resending captured valid data.

### Think About This
1. Why does a rainbow table help against a plain hash but not against a stretched one?
2. Why is backward compatibility a security risk?

**Source:** https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

---

## Slide 22: Choosing Cryptography for the Job

**Layout:** concept
**Image:** NEW: ch06-22-choose-for-the-job

### Card content
- `kicker`: "ch06"
- `title`: "Choosing Cryptography for the Job"
- `subhead`: "Fit the tool to the situation"
- `section_kicker`: "USE CASES"
- `card_heading`: "The right choice depends on what you must protect."
- `lead`: "Constraints decide the tool: power, speed, recovery and which goal matters."

### Bullets
- Low power devices need lightweight options.
- Low latency favors stream ciphers.
- High resiliency means resuming after disruption.
- Match the tool to the goal you must serve.

### Video Script
Here is how to use all of this. Phones and small devices have limited power, so they need lightweight options. Where delay is costly, such as streaming, low latency favors a stream cipher. Some systems need high resiliency, which means they must resume cleanly after an interruption. Then match the tool to the goal. For confidentiality, encrypt. For integrity, use a message authentication code or a hash. For authentication, identify and verify. For nonrepudiation, sign. For obfuscation, steganography can hide the very existence of data. The skill this chapter wants from you is the habit of asking what the goal and the constraints are before you pick an algorithm.

### Key Terms
- Stream cipher: encrypts data continuously as it arrives.
- Message authentication code: a keyed check for integrity.

### Think About This
1. Which constraint matters most for a smart door lock?
2. Which goal matters most for a patient record?

**Source:** https://csrc.nist.gov/pubs/sp/800/175/b/r1/final

---

## Slide 23: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch06"
- `title`: "How It Comes Together"
- `subhead`: "Three questions for any cryptographic design"
- `lead`: "Good cryptography starts with questions, not algorithms."

### Cards (label, heading, body)
1. `WHAT` | Name the goal | Confidentiality, integrity, authentication or nonrepudiation. The goal picks the tool.
2. `WHICH` | Pick proven tools | Strong, reviewed algorithms in proven libraries, with sensible suites and managed keys.
3. `HOW IT FAILS` | Plan for the attack | Weak keys, old algorithms, downgrades and replays. Assume each will be tried.

### Video Script
Let me put the chapter into three questions. What are you protecting, and which goal does it serve? That choice picks the family of tool, whether it is a cipher, a hash or a signature. Which tool fits? Choose proven algorithms in proven libraries, pick suites deliberately, and look after the keys, because keys are where most real failures happen. And how does it fail? Plan for weak passwords, retired algorithms, downgrades and replays. Cryptography is rarely broken by cleverness. It is usually undone by a choice somebody made without asking one of these three questions.

### Key Terms
- None.

### Think About This
1. Which of the three questions is hardest to answer in a real organization?
2. Which one gets skipped most often?

**Source:** https://csrc.nist.gov/pubs/sp/800/175/b/r1/final

---

## Slide 24: Into the Lab

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ch06"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Lab 2.1 has you hash, encrypt and sign real files."
- `philo_body`: "You will compare hashes, encrypt and decrypt with a symmetric key, use a keypair, and sign and verify a document."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 6
- `DISCORD` | Post in #module-2-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 2.1 you will hash files and watch tiny changes ripple through the digest, encrypt and decrypt with a symmetric key, work with a keypair, and sign and verify a document. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. If you want to go deeper first, the reading is chapter six of the textbook. If you get stuck, post in the module two help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which step in the lab are you least sure about?
2. What would you check first if a signature failed to verify?

**Source:** https://docs.openssl.org/master/man1/openssl-dgst/
