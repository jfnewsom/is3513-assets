## The client

Gulf Coast Healthcare Partners is a regional healthcare network in Houston: three hospitals, fifteen clinics and about 2.1 million patient records. A ransomware attack forced them to rebuild their infrastructure, and they are still earning back their patients' trust.

Now their patient portal's security certificate has expired. Patients are getting browser warnings, and auditors from the Office for Civil Rights, who enforce HIPAA, arrive in six weeks.

Our contacts are Jennifer Walsh, their Chief Information Security Officer, and Dr. Michael Okonkwo, their Chief Medical Information Officer.

@jennifer-walsh|Jennifer Walsh|CISO, Gulf Coast Healthcare|Fix it, document it, and give me evidence I can hand to HIPAA auditors. The OCR audit is on the horizon. I can't afford another finding.

@michael-okonkwo|Dr. Michael Okonkwo|CMIO, Gulf Coast Healthcare|Every browser warning a patient sees is one more reason they distrust us. We just rebuilt that trust after the ransomware incident. Don't let us lose it again.

Hear both of them. Jennifer needs proof. Dr. Okonkwo needs patients to feel safe.

## What we owe them

A working certificate, and a report that shows what was wrong, what we did and that it worked. You get there in three parts, each graded on its own: two training labs, then the engagement.

## Ground rules

You work only on your own virtual machine and on the Gulf Coast container running on it. You need your Kali VM from Lab 1.1 before you start.

Make one folder, Module2_Screenshots, and put every capture from all three assignments in it. Your abc123 has to show in every one.

## Lab 2.1: Cryptographic Foundations (about 2 to 3 hours)

@maria-delgado|Maria Delgado|Security Compliance Specialist, NEXUS Security|Auditors don't care what you did. They care what you can prove you did.

Four skills, all with OpenSSL and standard Linux tools.

- **Hashing:** fingerprint a file with SHA-256, change one character and watch the whole fingerprint change. That's how you prove a record hasn't been altered.
- **Symmetric encryption:** lock and unlock a file with AES-256. One password does both.
- **Asymmetric encryption:** make an RSA key pair. The public key locks, and only the private key unlocks. This is what certificates are built on.
- **Digital signatures:** sign with the private key, verify with the public one. That proves who signed and that nothing changed.

This is screenshots 01 through 09, plus a Canvas quiz about your own output. Keep the VM running while you take it.

## Lab 2.2: Authentication Systems (about 2 to 3 hours)

@derek-mitchell|Derek Mitchell|Blue Team Lead, NEXUS Security|Attackers have to be right once. Defenders have to be right every time.

This is how you prove who you are to a server.

- **SSH keys:** generate an RSA key and an ED25519 key, and compare them.
- **File permissions:** make a copy of a private key readable by everyone, watch another user read it, then lock it down and watch that user get refused.
- **SSH configuration:** set up the authorized keys file and a shortcut in your SSH config.
- **Multi-factor authentication:** require both your key and your password to log in. Something you have plus something you know.

One trap: if the Brazos container from Module 1 is still running, stop it. It holds the SSH port, and you'll end up logging into Brazos instead of your own machine.

This is screenshots 10 through 17, and its own Canvas quiz.

## EP 2: the engagement (about 4 to 5 hours)

Now we work for Gulf Coast, and this time is billable.

**Set up the document first.** Download the EP 2 template, open it in desktop Word, turn on the Navigation Pane, set your name and abc123 in the document properties, and fill in the cover page.

**Stand up the portal.** Pull and run the Docker image jfnewsom/gulfcoast-portal, with web on port 443 and SSH on port 2222. Copy the command from the page. If it says the port is taken, Brazos is still running.

**Capture the broken state before you touch anything.**

@maria-delgado|Maria Delgado|Security Compliance Specialist, NEXUS Security|Auditors want before-and-after evidence.

Open the portal in Firefox and view the certificate. Then check its dates with OpenSSL from your terminal. If you fix it first, you've destroyed your own proof.

**Fix it.** SSH into the container and read the README the last administrator left. Then:

1. Create a certificate signing request using the existing private key.
2. Sign it with Gulf Coast's certificate authority, good for one year.
3. Install the new certificate.
4. Restart the web server. That drops your connection and may stop the container, so start it again.
5. Verify the new dates with OpenSSL and in the browser.

Firefox will still warn you afterward. That's expected: it doesn't trust Gulf Coast's internal certificate authority. The dates are what prove your fix.

Inside the container, the prompt doesn't show your abc123. Keep your Kali command line or the VM window title in the frame. These are screenshots 18 through 25.

**Go looking for more.** Check the private key's permissions, the certificate authority's signature algorithm and expiration, and which TLS versions the server allows. Anything concerning becomes its own finding. You don't have to fix it.

## The packet

One .docx file, two parts.

**Part I is for us, and it's 40 percent.** A timesheet with the two labs as internal training and EP 2 as billable. A Runbook entry for every tool from all three assignments. An honest Analyst Reflection.

**Part II is for Gulf Coast, and it's 60 percent.** Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

- The **Executive Summary** is one page at most. Jennifer reads it, so tie every line to patient trust, HIPAA exposure or keeping the portal running.
- **Findings** are numbered and ordered by severity, each with evidence and business impact.
- **Risk Analysis** weighs likelihood against impact for a healthcare provider facing an audit.
- **Recommendations** separate Monday morning fixes from next quarter's budget, and respect that Jennifer's team is small.

Good news: if you wrote notes and captioned screenshots during the labs, much of this is already written.

## Where people lose points

- Fewer than 20 qualifying screenshots. You'll have 25 to draw from.
- Fewer than 10 references, each one cited in the text. The textbook doesn't count.
- A leftover duck. One costs 10 percent.
- An Executive Summary that runs past one page. That's another 10 percent.
- Hand-typed captions, references or Table of Contents. Let Word build them and update every field.
- A PDF. Word format only, or it earns zero.

Submit at least ten minutes early, then open the file in Canvas to confirm it's the right one. Late work is not accepted. Unlike the first packet, there is no resubmission after the deadline, so get it right this time.

## Help

AI can explain a command or decode an error. It doesn't write your report or fake your evidence. When you're stuck: #module-2-help on Discord, email for anything private, a one-on-one, or the Tuesday drop-in at 6:00 p.m. Central.

## Action items

1. **Get ready:** confirm your Kali VM works and create Module2_Screenshots.
2. **Lab 2.1:** hashing, both kinds of encryption, signatures. Screenshots 01 through 09, then the quiz.
3. **Lab 2.2:** SSH keys, permissions, configuration, multi-factor login. Screenshots 10 through 17, then the quiz.
4. **EP 2 setup:** download the template, set the document properties, fill in the cover.
5. **Before evidence:** start the portal and capture the expired certificate.
6. **Fix and verify:** request, sign, install, restart, confirm. Screenshots 18 through 25.
7. **Investigate:** look for additional findings.
8. **Write the packet:** internal section for us, client deliverable for Gulf Coast.
9. **Check and submit:** screenshots, references, ducks, fields, Word format, then confirm the upload.

Log your hours as you go. All three assignments land on the EP 2 timesheet.
