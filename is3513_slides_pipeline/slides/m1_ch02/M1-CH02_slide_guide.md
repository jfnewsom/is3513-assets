# M1-CH02 Slide Guide: General Security Concepts

**Deck ID:** M1-CH02
**Title:** Module 1 • Chapter 2: General Security Concepts
**Source structure:** Approved outline v1 (24 slides, one video), with two adjustments: the old deck has no job rotation or weakest-link material, so slides 18 and 19 use the deck's own topics (complete mediation and shared mechanisms; trust, isolation and boundaries), and psychological acceptability moves to slide 22.
**Source content:** John's 2022 CH02 deck (topics only); Lab 1.1 JSON (Kali Environment Setup) and Lab 1.2 JSON (Reconnaissance Tool Exploration)
**Target length:** about 16 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch02`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script (C I A, I D S) so ElevenLabs reads the letters. Each slide has an `Image` line; NEW means a ChatGPT image is needed, and the prompts are in the companion file. Slide 21 is two-column, slide 23 is structure and slide 24 is support, none of which has an image slot. Source URLs are unverified from the build container and need a check before release.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 1 • Chapter 2: General Security Concepts"

### Video Script
Welcome back to Module 1, chapter two. Chapter one told you who attacks and why. This chapter gives you the thinking that defenders use in return. We start with the vocabulary, because the media and the profession use the same words differently. Then we cover the goals security is trying to reach, the principles that guide how we design toward them, and the formal models behind real access control. Almost everything you meet later in this course, from firewalls to encryption, is an application of what is in this one chapter.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: roadmap from goals to principles to models

### Card content
- `kicker`: "ch02"
- `title`: "What This Deck Covers"
- `subhead`: "Goals, principles, models"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Goals, principles and models, in that order."
- `lead`: "This chapter gives you the vocabulary every later chapter uses."

### Bullets
- The terms the field uses, and misuses.
- What security is trying to achieve.
- Principles that guide every design choice.
- Formal models behind real access control.

### Video Script
Here is the plan. First, terminology, so that when you say hacker or cybersecurity, you know exactly what you mean. Second, the goals: what are we actually trying to achieve when we say secure? Third, two ways of organizing a security program, the operational model and a national framework. Fourth, the design principles that experienced practitioners reach for again and again. And last, the formal models that turn those ideas into rules a system can enforce. Think of it as three layers: what you want, how you design for it, and how a machine proves it is following the rules.

### Key Terms
- Security principle: a general design rule that guides how a system is protected.
- Security model: a formal description of rules for controlling access.

### Think About This
1. Which security word do you use most often, and could you define it precisely?
2. Why might a formal model be more reliable than good intentions?

**Source:** https://www.nist.gov/cyberframework

---

## Slide 3: Basic Security Terminology

**Layout:** concept
**Image:** NEW: a word map splitting one term into two meanings

### Card content
- `kicker`: "ch02"
- `title`: "Basic Security Terminology"
- `subhead`: "Words that shifted"
- `section_kicker`: "TERMS"
- `card_heading`: "Hacker once meant expert, not criminal."
- `lead`: "The media's usage and the profession's usage do not always match."

### Bullets
- Hacker once meant a deep technical expert.
- Today it means unauthorized access.
- Cracker and cracking mean the same thing.
- Phreaking: attacking telephone company systems.

### Video Script
Start with the word you hear most. Hacking is used constantly in the media. A hacker was once someone you turned to when you had a problem and needed extreme technical expertise. Today, the word is more often used for people who try to gain unauthorized access to computer systems or networks. You may also hear the terms cracker and cracking, which mean the same thing as that second sense. There is also an older word worth knowing, phreaking. It means hacking the systems and computers that a telephone company uses to run its network. The history matters because the same word can be a compliment in one room and an accusation in another. In this course, we will say what we mean.

### Key Terms
- Hacker: today, a person who attempts unauthorized access to systems or networks.
- Phreaking: attacking the systems that a telephone company uses to operate.

### Think About This
1. Why might a security professional call themselves a hacker with pride?
2. When is it better to avoid the word and name the exact activity?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 4: Security Basics

**Layout:** concept
**Image:** NEW: concentric scopes: device, network, data

### Card content
- `kicker`: "ch02"
- `title`: "Security Basics"
- `subhead`: "Four related terms"
- `section_kicker`: "TERMS"
- `card_heading`: "Security covers machines, networks and data."
- `lead`: "Each term focuses on a different thing being protected."

### Bullets
- Computer security: methods for a secure system.
- Network security: connected devices as one.
- Information security: the data itself is the focus.
- Cybersecurity: systems available when wanted.

### Video Script
Four terms are used loosely, so let us pin them down. Computer security covers the methods used to make a single system secure, and it must address authentication and access controls. Network security widens the view to multiple computers and devices that connect together. Information security and information assurance move the focus onto the data itself, and assurance refers to the availability of systems and information. Cybersecurity is the broader term for the field, concerned with having systems and information available when we want them. There is also C O M S E C, communications security, which deals with the security of telecommunication systems. They overlap, but the focus differs: machine, network, data, or the whole field.

### Key Terms
- Network security: protection of multiple computers and devices that connect together.
- COMSEC: communications security, protecting telecommunication systems.

### Think About This
1. Which term best describes protecting a hospital's patient records, and why?
2. How does protecting one computer differ from protecting a network of them?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 5: The CIA of Security

**Layout:** concept
**Image:** NEW: three pillars supporting a shield

### Card content
- `kicker`: "ch02"
- `title`: "The CIA of Security"
- `subhead`: "The three core goals"
- `section_kicker`: "GOALS"
- `card_heading`: "Three goals sit under almost every control."
- `lead`: "Confidentiality, integrity and availability: ask which one a control serves."

### Bullets
- Confidentiality: only authorized people can view.
- Integrity: only authorized people can change.
- Availability: usable when the user needs it.
- Attacks usually target at least one of the three.

### Video Script
If you remember one idea from this chapter, make it the C I A triad. Confidentiality ensures that only individuals with the authority to view a piece of information may do so. Integrity deals with creating and modifying data: only authorized individuals should ever be able to create, change, or delete information. Availability ensures that the data, or the system itself, is available when an authorized user wants it. Notice that these three can pull against each other. Locking something down more tightly can reduce availability. Opening it up can reduce confidentiality. Whenever you look at a control, ask which of the three it protects, and what it might cost the other two.

### Key Terms
- Confidentiality: only authorized individuals may view information.
- Integrity: only authorized individuals may create or change information.
- Availability: data and systems are usable when authorized users want them.

### Think About This
1. Give an example of a control that improves confidentiality but harms availability.
2. Which of the three would a ransomware attack hit hardest?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 6: Beyond CIA

**Layout:** concept
**Image:** NEW: two extra pillars added to the triad

### Card content
- `kicker`: "ch02"
- `title`: "Beyond CIA"
- `subhead`: "Two more goals"
- `section_kicker`: "GOALS"
- `card_heading`: "Two more goals complete the picture."
- `lead`: "Authentication and nonrepudiation extend the triad to people and messages."

### Bullets
- Authentication: the person is who they claim.
- Nonrepudiation: sender cannot deny sending.
- Auditability: a control can be verified working.
- Keeping bad actors out is not enough alone.

### Video Script
Two goals are often added to the triad. Authentication tries to ensure that an individual is who they claim to be. Nonrepudiation deals with the ability to verify that a message was sent and received, and that the sender can be identified and verified, so a sender cannot later deny having sent it. There is also a more recent emphasis on systems assurance, and with it the idea of auditability: can you check that a control is actually functioning properly? An older way of thinking, sometimes called the fortress model, tried to keep the bad guys out and called it done. That is no longer considered enough, and the next few slides explain why.

### Key Terms
- Authentication: ensuring a person is who they claim to be.
- Nonrepudiation: the ability to verify a message's sender so it cannot be denied.
- Auditability: whether a control can be verified to be working.

### Think About This
1. Why does a digital signature support nonrepudiation?
2. How would you prove a control was working to an auditor?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 7: The Operational Model

**Layout:** concept
**Image:** NEW: three linked parts: prevent, detect, respond

### Card content
- `kicker`: "ch02"
- `title`: "The Operational Model"
- `subhead`: "Why prevention is not enough"
- `section_kicker`: "MODELS"
- `card_heading`: "Prevention alone always eventually fails."
- `lead`: "Somebody always finds a way around a safeguard, so plan for that."

### Bullets
- Protection = prevention + (detection + response).
- Every technique fits at least one part.
- Time-based security races detection against attack.
- Prevention was once treated as the whole job.

### Video Script
For many years, protection was equated with prevention, and that does not hold up, because somebody always seems to find a way around a safeguard. The operational model of computer security accounts for that with a simple equation: protection equals prevention, plus detection, plus response. Every security technique or technology falls into at least one of those three parts. The idea behind time-based security is that the time your prevention holds has to be longer than the time it takes you to detect and respond. If an attacker needs ten minutes to get through and you need an hour to notice, you lose. If you notice in two minutes, you win.

### Key Terms
- Operational model: protection equals prevention plus detection plus response.
- Time-based security: protection must outlast the time needed to detect and respond.

### Think About This
1. Which part of the model is missing from a house with a lock and no alarm?
2. How could you shorten your own detection time on a home network?

**Source:** https://www.nist.gov/cyberframework

---

## Slide 8: Technologies in the Operational Model

**Layout:** concept
**Image:** NEW: three groups of tool icons sorted by function

### Card content
- `kicker`: "ch02"
- `title`: "Technologies in the Operational Model"
- `subhead`: "Sort the tools"
- `section_kicker`: "MODELS"
- `card_heading`: "Each tool belongs to a part of the model."
- `lead`: "Sorting tools into prevention, detection and response shows the gaps."

### Bullets
- Prevention: firewalls, encryption, access controls.
- Detection: logs and intrusion detection systems.
- Response: backups, incident handling, forensics.
- A missing part leaves a blind spot.

### Video Script
Let us put real technology on the model. Prevention covers things like firewalls, encryption, and access controls, anything meant to stop an attack from happening. Detection covers the tools that notice something has gone wrong, such as logs and intrusion detection systems, or I D S. Response covers what you do when it has: restoring from backups, handling the incident, and analyzing what happened. A useful exercise is to take your own network or organization and sort what you have into those three columns. Almost always, one column is thin. Most organizations over-invest in prevention and under-invest in detection and response, and that is exactly where an attacker hopes to find them.

### Key Terms
- Intrusion detection system: a tool that watches for signs of an attack.

### Think About This
1. Sort five security tools you have used into the three parts of the model.
2. Which part of the model is usually weakest for a small business?

**Source:** https://www.nist.gov/cyberframework

---

## Slide 9: Cybersecurity Framework Model

**Layout:** concept
**Image:** NEW: five connected functions in a loop

### Card content
- `kicker`: "ch02"
- `title`: "Cybersecurity Framework Model"
- `subhead`: "A national yardstick"
- `section_kicker`: "MODELS"
- `card_heading`: "Five functions organize a security program."
- `lead`: "The framework aligns management practice with existing standards."

### Bullets
- Identify what you have and what is at risk.
- Protect with safeguards and training.
- Detect events as they happen.
- Respond, then recover and restore service.

### Video Script
The Framework for Improving Critical Infrastructure Cybersecurity, published by N I S T, gives organizations a common vocabulary and a way to line up management practice with existing standards and guidelines. Its purpose is to complement risk management, not replace it. The textbook describes five core functions: identify, protect, detect, respond, and recover. Notice how well it lines up with the operational model, with identify and recover added at either end. The framework also has tiers, which describe how mature an organization's practices are. One note for your own reading: newer versions of the framework add a sixth function, govern, so check which version a report is using.

### Key Terms
- Cybersecurity Framework: a N I S T framework of five core functions for managing security risk.
- Tiers: levels describing how mature an organization's security practices are.

### Think About This
1. Which function would a small clinic probably handle worst?
2. How does recover differ from respond?

**Source:** https://www.nist.gov/cyberframework

---

## Slide 10: Security Tenets

**Layout:** concept
**Image:** NEW: three gears: session, exception, configuration

### Card content
- `kicker`: "ch02"
- `title`: "Security Tenets"
- `subhead`: "Three management habits"
- `section_kicker`: "TENETS"
- `card_heading`: "Sessions, exceptions and configuration matter."
- `lead`: "Three management tenets keep systems predictable."

### Bullets
- Sessions: authenticate once, then track the ID.
- Exceptions: handle failures safely.
- Exceptions can be nontechnical as well.
- Configuration management keeps systems consistent.

### Video Script
Three tenets keep systems predictable. Session management is the set of activities used to establish a communication channel between two parties. An application authenticates the user once and then ascribes later activity to that user, usually through a session ID known to both sides. That is how web applications preserve state across what would otherwise be separate, anonymous clicks. Exception management deals with changes to normal processing: a system has to handle an error condition and recover, or fail and be recovered by separate action. Exceptions can also be nontechnical, such as a business decision that needs to bypass a normal policy. And configuration management is the design and operation of the elements of a system so that it runs in its proper environment.

### Key Terms
- Session management: activities used to establish and maintain a communication channel.
- Exception management: handling changes to normal processing.
- Configuration management: ensuring a system's elements are set up and maintained correctly.

### Think About This
1. What could go wrong if a session ID is guessed by someone else?
2. Why is an undocumented exception to policy risky?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 11: Security Approaches

**Layout:** concept
**Image:** NEW: a host and a network, protected separately and together

### Card content
- `kicker`: "ch02"
- `title`: "Security Approaches"
- `subhead`: "Host, network, or both"
- `section_kicker`: "APPROACHES"
- `card_heading`: "Protect the host, the network, or both."
- `lead`: "A mature organization uses host and network security together."

### Bullets
- Ignoring security leaves only minimal defaults.
- Host security: each computer protects itself.
- Network security: control access from outside.
- Combine both so each covers the other's gaps.

### Video Script
There are a few ways to approach protecting a system. The worst is to ignore security and rely on whatever minimal protection comes with the device. Host security takes a granular view: it focuses on protecting each computer and device individually, so each one protects itself. Without network security, though, there is a high probability of introducing or overlooking vulnerabilities. Network security places the emphasis on controlling access to internal computers from external entities, through devices such as routers, firewalls, authentication hardware and software, encryption, and intrusion detection systems. A mature organization combines the two in a complementary way, so that a failure at the host is caught at the network, and the reverse.

### Key Terms
- Host security: protecting each computer or device individually.
- Network security: controlling access to internal systems through network devices.

### Think About This
1. Which approach protects a laptop that is used at a coffee shop?
2. Why can a network firewall not replace host protection?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 12: Principle: Least Privilege

**Layout:** concept
**Image:** NEW: a key that opens only one door out of many

### Card content
- `kicker`: "ch02"
- `title`: "Principle: Least Privilege"
- `subhead`: "The minimum needed"
- `section_kicker`: "PRINCIPLES"
- `card_heading`: "Give only the rights a task requires."
- `lead`: "Limiting privilege limits the harm any one account can cause."

### Bullets
- Applies to users, applications and processes.
- Fewer rights means less damage if abused.
- Trust relationships need a specific reason.
- Programs should run in the narrowest context.

### Video Script
The first principle is least privilege. A subject, whether a user, an application, or a process, should have only the necessary rights and privileges to perform its task, with no additional permissions. The reasoning is simple. By limiting an object's privilege, you limit the amount of harm that can be caused if it is misused, whether by mistake or by an attacker who has taken it over. The same idea applies to trust: trust relationships should be created for specific reasons, and the security context in which an application runs should be limited to what the program needs. When you are tempted to give someone administrator rights just to make a problem go away, this is the principle you are breaking.

### Key Terms
- Least privilege: a subject should have only the rights needed to do its task.
- Subject: a user, application or process that acts on objects.

### Think About This
1. What rights does a web server process really need?
2. What is the cost of giving everyone administrator access?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 13: Principles: Separation and Diversity

**Layout:** concept
**Image:** NEW: two keys required for one lock; varied layer colors

### Card content
- `kicker`: "ch02"
- `title`: "Principles: Separation and Diversity"
- `subhead`: "Checks and balances"
- `section_kicker`: "PRINCIPLES"
- `card_heading`: "Split the power and vary the defenses."
- `lead`: "No single person or single kind of defense should decide everything."

### Bullets
- Separation of privilege: use more than one fact.
- Separation of duties: more than one person.
- Cost: extra time and money for the checks.
- Diversity: dissimilar layers fail in different ways.

### Video Script
Two principles work on the idea of not trusting a single point. Separation of privilege says a protection mechanism should use more than one piece of information to make an access decision. Separation of duties applies the same idea to people: more than one individual needs to be involved in a sensitive task. That provides checks and balances, and it applies to physical environments as well as network and host security. The chief drawback is cost, in time and money, because it requires more than one individual when a single person could do the work. Diversity of defense complements it. If your layers are all the same kind, an attacker who beats one beats all of them. Make them dissimilar.

### Key Terms
- Separation of duties: requiring more than one person to complete a sensitive task.
- Diversity of defense: using dissimilar security layers so one flaw does not defeat all.

### Think About This
1. Where have you seen two people required to approve one action?
2. What is the downside of using the same product for every layer?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 14: Principle: Defense in Depth

**Layout:** concept
**Image:** NEW: layered rings around a core asset

### Card content
- `kicker`: "ch02"
- `title`: "Principle: Defense in Depth"
- `subhead`: "Layers"
- `section_kicker`: "PRINCIPLES"
- `card_heading`: "Many different layers beat one strong wall."
- `lead`: "Layered security gives attackers several different problems to solve."

### Bullets
- Use multiple, different defense mechanisms.
- Different layers have different points of failure.
- Networks should be layered the same way.
- Layers include physical, network and host.

### Video Script
Defense in depth is the principle most often quoted in this field. It is the use of multiple, different defense mechanisms with the goal of improving the defensive response to an attack. Another name for it is layered security. By using defenses that differ, with different points of failure, a system becomes stronger. The same applies to a network: it should use a layered architecture rather than a single hard shell. Think of a data center. There is a fence, a locked door, a badge reader, a locked rack, a host firewall, and an account system, and nobody thinks any one of them is enough. The goal is not to make any single layer perfect. It is to make sure that one failure is not the end of the story.

### Key Terms
- Defense in depth: using multiple, different defenses so that one failure is not fatal.
- Layered security: another name for defense in depth.

### Think About This
1. List four layers between the Internet and a database server.
2. What happens to a layered design when every layer shares the same weakness?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 15: Principles: Fail Safe, Keep It Simple

**Layout:** concept
**Image:** NEW: a broken switch dropping to a safe lock; a simple machine

### Card content
- `kicker`: "ch02"
- `title`: "Principles: Fail Safe, Keep It Simple"
- `subhead`: "When things break, and when they grow"
- `section_kicker`: "PRINCIPLES"
- `card_heading`: "Fail to a safe state, and keep it simple."
- `lead`: "Simple mechanisms are easier to verify and harder to break."

### Bullets
- Fail-safe defaults: failure lands in a safe state.
- Economy of mechanism: choose simple solutions.
- Disable every nonessential service and protocol.
- Deciding what is nonessential is hard.

### Video Script
Two principles about what happens when things break and what gets built. Fail-safe defaults says that when something fails, it should fail to a safe state. If a door lock loses power, which way should it go? The answer depends on whether you are protecting a vault or an exit, and a good designer decides on purpose. Economy of mechanism, the keep-it-simple principle, says to use simple solutions when available. The protection mechanism should be small and straightforward. A practical example is the number of services allowed to run: disable everything nonessential. Be honest about the difficulty, though. Deciding what is nonessential is the hard part, because something always depends on something you were about to turn off.

### Key Terms
- Fail-safe defaults: when a system fails, it should fail to a safe state.
- Economy of mechanism: protection mechanisms should be small and simple.

### Think About This
1. Should a data center's electronic door fail open or closed, and why?
2. Why does a smaller mechanism tend to have fewer bugs?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 16: Principles: Open Design, Obscurity

**Layout:** concept
**Image:** NEW: an open blueprint beside a hidden, fragile box

### Card content
- `kicker`: "ch02"
- `title`: "Principles: Open Design, Obscurity"
- `subhead`: "Secrets versus designs"
- `section_kicker`: "PRINCIPLES"
- `card_heading`: "Security should not depend on a secret design."
- `lead`: "Hiding something is not the same as protecting it."

### Bullets
- Open design: the mechanism can be public.
- Cryptography proved this principle over decades.
- Obscurity: protect something by hiding it.
- Obscurity alone is considered a poor approach.

### Video Script
Open design holds that the protection of an object should not rely upon the secrecy of the protection mechanism itself. This has been proven for a long time in cryptography. The algorithms are public, and the security rests on keeping the keys secret. Compare that with security through obscurity, which treats a system as safe because its protections are confusing or are thought not to be generally known. It protects something by hiding it, and that is considered a poor approach. Once the secret leaks, there is nothing left. That does not mean you publish every detail of your network. It means you never let a hidden detail be the only thing between an attacker and your data.

### Key Terms
- Open design: protection should not depend on secrecy of the mechanism.
- Security through obscurity: relying on hiding something as the protection.

### Think About This
1. Why do public cryptographic algorithms get stronger over time?
2. When is hiding a detail helpful, and when is it a mistake?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 17: Principle: Implicit Deny

**Layout:** concept
**Image:** NEW: a closed gate with a narrow approved path

### Card content
- `kicker`: "ch02"
- `title`: "Principle: Implicit Deny"
- `subhead`: "Default to no"
- `section_kicker`: "PRINCIPLES"
- `card_heading`: "Deny by default, permit by exception."
- `lead`: "The alternative, allow unless forbidden, fails when rules are missed."

### Bullets
- Access requires explicit permission.
- Applies to both authorization and access.
- The opposite allows anything not forbidden.
- Firewall rules and file permissions use it.

### Video Script
Implicit deny is the default-deny version of fail-safe defaults, and it is so important that it gets its own slide. Deny access by default, and grant access only when explicit permission exists. It applies to situations involving both authorization and access. The alternative is to allow access unless a specific rule forbids it, and that approach has a weakness: you have to think of every bad thing in advance. Miss one, and it is allowed. With implicit deny, the thing you did not think of is blocked until you decide otherwise. You will see this in firewall rule sets, in file permissions, and in cloud access policies. The final rule in a good rule set is almost always deny everything else.

### Key Terms
- Implicit deny: access is denied unless it is explicitly permitted.

### Think About This
1. What happens to a new service on a network that allows unless forbidden?
2. Why is the last rule in a firewall usually deny all?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 18: Principles: Complete Mediation and Shared Mechanisms

**Layout:** concept
**Image:** NEW: every request passing a single checkpoint; separate lanes

### Card content
- `kicker`: "ch02"
- `title`: "Complete Mediation and Shared Mechanisms"
- `subhead`: "No shortcuts, no shared paths"
- `section_kicker`: "PRINCIPLES"
- `card_heading`: "Check every request, and do not share paths."
- `lead`: "Two principles that close quiet gaps in a design."

### Bullets
- Complete mediation: verify every request.
- Cached permission checks speed things up.
- Caching also opens the door to permission errors.
- Least common mechanism: avoid shared access paths.

### Video Script
Two quieter principles. Complete mediation says every request should be verified, and that every operation should go through the protection mechanism. There is a performance temptation: check permissions once, cache the result, and reuse it. That can increase speed, but it opens the door to permission errors, because the world may have changed since the first check. Least common mechanism says that the mechanisms used to access resources should be dedicated, not shared. Sharing allows a potential crossover between channels, and that results in a protection failure. Sandboxing, virtual machines, and giving each process its own copy of a shared library are all ways to put this principle to work, and you will see them again in later modules.

### Key Terms
- Complete mediation: every request must be checked by the protection mechanism.
- Least common mechanism: access mechanisms should be dedicated, not shared.

### Think About This
1. What could go wrong if a permission is checked only at login?
2. Why is a virtual machine an example of not sharing a mechanism?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 19: Principles: Trust, Isolation and Boundaries

**Layout:** concept
**Image:** NEW: zones with boundaries and a marked outer surface

### Card content
- `kicker`: "ch02"
- `title`: "Trust, Isolation and Boundaries"
- `subhead`: "Where trust starts and stops"
- `section_kicker`: "PRINCIPLES"
- `card_heading`: "Know where trust starts and stops."
- `lead`: "Boundaries mark where one trust level meets another."

### Bullets
- Trust: knowing how a party will react.
- Trust boundaries surround each trust level.
- Attack surface: where outside input reaches you.
- Isolation keeps items from interfering.

### Video Script
Last in the list of principles, trust and its boundaries. Trust is understanding how a party will react to a given stimulus. A trust boundary is a logical boundary that surrounds a specific trust level in a system. An attack surface is another name for the boundary around a system where external inputs can interact with it, and it is exactly what you tried to shrink in chapter one. Two supporting ideas help. Isolation means separating items so they cannot interfere with each other. Encapsulation is when a higher level protocol carries a lower level one inside its data portion. Whenever you draw a system, mark the boundaries, and ask what crosses each of them.

### Key Terms
- Trust boundary: a logical boundary around a specific trust level in a system.
- Encapsulation: a higher-level protocol carrying a lower-level protocol in its data portion.

### Think About This
1. Where is the trust boundary between your laptop and the Internet?
2. What would you want checked each time data crosses that boundary?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 20: Formal Security Models

**Layout:** concept
**Image:** NEW: a rulebook with two families branching

### Card content
- `kicker`: "ch02"
- `title`: "Formal Security Models"
- `subhead`: "Rules a system can enforce"
- `section_kicker`: "MODELS"
- `card_heading`: "Models turn principles into enforceable rules."
- `lead`: "Formal models describe exactly who may read or write what."

### Bullets
- Models come in two families.
- Confidentiality: Bell-LaPadula, Brewer-Nash.
- Integrity: Biba, Clark-Wilson.
- Operating systems implement these ideas.

### Video Script
Principles are guidance. A formal model is a precise set of rules that a system can actually enforce. Models fall into two families, depending on what they protect. Confidentiality models, the Bell-LaPadula model and the Brewer-Nash model, are about keeping information from the wrong readers. Integrity models, the Biba model and the Clark-Wilson model, emphasize integrity rather than confidentiality and keep data from the wrong writers. You are not expected to build one of these. You are expected to recognize them by name and by their central rule, because they appear in operating systems, in military and financial systems, and in the exam. The next slide compares the two families side by side.

### Key Terms
- Formal security model: a precise set of rules a system can enforce for access control.

### Think About This
1. Why would a military system and a bank need different kinds of models?
2. What is the difference between protecting readers and protecting writers?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 21: Confidentiality vs Integrity Models

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch02"
- `title`: "Confidentiality vs Integrity Models"
- `subhead`: "Which direction information may flow"
- `left_kicker`: "KEEP SECRETS"
- `left_heading`: "Confidentiality models"
- `right_kicker`: "KEEP DATA TRUSTWORTHY"
- `right_heading`: "Integrity models"

### Left bullets
- Bell-LaPadula: no read up, no write down.
- Uses both mandatory and discretionary controls.
- Brewer-Nash: rules based on conflicts of interest.
- Also called the Chinese Wall model.

### Right bullets
- Biba: integrity levels; no write up, no read down.
- Clark-Wilson: transactions are the basis for rules.
- Constrained data items get integrity controls.
- Verification and transformation processes enforce them.

### Video Script
Here are the four models side by side. The Bell-LaPadula model protects confidentiality in operating systems. Its two rules are the simple security rule, no read up, and the star property, no write down. In other words, you cannot read above your clearance, and you cannot write information down to a lower level. The Brewer-Nash model, also called the Chinese Wall model, controls read and write access using conflict-of-interest rules, so a consultant who has seen one client's data cannot reach a competitor's. On the integrity side, Biba works with integrity levels. Clark-Wilson uses transactions as the basis for its rules, with constrained data items under integrity controls, and processes that verify and transform them.

### Key Terms
- Bell-LaPadula model: a confidentiality model with no read up and no write down.
- Biba model: an integrity model based on integrity levels.
- Clark-Wilson model: an integrity model built on transactions and constrained data items.

### Think About This
1. Why must a model like Brewer-Nash change what you can see after you read something?
2. Which model suits a banking system better, and why?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 22: Putting Principles to Work

**Layout:** concept
**Image:** NEW: balance scale weighing usability against strict control

### Card content
- `kicker`: "ch02"
- `title`: "Putting Principles to Work"
- `subhead`: "Principles pull against each other"
- `section_kicker`: "APPLICATION"
- `card_heading`: "Principles often pull against each other."
- `lead`: "Real designs trade one principle off against another."

### Bullets
- Acceptability: users bypass hard controls.
- Strict controls can cost time and money.
- Pick the principle that fits the risk.
- Test a design: which principle does it break?

### Video Script
The last principle is the one technical people tend to forget. Psychological acceptability is about users accepting your security measures. If a measure is perceived to impede a user's work, a natural consequence is that the user bypasses it. The best control in the world fails if people route around it. That ties together everything in this chapter. Least privilege costs convenience. Separation of duties costs time. Defense in depth costs money. So when you evaluate a design, do not ask whether it follows every principle. Ask which ones it trades away, why, and whether the risk is worth it. A useful habit is to take any system and name the principle it violates most.

### Key Terms
- Psychological acceptability: users must accept security measures or they will bypass them.

### Think About This
1. Describe a security rule you have worked around, and why.
2. Which principle would you trade away first on a small budget, and what is the risk?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 23: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch02"
- `title`: "How It Comes Together"
- `subhead`: "Goals, principles, models"
- `lead`: "A sound design starts with goals, follows principles, and can be checked against a model."

### Cards (label, heading, body)
1. `GOALS` | Decide what to protect | Confidentiality, integrity, availability, plus authentication and nonrepudiation.
2. `PRINCIPLES` | Design with habits that work | Least privilege, layers, deny by default, simple mechanisms, open design.
3. `MODELS` | Make the rules enforceable | Bell-LaPadula, Brewer-Nash, Biba and Clark-Wilson turn ideas into rules.

### Video Script
Let me put the chapter in three words. Goals: what you are trying to protect, and which of the C I A goals matters most in this case. Principles: the habits of design that experienced people reach for, least privilege, layers, deny by default, simple mechanisms, open designs. And models: the formal rules that let a system enforce all of that without relying on anyone's good intentions. And wrapped around all three is the operational model: prevention, detection, and response, because no design is perfect. If you can describe a system in those terms, you can reason about almost anything we study from here on.

### Key Terms
- Security design: choosing goals, applying principles and enforcing rules together.

### Think About This
1. Which of the three is the hardest to explain to a nontechnical manager?
2. How would you describe your school's login system in goals, principles and models?

**Source:** https://www.nist.gov/cyberframework

---

## Slide 24: Into the Lab

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ch02"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Labs 1.1 and 1.2 give you the attacker's view."
- `philo_body`: "You will build your environment, then see how much a scan can learn about a system, which is these principles seen from the other side."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapters 1 and 2
- `DISCORD` | Post in #module-1-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 1.1 you will set up your own Kali Linux environment and Docker. In Lab 1.2 you will use it to run reconnaissance tools against authorized targets and see what a system gives away. As you work, keep the principles in mind. Every open service you find is a place where least privilege, simplicity, or deny by default was not applied. That is the attacker's view of this chapter, and it is the best way to understand why the principles exist. The reading is chapters one and two of the textbook. If you get stuck, post in the module one help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which principle do you expect a scan to show was ignored?
2. What will you do first if a tool in the lab fails to run?

**Source:** https://www.kali.org/docs/
