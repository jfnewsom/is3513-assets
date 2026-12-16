# M2-CH11 Slide Guide: Authentication and Access

**Deck ID:** M2-CH11
**Title:** Module 2 • Chapter 11: Authentication and Access
**Source structure:** Approved outline v3 (21 slides, one video)
**Source content:** John's 2022 CH11 deck; Lab 2.2 JSON (Authentication Systems, four checkpoints: SSH Key Generation, Key Permissions, SSH Configuration, Multi-Factor Authentication)
**Target length:** about 15 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch11`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script (S S H, M F A) so ElevenLabs reads the letters. Each slide has an `Image` line; NEW means a ChatGPT image is needed, and the prompts come after sign-off. Slide 20 is the structure layout, which has no image slot, so the outline's reuse of rd-ch11 there is dropped. Slide 21 uses the support layout (four channels), as the summer deck did.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 2 • Chapter 11: Authentication and Access"

### Video Script
Welcome to Module 2, chapter eleven. Every secure system has to answer two questions before it lets anyone do anything. Who are you, and what are you allowed to do? This chapter is about both answers, and about how the two stay honest over time. By the end, you will see why a stolen password is a bad day but a stolen password plus a missing second factor is a non-event.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: two-part roadmap, identity then control

### Card content
- `kicker`: "ch11"
- `title`: "What This Deck Covers"
- `subhead`: "Identity first, then control"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Two questions run through this chapter."
- `lead`: "Almost every access decision comes down to who you are and what you may do."

### Bullets
- Who are you, and how does the system know?
- What may you do, and who decided that?
- What kinds of accounts exist, and which are risky?
- How do we keep all of it honest over time?

### Video Script
Here is the map for this deck. First, identity: what accounts are, how a system decides you are who you say you are, and why one proof is rarely enough. Second, control: once the system knows who you are, how does it decide what you may touch? Those are different problems with different tools, and mixing them up is one of the most common mistakes in the field. Then we close with account upkeep, auditing, and the idea that ties everything together: no single control should ever be the only thing standing between an attacker and your data.

### Key Terms
- Authentication: establishing who a user is.
- Authorization: deciding what that user may do.

### Think About This
1. Think of one system you log into daily. What proves who you are, and what limits what you can do?
2. Where in your own accounts is the line between those two ideas?

**Source:** https://pages.nist.gov/800-63-4/sp800-63b.html

---

## Slide 3: Accounts: Who Is Acting?

**Layout:** concept
**Image:** NEW: five account types as badges, privileged in red

### Card content
- `kicker`: "ch11"
- `title`: "Accounts: Who Is Acting?"
- `subhead`: "Not every account is a person"
- `section_kicker`: "IDENTITY"
- `card_heading`: "Account type decides how far to trust the log."
- `lead`: "Accounts exist so activity can be traced. Some types weaken that on purpose."

### Bullets
- User accounts belong to one person.
- Shared and guest accounts hide who acted.
- Service accounts run software, not people.
- Privileged accounts need the closest watching.

### Video Script
Start with the account itself. A user account belongs to one person, which is what makes the log useful: when something happens, you know whose hands were on the keyboard. Shared accounts break that. Sometimes they are justified, like a kiosk showing a public display, where tracing the activity to a person is not useful. But a shared account on a real system means nobody can say who did what. Guest accounts work the same way, limited to a small set of machines. Service accounts run processes with no human present, so lock them down: no interactive logon, time limits for batch jobs, and extra scrutiny if they run with elevated rights. And privileged accounts, root and administrator, are the ones attackers want. Watch them in real time where you can, especially when they come in remotely.

### Key Terms
- Service account: an account used to run processes that need no human to start or stop them.
- Privileged account: an account with greater than normal access, typically root or administrator.

### Think About This
1. Which account type on a typical network is hardest to trace, and why?
2. Why would you restrict a service account from logging in interactively?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 4: Users, Groups and Roles

**Layout:** concept
**Image:** NEW: users flowing into groups and roles

### Card content
- `kicker`: "ch11"
- `title`: "Users, Groups and Roles"
- `subhead`: "Grant to the many, not the one"
- `section_kicker`: "IDENTITY"
- `card_heading`: "Grant access to groups and roles, not people."
- `lead`: "Managing permissions person by person does not scale or stay correct."

### Bullets
- A user is one individual with a unique ID.
- A group's members inherit its permissions.
- A role is a job function. The job carries rights.
- Rights act on the system; permissions, on objects.

### Video Script
Three ideas that make privilege manageable. A user is a single individual. A group lumps people together who need the same access, so when a new person joins, they inherit everything the group can reach the moment they are added. A role is tied to a job: every security administrator needs the same privileges as every other security administrator, so you attach those privileges to the role and whoever holds the job gets them. And a quick vocabulary note, since the words get blurred. Rights are actions you can take on the system itself, like logging on or changing the clock. Permissions govern what you may do with objects, like reading or changing a file. The payoff is simple: fewer individual exceptions to keep track of.

### Key Terms
- Group: a collection of users with some common criteria.
- Role: usually a job or a set of functions.
- Rights: actions a user can perform on the system itself.
- Permissions: what a user may do with objects on the system.

### Think About This
1. Why is it safer to change a group's permissions than to change twenty individual accounts?
2. What happens to access when someone changes jobs and nobody updates their groups?

**Source:** https://csrc.nist.gov/projects/role-based-access-control

---

## Slide 5: Password Policy

**Layout:** concept
**Image:** NEW: policy checklist gate on a login box

### Card content
- `kicker`: "ch11"
- `title`: "Password Policy"
- `subhead`: "Decide the rules before the passwords exist"
- `section_kicker`: "IDENTITY"
- `card_heading`: "A policy turns good habits into enforced rules."
- `lead`: "Passwords are the main enforcement point for account policy."

### Bullets
- Every user ID traces to one person.
- On a domain, group policy sets the rules centrally.
- Strong, but not so hard that people work around it.
- NIST favors length, breach checks, fewer resets.

### Video Script
A password policy is a decision you make once so you do not argue it every time. The foundation is accountability: each user ID traces to one person, and nobody shares credentials. On a Windows domain, the password rules are set centrally, usually through group policy, so every account gets the same treatment. The tension is between strength and usability. A password that is too hard to remember ends up on a sticky note. Current guidance from N I S T leans toward length over complexity tricks, checking new passwords against lists of known breached ones, and not forcing a change on a schedule unless there is a reason to suspect compromise. That is a shift from older habits, and it is worth knowing both the old rules you will see in the textbook and the newer thinking.

### Key Terms
- Domain password policy: password rules applied across a domain, usually through group policy.
- Group policy object: a managed set of settings that Windows enforces across an enterprise.

### Think About This
1. Why might forced password changes every ninety days make passwords weaker?
2. Which of your own passwords would fail a check against a list of breached passwords?

**Source:** https://pages.nist.gov/800-63-4/sp800-63b.html

---

## Slide 6: The Three Factors

**Layout:** concept
**Image:** NEW: know, have, are as three tiles

### Card content
- `kicker`: "ch11"
- `title`: "The Three Factors"
- `subhead`: "Three ways to prove who you are"
- `section_kicker`: "PROOF"
- `card_heading`: "A factor is the proof you offer for an ID."
- `lead`: "An ID says who you claim to be. A factor is how you prove it."

### Bullets
- Something you know: a password or PIN.
- Something you have: a token, key file or card.
- Something you are: a fingerprint or face.
- Also: something you do, somewhere you are.

### Video Script
Authentication has two parts: an identity, and a secret that proves you are its rightful owner. Historically those secrets fall into three families. What you know, like a password. What you have, like a hardware token or a key file. And what you are, a fingerprint or a face. Each has a weakness. Knowledge can be shared or stolen without you knowing it. A thing you have can be lost or left at home. A biometric cannot be changed if it leaks. Newer thinking adds two more: something you do, like the way you sign your name, and somewhere you are, which compares your location against where you should be. No factor is perfect, which is exactly why we combine them.

### Key Terms
- Identification: ascribing an ID to a user, device or process, usually once.
- Authentication: binding that ID to a connection with a secret.

### Think About This
1. Which factor is the easiest for an attacker to obtain remotely?
2. Why is a changeable factor safer than one you cannot change?

**Source:** https://pages.nist.gov/800-63-4/sp800-63b.html

---

## Slide 7: Multifactor Authentication

**Layout:** concept
**Image:** NEW: three locks in a row, one stolen key fails

### Card content
- `kicker`: "ch11"
- `title`: "Multifactor Authentication"
- `subhead`: "Two proofs from two different families"
- `section_kicker`: "PROOF"
- `card_heading`: "Two factors means two categories, not two steps"
- `lead`: "Real multifactor makes an attacker beat more than one kind of defense."

### Bullets
- Password plus security question is one factor.
- Key file plus password crosses two categories.
- A stolen password alone no longer gets in.
- A second factor also backs up a biometric.

### Video Script
Here is the common mistake. A password followed by a security question feels like two layers, but both are things you know, so it is one factor asked twice. True multifactor combines different categories: something you know with something you have, or something you have with something you are. The point is that the attacker has to steal two unrelated things. A key file that lives on your laptop plus a password that lives in your head is a good example, and you will build exactly that in the lab. Lose the key and they still need the password. Learn the password and they still need the key. This is why regulators and insurers now expect it. One factor falls, and there is still a wall.

### Key Terms
- Multifactor authentication: combining two or more categories of authentication.
- Factor: one category of proof: know, have, are, do, or location.

### Think About This
1. Is a password plus a code sent by text two factors? Which categories are they?
2. Which factor combination would you pick for an administrator account, and why?

**Source:** https://pages.nist.gov/800-63-4/sp800-63b.html

---

## Slide 8: Biometrics: Convenient, Never Perfect

**Layout:** concept
**Image:** NEW: fingerprint scan with a false accept / false reject dial

### Card content
- `kicker`: "ch11"
- `title`: "Biometrics: Convenient, Never Perfect"
- `subhead`: "Measuring people is messy"
- `section_kicker`: "PROOF"
- `card_heading`: "A biometric match is a judgment call."
- `lead`: "The same finger never reads exactly the same twice, so systems accept a close match."

### Bullets
- Enrollment stores a template for later scans.
- False accept: the wrong person gets in.
- False reject: the right person is locked out.
- A leaked biometric cannot be reset.

### Video Script
Biometrics turn a body measurement into numbers. You enroll once, the system stores a template, and later scans are compared to it. The catch is that a fingerprint is an analog signal. It will not digitize identically twice, so the system has to decide how close is close enough. That is a tradeoff with two error rates. A false accept lets the wrong person in. A false reject locks the right person out. Make the match stricter and rejections go up. Make it looser and accepts go up. Different readers add their own quirks: fingerprints fail with worn prints or gloves, iris scanners can be tricked at a distance, and face recognition has been fooled by holding a phone in front of the owner. Treat a biometric as one convenient factor, not a vault.

### Key Terms
- Enrollment: the first scan that creates the stored template.
- False acceptance rate: how often the wrong person is accepted.
- False rejection rate: how often the right person is rejected.

### Think About This
1. Would you want a hospital door lock to favor fewer false accepts or fewer false rejects? Why?
2. What would you do if your biometric template were stolen?

**Source:** https://pages.nist.gov/800-63-4/sp800-63b.html

---

## Slide 9: Keys Beat Passwords

**Layout:** concept
**Image:** REUSE lab-2-2.webp

### Card content
- `kicker`: "ch11"
- `title`: "Keys Beat Passwords"
- `subhead`: "A keypair instead of a shared secret"
- `section_kicker`: "KEY-BASED AUTH"
- `card_heading`: "A key proves identity without sending a secret."
- `lead`: "SSH key login is the standard for remote access, built on asymmetric cryptography."

### Bullets
- A keypair: private half kept, public half shared.
- The server stores only your public key.
- A key cannot be guessed like a password.
- ED25519 is modern. RSA is older but common.

### Video Script
Remember the keypair from the previous chapter. S S H uses the same idea to log you into a server. You generate a pair. The private half stays with you. The public half goes onto every server you want to reach. When you connect, your side proves it holds the private key, and the server checks that against the public one it has on file. The private key never travels. That is a big improvement over a password, which has to be sent, stored, and typed. Keys are also long enough that guessing is not a realistic attack. You will see two types in the lab. E D two five five one nine is the modern default: smaller, fast, and strong. R S A is older but still everywhere, so you need to know both.

### Key Terms
- Keypair: a matched private key and public key.
- ED25519 and RSA: two common algorithms for generating S S H keys.

### Think About This
1. What does the server need to store for key login, and why is that safer than storing a password?
2. When might you still need an RSA key?

**Source:** https://man.openbsd.org/ssh-keygen

---

## Slide 10: Where Keys Get Lost

**Layout:** concept
**Image:** NEW: code image rendered with the IS3513 code-image engine, three commands from Lab 2.2: `ls -la ~/.ssh/`, `chmod 700 ~/.ssh`, `chmod 600 /tmp/demo_key`

### Card content
- `kicker`: "ch11"
- `title`: "Where Keys Get Lost"
- `subhead`: "A key is only as private as its permissions"
- `section_kicker`: "PROTECTING THE SECRET"
- `card_heading`: "A readable private key is no longer secret."
- `lead`: "Keys leak through ordinary file handling, not clever attacks."

### Bullets
- Keys end up in shared folders and backups.
- File permissions are the only defense there.
- SSH refuses a private key others can read.
- Attackers look for exactly these files.

### Video Script
Here is where real keys get lost. Not through cracking, but through carelessness. Someone copies a key into a shared folder to move it, and forgets it. Or it lands in a web directory, or in a backup anyone can open. In those places, file permissions are the only thing between your key and everyone else. On Linux, every file has permissions for its owner, its group, and everyone else. A private key should be readable only by you, which is permission six hundred. The public half can be wider, six forty four. The folder that holds them should be seven hundred. And S S H enforces this: it will refuse to use a private key that other people can read. Annoying in the moment, and exactly the behavior you want.

### Key Terms
- File permissions: read, write and execute rights for the owner, the group and others.
- Least privilege: giving the minimum access needed to do the job.

### Think About This
1. Why does S S H refuse to use a key with loose permissions instead of just warning you?
2. Where on your own computer might a private key be sitting where others could read it?

**Source:** https://man.openbsd.org/ssh

---

## Slide 11: Single Sign-On

**Layout:** concept
**Image:** NEW: one login badge opening several doors

### Card content
- `kicker`: "ch11"
- `title`: "Single Sign-On"
- `subhead`: "One login, many systems"
- `section_kicker`: "TRUST"
- `card_heading`: "Single sign-on trades convenience for risk."
- `lead`: "One login recognized everywhere is great for users, and for attackers who steal it."

### Bullets
- One login covers many connected systems.
- Fewer passwords means fewer weak, reused ones.
- One stolen login now opens every system.
- Harder to implement well than vendors say.

### Video Script
Single sign-on lets one login carry you across many systems. You prove who you are once, and the systems that trust that proof let you in. Users love it, and security teams like it too, because fewer passwords means fewer passwords reused or written down. But think about what you have built: one door that opens everything. If an attacker gets that one login, they walk through every connected system. That is why single sign-on belongs with strong authentication, multiple factors, and good monitoring. And be honest about the effort. It is usually harder to implement than the sales material says.

### Key Terms
- Single sign-on: transferring credentials between systems so one login covers many.

### Think About This
1. Which factors would you require on the one login that unlocks everything else?
2. What is the worst case if that login is stolen?

**Source:** https://pages.nist.gov/800-63-4/sp800-63c.html

---

## Slide 12: Transitive Trust

**Layout:** concept
**Image:** NEW: A trusts B, B trusts C, so A reaches C

### Card content
- `kicker`: "ch11"
- `title`: "Transitive Trust"
- `subhead`: "Trust that travels"
- `section_kicker`: "TRUST"
- `card_heading`: "Granted trust can reach people you never vetted."
- `lead`: "Trust relationships apply to authentication only, but they can chain."

### Bullets
- A trust lets one domain accept another's logins.
- Transitive trust passes through to the next domain.
- A two-way trust runs in both directions.
- Trust gives authentication, not authorization.

### Video Script
Organizations often connect domains through trust relationships, so people from one can sign in to another. A trust applies only to authentication: the second domain agrees to believe the first one's verdict about who someone is. A two-way trust runs both directions. A transitive trust is the one to watch. If domain A trusts B, and B trusts C, then A ends up trusting C without ever having made that decision. You have inherited someone else's choices. That is why trusts should be deliberate, documented, and reviewed. And remember the boundary: a trust says who you are, not what you may touch. That is authorization, and it comes next.

### Key Terms
- Trust relationship: an agreement that one domain accepts another's authentication.
- Transitive trust: trust extended to any domain the trusted domain also trusts.

### Think About This
1. Draw three domains with a chain of trust. Which pair never agreed to trust each other?
2. How would you find out which transitive trusts exist in an environment?

**Source:** https://pages.nist.gov/800-63-4/sp800-63c.html

---

## Slide 13: Access Control

**Layout:** concept
**Image:** NEW: user, request, gate, resource

### Card content
- `kicker`: "ch11"
- `title`: "Access Control"
- `subhead`: "From who you are to what you may do"
- `section_kicker`: "AUTHORIZATION"
- `card_heading`: "Authentication is who. Authorization is what."
- `lead`: "Once identity is confirmed, the system checks whether it may use this resource."

### Bullets
- Three steps: authenticate, authorize, account.
- Authorization permits or denies each resource.
- Least privilege: only the rights the job needs.
- Separate steps let different methods combine.

### Video Script
Now the second question. After authentication, the system performs authorization: this person is confirmed, so may they open this file, run this program, reach this server? The classic framing is three steps, authentication, authorization, and accounting, usually called triple A. Accounting is the record that something happened. The principle that should guide every authorization decision is least privilege: give each person the minimum rights needed to do their job. When privileges are too broad, a stolen account does damage far beyond what the owner ever needed. Notice also that these are separate steps. A system can authenticate you one way and authorize you another, which is what lets different technologies combine.

### Key Terms
- Authorization: permitting or denying access to a specific resource.
- Accounting: recording what happened.
- Least privilege: the minimum rights and permissions required for authorized duties.

### Think About This
1. Name a time you were authenticated but not authorized. What did the system do?
2. Why does least privilege limit damage from a stolen account?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 14: Access Control Lists

**Layout:** concept
**Image:** NEW: a resource with a list of who may do what

### Card content
- `kicker`: "ch11"
- `title`: "Access Control Lists"
- `subhead`: "A list attached to the thing being protected"
- `section_kicker`: "AUTHORIZATION"
- `card_heading`: "An ACL names who may do what to a resource."
- `lead`: "The same idea appears on file systems, firewalls and the SSH authorized keys file."

### Bullets
- On a resource: users and their allowed actions.
- On a firewall: a rule set for traffic.
- Checked top to bottom, ending in deny-all.
- authorized_keys is an ACL of public keys.

### Video Script
An access control list is simply a list attached to something you want to protect, naming who may do what. On a file system, it lists users and the actions they are permitted. On a router or firewall, it is a rule set for traffic. Entries are checked from the top down, and good practice puts a deny-all rule at the very end, so anything not explicitly allowed is blocked. That is the same implicit deny idea you will meet again with firewalls. You will also meet one in the lab, in a form you might not expect. The S S H authorized keys file is an access control list. Every public key in it can authenticate as that user. Add a key and you have granted access. Remove one and you have taken it away.

### Key Terms
- Access control list: a list of users and their permitted actions on a resource.
- Implicit deny: anything not explicitly permitted is blocked.

### Think About This
1. Why does the order of entries in an A C L matter?
2. What would you check first if you suspected someone had added a key they should not have?

**Source:** https://man.openbsd.org/sshd

---

## Slide 15: DAC and MAC

**Layout:** two_column
**Image:** NEW: owner-decides vs label-decides

### Card content
- `kicker`: "ch11"
- `title`: "DAC and MAC"
- `subhead`: "Who gets to decide?"
- `left_kicker`: "OWNER DECIDES"
- `left_heading`: "Discretionary (D A C)"
- `right_kicker`: "LABELS DECIDE"
- `right_heading`: "Mandatory (M A C)"

### Left bullets
- The owner of a file sets its permissions.
- The owner can change them any time.
- The most common model, on both Unix and Windows.
- Flexible, but only as careful as each owner.

### Right bullets
- Information carries a sensitivity label.
- Users hold a clearance level.
- The system enforces the match. Owners cannot override it.
- Strict, used where information must be tightly controlled.

### Video Script
Two models, defined by who holds the decision. Discretionary access control, D A C, puts it in the owner's hands. You create a file, you decide who can read it, and you can change your mind tomorrow. That is how Unix and Windows file permissions work, and it is flexible, but it is only as careful as the people using it. Mandatory access control, M A C, takes the decision away from individuals. Information carries a sensitivity label, people carry a clearance, and the system enforces the match whether the owner likes it or not. It is rigid, which is the point. You will see it where leaking something has serious consequences.

### Key Terms
- Discretionary access control: the owner sets permissions on their own objects.
- Mandatory access control: access is decided by labels and clearances enforced by the system.

### Think About This
1. Why might a defense organization prefer M A C over D A C?
2. What is the main risk of D A C in an organization with careless users?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 16: RBAC and ABAC

**Layout:** two_column
**Image:** NEW: role-based vs attribute-based

### Card content
- `kicker`: "ch11"
- `title`: "RBAC and ABAC"
- `subhead`: "Roles and attributes"
- `left_kicker`: "BY JOB"
- `left_heading`: "Role-based (R B A C)"
- `right_kicker`: "BY CONTEXT"
- `right_heading`: "Attribute-based (A B A C)"

### Left bullets
- Permissions attach to roles, not people.
- Closest to how an organization is actually structured.
- Define the activities and resources first, then the roles.
- Rule-based control is a sibling: predefined rules, like permitted logon hours.

### Right bullets
- Decisions use attributes of the user, the resource and the environment.
- Policy can say things like time, location or department.
- Very flexible, and more complex to design and test.
- A newer approach than the classic models.

### Video Script
Role-based access control, R B A C, attaches permissions to roles. A person gets the rights of the job they hold, and when they change jobs, the access changes with them. It matches how organizations are actually structured, which is why it is so widely used. A caution on the acronym: there is also rule-based access control, which allows or denies by predefined rules, for example permitted logon hours. Different idea, same letters, so read the question carefully on the exam. Attribute-based access control, A B A C, goes further. The decision uses attributes of the user, of the resource, and of the environment, so a policy can say who, what, and under which conditions. It is powerful, and more work to design.

### Key Terms
- Role-based access control: managing access by the user's assigned role.
- Rule-based access control: allow or deny by predefined rules.
- Attribute-based access control: decisions from attributes of user, resource and environment.

### Think About This
1. Which model would handle "doctors can see records only while on shift and on site"?
2. How would R B A C change when someone moves from one department to another?

**Source:** https://csrc.nist.gov/pubs/sp/800/162/upd2/final

---

## Slide 17: Accounts Over Time

**Layout:** concept
**Image:** NEW: lifecycle ring, create, review, expire

### Card content
- `kicker`: "ch11"
- `title`: "Accounts Over Time"
- `subhead`: "Access is not set once and forgotten"
- `section_kicker`: "MAINTENANCE"
- `card_heading`: "Accounts need a full lifecycle."
- `lead`: "Most access problems are old accounts and permissions nobody revisited."

### Bullets
- Review in proportion to risk.
- The business decides access. Security verifies.
- Time limits and expiry control temporary access.
- Disabling keeps the account. Deleting removes it.

### Video Script
Access is not something you set once. People change jobs, contractors leave, projects end, and the permissions stay behind. So treat every account as having a lifecycle. Review accounts in proportion to their risk: administrators and shared accounts deserve a closer look than an ordinary user. And be clear on who owns the question. Deciding who should have access is a business decision. Security verifies that what exists matches it. Two tools help. Time-of-day restrictions limit when an account can be used, and expiration dates retire temporary accounts automatically. When an account is no longer needed, choose deliberately between disabling it, which keeps the account but makes it unusable, and deleting it, which is permanent.

### Key Terms
- Account maintenance: routine screening of an account's attributes and access.
- Account expiration: a set date after which an account is disabled.

### Think About This
1. Why might an organization disable an account instead of deleting it?
2. Who in your organization would decide that a contractor's access should end?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 18: Auditing and Review

**Layout:** concept
**Image:** NEW: log lines with one flagged

### Card content
- `kicker`: "ch11"
- `title`: "Auditing and Review"
- `subhead`: "Trust, then verify"
- `section_kicker`: "MAINTENANCE"
- `card_heading`: "If nobody reads the logs, they protect nothing."
- `lead`: "Auditing turns recorded activity into a way to catch misuse and mistakes."

### Bullets
- Review logs, with admin and root accounts first.
- Compare privileged activity to approved changes.
- Unapproved activity is the signal to investigate.
- Logs also reveal accounts that should not exist.

### Video Script
Everything so far creates records, and records only matter if someone reads them. Usage auditing is the examination of logs to see what accounts actually did. Put the most attention on administrator and root accounts, because they can change anything. A strong approach ties logs to change management: changes on production systems are approved in advance, and then you compare what privileged accounts did against that list. Whatever does not match an approved change is the thing to investigate. Done consistently, auditing also surfaces the quieter problems: dormant accounts, shared logins in use, access nobody can explain. Controls without review slowly drift out of date.

### Key Terms
- Usage auditing and review: examining logs to determine user activity.

### Think About This
1. What would you look for in the log of a root account?
2. How does approved change management make audit review faster?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 19: Defense in Depth

**Layout:** concept
**Image:** NEW: concentric layers around a data core

### Card content
- `kicker`: "ch11"
- `title`: "Defense in Depth"
- `subhead`: "No single control is enough"
- `section_kicker`: "LAYERING"
- `card_heading`: "Layer controls so one failure is not total."
- `lead`: "Every control here can fail. The goal is that no single failure is enough."

### Bullets
- Strong authentication, then a second factor.
- Least privilege and sensible groups and roles.
- Access control lists on the resources that matter.
- Auditing, so a failure is noticed rather than assumed.

### Video Script
Here is the idea that ties it all together. Every control we covered can fail. Passwords get stolen. Keys get left in the wrong folder. A role is set too broadly. So you layer them. Strong authentication, with a second factor on top. Least privilege so a compromised account can do limited harm. Access control lists on the things that matter most. And auditing so that when something does slip, somebody notices. In the lab, you will make a server require both a key and a password. That is defense in depth in miniature. A thief with only the key is stopped. A thief with only the password is stopped. The design does not assume any single control will hold.

### Key Terms
- Defense in depth: layering multiple controls so one failure does not mean total compromise.

### Think About This
1. Pick a system you rely on. List its layers. Which one would hurt most to lose?
2. Which layer in this deck would you add first to a weakly protected server?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 20: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch11"
- `title`: "How It Comes Together"
- `subhead`: "Identity, control, and upkeep"
- `lead`: "A well-run system answers three questions in order and keeps answering them as things change."

### Cards (label, heading, body)
1. `WHO` | Establish identity | Accounts that trace to one person, proved with more than one kind of factor.
2. `WHAT` | Limit what they can do | Least privilege through groups, roles, access control lists and the right access model.
3. `OVER TIME` | Keep it honest | Reviews, expirations and audits so access does not drift.

### Video Script
Let me put it in three questions. Who is this? You answer that with accounts that trace to a person and proof from more than one category. What can they do? You answer that with least privilege, delivered through groups, roles, access control lists, and the right access model for the sensitivity of the data. And is that still true next month? You answer that with reviews, expiration dates, and audits. Skip the third, and the first two slowly decay. Notice also that nothing here depends on a single clever tool. It is a handful of ordinary controls, each simple, working together.

### Key Terms
- Account lifecycle: creating, reviewing and retiring an account.

### Think About This
1. Which of the three questions does your own school account answer best?
2. Which one is most often neglected in organizations you know?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 21: Into the Lab

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ch11"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Lab 2.2 has you build key-based login and then harden it."
- `philo_body`: "You will generate S S H keys, see why permissions matter, set up the authorized keys file, and require a key and a password together."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 11
- `DISCORD` | Post in #module-2-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 2.2 you will generate your own S S H keys, see for yourself why permissions on a private key matter, set up the file that decides which keys may sign in, and then require a key and a password together. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. If you want to go deeper first, the reading is chapter eleven of the textbook. If you get stuck, post in the module two help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which part of this chapter do you most want to see working before you move on?
2. What would you check first if your key login failed?

**Source:** https://man.openbsd.org/sshd_config
