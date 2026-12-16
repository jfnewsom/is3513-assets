# M1-CH01 Slide Guide: Introduction and Security Trends

**Deck ID:** M1-CH01
**Title:** Module 1 • Chapter 1: Introduction and Security Trends
**Source structure:** Approved outline v1 (22 slides, one video)
**Source content:** John's 2022 CH01 deck (topics only); Lab 1.1 JSON (Kali Environment Setup) and Lab 1.2 JSON (Reconnaissance Tool Exploration)
**Target length:** about 15 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch01`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script (A P T, I T) so ElevenLabs reads the letters. Each slide has an `Image` line; NEW means a ChatGPT image is needed, and the prompts are in the companion file. Slide 13 is two-column, slide 21 is structure and slide 22 is support, none of which has an image slot. Source URLs are unverified from the build container and need a check before release.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 1 • Chapter 1: Introduction and Security Trends"

### Video Script
Welcome to Module 1, chapter one. Before we study a single defense, we need to know what we are defending against. Fifty years ago, most companies did not do business across a network. Today almost everything runs on one, and so does almost every kind of crime. This chapter maps the threat landscape: who attacks, why they attack, and how the field has learned to think about it. By the end, you will see that security is not a product you buy. It is a way of reasoning about people, systems, and risk.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: roadmap from threats to approaches

### Card content
- `kicker`: "ch01"
- `title`: "What This Deck Covers"
- `subhead`: "Know the problem first"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Who attacks, why, and how we think about it."
- `lead`: "This chapter maps the threat landscape before we study any defense."

### Bullets
- What computer security actually means.
- Where today's threats came from.
- Who the attackers are and what drives them.
- Approaches and ethics that frame the work.

### Video Script
Here is the map for this deck. First, definitions: what do we mean when we say a system is secure? Second, history, because every major incident in the last forty years taught the field something. Third, the attackers themselves, from curious beginners to nation-states, and what each of them wants. Then we look at how organizations reduce their exposure, how defenders reason about attacks, and the ethical line that separates this profession from the crimes it studies. That last piece matters more than it sounds, and we will come back to it before the lab.

### Key Terms
- Threat: a potential cause of harm to a system or its information.
- Attack surface: the points where an attacker can interact with a system.

### Think About This
1. Which kind of attacker worries you most for a school or a small business, and why?
2. What do you already do online that an attacker might find useful?

**Source:** https://www.cisa.gov/topics/cyber-threats-and-advisories

---

## Slide 3: The Computer Security Problem

**Layout:** concept
**Image:** NEW: connected world with a few red threat paths

### Card content
- `kicker`: "ch01"
- `title`: "The Computer Security Problem"
- `subhead`: "More connected, more exposed"
- `section_kicker`: "THE PROBLEM"
- `card_heading`: "Everything moved online, and so did the crime."
- `lead`: "Business, banking and daily life now depend on networks that attackers can reach."

### Bullets
- Commerce now runs across the Internet.
- Vast sums move through networks daily.
- There are many ways to attack a system.
- Identity theft touches almost everyone.

### Video Script
Start with the scale of the problem. Fifty years ago, companies did not conduct business across the Internet. Today millions of people perform online transactions every day, and companies depend on the network to operate at all. Vast amounts of money move over it, whether as bank transfers or a simple card purchase. That makes networks valuable, and valuable things attract theft. There are many different ways to attack computers and networks, and the criminal activity built on them keeps growing. Identity theft alone is so common that most people know someone it has happened to, and many have been a victim themselves.

### Key Terms
- Identity theft: using another person's identifying information to commit fraud.

### Think About This
1. Which of your own accounts would cause the most trouble if it were taken over?
2. Why does moving business online change the kind of crime that is possible?

**Source:** https://www.cisa.gov/topics/cyber-threats-and-advisories

---

## Slide 4: Defining Computer Security

**Layout:** concept
**Image:** NEW: a shield around data in three states

### Card content
- `kicker`: "ch01"
- `title`: "Defining Computer Security"
- `subhead`: "What does secure mean?"
- `section_kicker`: "DEFINITIONS"
- `card_heading`: "Secure means it does only what it should."
- `lead`: "The emphasis has moved from the computer to the information it holds."

### Bullets
- Secure: does what it should, and only that.
- Information is protected from unauthorized access.
- Data needs protection stored, processed, moved.
- Assurance adds knowing how well it is protected.

### Video Script
Computer security is harder to define than it sounds. A simple version says a computer is secure when it does what it is supposed to do, and only what it is supposed to do. But over time the emphasis shifted from the machine to the information on it. Information security means that information is protected from unauthorized access or alteration. And information lives in three states: it is stored, it is processed, and it moves between machines, and each state needs its own protection. Then there is a related term, information assurance. It covers not only protecting the information, but also knowing how much protection you have actually achieved.

### Key Terms
- Information security: protecting information from unauthorized access or alteration.
- Information assurance: protecting information and knowing the level of protection achieved.

### Think About This
1. Give an example of data being stored, processed and moved in one everyday task.
2. Why is knowing your level of protection different from having protection?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 5: Historical Security Incidents

**Layout:** concept
**Image:** NEW: timeline of incident markers growing in size

### Card content
- `kicker`: "ch01"
- `title`: "Historical Security Incidents"
- `subhead`: "The record so far"
- `section_kicker`: "HISTORY"
- `card_heading`: "Each incident taught the field something."
- `lead`: "Early cases showed the computer could be a target or a tool."

### Bullets
- Morris Worm, 1988: the first major worm.
- Melissa and Love Letter spread by e-mail.
- Code Red and Slammer spread across networks.
- Conficker and grid probes raised the stakes.

### Video Script
History helps because the same patterns keep coming back. Electronic crime falls into two broad groups: cases where the computer was the target, and cases where a computer was the tool, such as bank fraud. Viruses existed before 1988, but the Morris worm that November showed the whole world how fast code could spread across a network. In 1999 and 2000, Melissa and the Love Letter virus did the same through e-mail. Code Red and Slammer then spread across networks on their own. By 2008 and 2009, Conficker and probes against the U S electric power grid showed that the stakes were no longer just inconvenience. Each case is worth knowing by name.

### Key Terms
- Worm: malware that spreads on its own across a network.
- Virus: malware that attaches to other files and spreads when they are used.

### Think About This
1. What did e-mail change about how quickly malware could spread?
2. Why does it matter whether a computer was the target or the tool?

**Source:** https://www.cisa.gov/news-events/cybersecurity-advisories

---

## Slide 6: The Current Threat Environment

**Layout:** concept
**Image:** NEW: lone figures giving way to an organized group

### Card content
- `kicker`: "ch01"
- `title`: "The Current Threat Environment"
- `subhead`: "From 2009 onward"
- `section_kicker`: "THREATS TODAY"
- `card_heading`: "After 2009 the adversaries got organized."
- `lead`: "New actors came to deny service or to profit from stolen data."

### Bullets
- Advanced persistent threats work patiently.
- GhostNet, Aurora, Stuxnet: targeted campaigns.
- Data breaches became routine from 2013.
- Nation-state hacking became a regular feature.

### Video Script
Around 2009 the landscape changed. More organized criminals entered, and so did nation-states, and they wanted one of two things: to deny you the use of your systems, or to use your systems for financial gain, including stealing intellectual property or financial data. This is the era of the advanced persistent threat, or A P T. That means a well-resourced actor who gets in and stays. GhostNet, Operation Aurora, and the Stuxnet family are names from this period. Sony in 2011 and the Shamoon attack on Saudi Aramco in 2012 followed. From 2013, large data breaches and nation-state hacking stopped being headlines and started being routine.

### Key Terms
- Advanced persistent threat: a skilled, well-funded actor who gains access and maintains it over time.

### Think About This
1. Why would an attacker prefer to stay hidden rather than cause immediate damage?
2. What is the difference between denying use of a system and stealing from it?

**Source:** https://attack.mitre.org/groups/

---

## Slide 7: Viruses and Worms

**Layout:** concept
**Image:** NEW: a mass of generic malware tokens meeting a patched wall

### Card content
- `kicker`: "ch01"
- `title`: "Viruses and Worms"
- `subhead`: "The most common problem"
- `section_kicker`: "MALWARE"
- `card_heading`: "Most common, but the most defendable."
- `lead`: "Thousands exist, and good habits stop the largest share of them."

### Bullets
- Viruses and worms are the most common threat.
- Antivirus and patching stop most of them.
- They do not discriminate between targets.
- Writing malware and releasing it differ.

### Video Script
By sheer number, viruses and worms are the most common problem an organization faces, because literally thousands have been written and released. The good news is that antivirus software and system patching eliminate the largest portion of that threat. They are also nondiscriminating. They are not aimed at you in particular, and once released they are usually highly visible. There is an important distinction here. Your organization may be exposed because employees do not follow safe practices, but you generally will not have employees writing and releasing viruses. Writing malware and releasing it are different acts, and the debate about the ethics of the first one continues in the industry, while the second is simply illegal.

### Key Terms
- Nondiscriminating threat: one that spreads to whatever it can reach rather than to a chosen victim.

### Think About This
1. Why does patching stop so many attacks that are decades old?
2. Why is a visible attack in some ways easier to handle than a hidden one?

**Source:** https://www.cisa.gov/topics/cyber-threats-and-advisories

---

## Slide 8: Intruders and Their Skills

**Layout:** concept
**Image:** NEW: three tiers of attackers, skill rising

### Card content
- `kicker`: "ch01"
- `title`: "Intruders and Their Skills"
- `subhead`: "A wide range"
- `section_kicker`: "ATTACKERS"
- `card_heading`: "Skill varies, and patience wins."
- `lead`: "Real intrusion is slow work, not the movie version."

### Bullets
- Script kiddies run tools they did not write.
- Mid-level intruders script known exploits.
- Elite hackers find new vulnerabilities.
- Few reach the elite level.

### Video Script
Hacking, in the sense we mean here, is deliberately accessing systems without authorization, or exceeding the authority you were given. It does not look like the movies. Real intruders are extremely patient, and the work takes persistence and dogged determination. Skill varies widely. At the bottom are script kiddies, who lack the expertise to write their own scripts or find new vulnerabilities, so they run tools others built. Above them are people who can write scripts to exploit known vulnerabilities. At the top are the elite hackers, highly technical people who discover new flaws. Attacks by individuals or small groups fall into what we call the unstructured threat category: short in duration, small in number, little financial backing.

### Key Terms
- Script kiddie: an attacker who uses existing tools without understanding or building them.
- Unstructured threat: a short, small, lightly funded attack by an individual or small group.

### Think About This
1. Why is a script kiddie still dangerous even without skill?
2. What does patience give an attacker that raw skill does not?

**Source:** https://attack.mitre.org/

---

## Slide 9: Insiders

**Layout:** concept
**Image:** NEW: a figure already inside the walls with a key

### Card content
- `kicker`: "ch01"
- `title`: "Insiders"
- `subhead`: "Already inside"
- `section_kicker`: "ATTACKERS"
- `card_heading`: "Insiders start with access and knowledge."
- `lead`: "Many security professionals rank them above outside intruders."

### Bullets
- They know the systems and the safeguards.
- They can avoid detection more easily.
- They can cause immediate damage.
- Cleaners and contractors have physical access too.

### Video Script
Security professionals generally agree that insiders are more dangerous in many respects than outside intruders. They already have the access and the knowledge needed to cause immediate damage. They often know exactly what security systems are in place, which makes it easier to avoid detection. And remember that insider is a wider group than employees. Custodial crews, contractors, and others often have physical access to company facilities, and physical access is a powerful thing. When you design a control, ask what it does against someone who is already past the front door, because that is where an insider starts.

### Key Terms
- Insider: a person with legitimate access to an organization's systems or facilities.

### Think About This
1. Name three people with physical access to a building who are not employees.
2. Why does an insider's knowledge of security controls matter as much as their access?

**Source:** https://www.cisa.gov/topics/physical-security/insider-threat-mitigation

---

## Slide 10: Criminal Organizations

**Layout:** concept
**Image:** NEW: coordinated team with a funding pipeline

### Card content
- `kicker`: "ch01"
- `title`: "Criminal Organizations"
- `subhead`: "Crime with structure"
- `section_kicker`: "ATTACKERS"
- `card_heading`: "Organized crime brings planning and money."
- `lead`: "Online crime mirrors physical crime, with more structure behind it."

### Bullets
- More planning than lone attackers.
- Longer timelines and real financial backing.
- Structured threats, not opportunistic ones.
- Ransomware became a billion-dollar business.

### Video Script
Criminal activity on the Internet is basically no different from criminal activity in the physical world. The difference is the level of organization. Attacks by criminal organizations usually fall into the structured threat category, which is characterized by more planning, a longer period of activity, and more financial backing than a lone attacker has. Ransomware is the clearest example. It originated in the nineteen nineties, locks the victim's files until a ransom is paid, and grew into a criminal enterprise worth about a billion dollars. When you think about defense, remember that this attacker is running a business, and businesses respond to profit and cost.

### Key Terms
- Structured threat: an attack with greater planning, longer duration and more funding.
- Ransomware: malware that locks a victim's files until a ransom is paid.

### Think About This
1. Why might raising the cost of an attack protect you from a profit-driven attacker?
2. How is a criminal organization different from a lone attacker in what it can try?

**Source:** https://www.cisa.gov/stopransomware

---

## Slide 11: Nation-States and Information Warfare

**Layout:** concept
**Image:** NEW: national grid and infrastructure under pressure

### Card content
- `kicker`: "ch01"
- `title`: "Nation-States and Information Warfare"
- `subhead`: "The highest-resourced actors"
- `section_kicker`: "ATTACKERS"
- `card_heading`: "Nations prepare for years and fund heavily."
- `lead`: "Information warfare targets the systems an adversary depends on."

### Bullets
- Highly structured threats with years of prep.
- Military forces remain a key target.
- Critical infrastructure: power, water, finance.
- Ukraine's 2015 grid attack took a year to repair.

### Video Script
Many nations have developed some capability for information warfare, meaning warfare against the information and the information processing equipment an adversary uses. That is the highly structured threat category: preparation measured in years, tremendous financial backing, and a high level of organization. Military forces are still a key target, but so are critical infrastructures, the systems whose loss would have severe consequences for a nation: water, electricity, oil and gas, banking, and telecommunications. All of them depend on computer systems. In late December 2015, the electric grid in Ukraine was attacked, and full restoration took a year. That case is a reminder that the effects of these attacks can be physical.

### Key Terms
- Information warfare: warfare conducted against the information systems an adversary uses.
- Critical infrastructure: systems whose loss would have severe consequences for a nation.

### Think About This
1. Which critical infrastructure in your city would be hardest to do without for a week?
2. Why does a long preparation time make a nation-state attack harder to detect?

**Source:** https://www.cisa.gov/news-events/ics-alerts/ir-alert-h-16-056-01

---

## Slide 12: Brand-Name Attacks

**Layout:** concept
**Image:** NEW: abstract threat group badges as generic shapes

### Card content
- `kicker`: "ch01"
- `title`: "Brand-Name Attacks"
- `subhead`: "Named threats"
- `section_kicker`: "ATTACKERS"
- `card_heading`: "Names make threat groups easier to track."
- `lead`: "Researchers label campaigns and groups so everyone discusses the same thing."

### Bullets
- Researchers give threat groups memorable names.
- Fancy Bear, Cozy Bear, Lazarus, Sandworm.
- Names help teams share reports and warnings.
- A name is a label, not proof of who did it.

### Video Script
You will hear threat actors referred to by name, and it is worth knowing why. Security researchers assign names to groups and campaigns so that everyone is talking about the same thing. Fancy Bear, Cozy Bear, Lazarus Group, Sandworm, Equation Group, Comment Crew, even the loose collective called Anonymous. These names make reports shareable across companies and agencies. But be careful with them. A name is a label that researchers use for a pattern of activity. It is not proof of who sat at the keyboard, and attribution is one of the hardest and most disputed parts of this field. Use the names as vocabulary, and keep an open mind about the evidence behind them.

### Key Terms
- Attribution: identifying who is responsible for an attack.

### Think About This
1. Why might two vendors use different names for the same group?
2. What evidence would you need before blaming a specific nation for an attack?

**Source:** https://attack.mitre.org/groups/

---

## Slide 13: Internal vs External Threats

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch01"
- `title`: "Internal vs External Threats"
- `subhead`: "Where the attacker starts"
- `left_kicker`: "INTERNAL"
- `left_heading`: "Already inside"
- `right_kicker`: "EXTERNAL"
- `right_heading`: "Must get in first"

### Left bullets
- Already holds some legitimate access to systems.
- Knows how the organization really operates.
- Activity looks normal, so it is harder to spot.
- Often does more damage when it happens.

### Right bullets
- Must find a way to gain access first.
- Success depends on exposed systems and flaws.
- Perimeter defenses face these attackers first.
- Resources range from a lone beginner to a nation.

### Video Script
Everything so far can be sorted along one line: where does the attacker start? An internal attacker already has access to a system, some legitimate access at least, and knows how the organization works. Their activity looks like normal activity, which is why it is hard to catch. An external attacker needs to gain access first, so they depend on exposed systems and on flaws they can find. Neither is simply better or worse. They change which defenses matter. Perimeter controls are aimed at the external attacker. Monitoring, least privilege, and review are aimed at the internal one. A real defense needs both.

### Key Terms
- Internal threat: an attacker who already has some access to the system.
- External threat: an attacker who must first gain access.

### Think About This
1. Which defenses help against both kinds of attacker?
2. Can an external attacker become an internal one? How?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 14: Security Trends

**Layout:** concept
**Image:** NEW: mainframe evolving into a connected network

### Card content
- `kicker`: "ch01"
- `title`: "Security Trends"
- `subhead`: "How the field shifted"
- `section_kicker`: "TRENDS"
- `card_heading`: "Gain replaced notoriety as the motive."
- `lead`: "Attackers today want money, and the number of targets keeps growing."

### Bullets
- Mainframes gave way to connected small systems.
- Access can now come from anywhere on Earth.
- Attackers chase profit, not fame.
- Crime pays: many targets, big rewards.

### Video Script
Two big trends frame everything else. The first is the environment. Computing went from large mainframes to a highly interconnected network of smaller systems, and from a closed operating environment to one where access can come from almost anywhere on the planet. That is what makes the security professional's job so much harder. The second is the attacker. Thirty years ago, the typical intruder wanted notoriety. Today attackers are focused on gain. Computer attacks are used to steal and to commit fraud for money. Cybercrime is big business, partly because perpetrators are hard to catch, partly because the targets are numerous, and partly because the rewards beat robbing a local store.

### Key Terms
- Hacktivism: attacks carried out for political or social motives.

### Think About This
1. How does the profit motive change which systems get attacked first?
2. What would you do differently on a closed network versus an Internet-connected one?

**Source:** https://www.cisa.gov/topics/cyber-threats-and-advisories

---

## Slide 15: Targets and Attacks

**Layout:** concept
**Image:** NEW: crosshair on one target vs a net over many

### Card content
- `kicker`: "ch01"
- `title`: "Targets and Attacks"
- `subhead`: "Why this system?"
- `section_kicker`: "TARGETS"
- `card_heading`: "Targeted or opportunistic: the reason differs."
- `lead`: "Why a system is attacked changes how you defend it."

### Bullets
- Targeted: chosen for who the victim is.
- Opportunistic: chosen for the flaw it has.
- Targeted attacks take more time and effort.
- Opportunistic ones hunt for a known weakness.

### Video Script
There are two general reasons a particular system gets attacked. The first is that it was specifically targeted. The attacker chose the victim not for the hardware or software it runs, but for another reason, often a political or ethical one. A company that sells fur coats having its website defaced is an example, and so is an attack as part of a hacktivist campaign. The second is that the system is an opportunistic target. The attacker learned of a vulnerability and is simply looking for any organization that has it. They are not targeting you in particular, though they may be targeting your sector. Targeted attacks are harder and take more effort, which is why opportunistic attacks make up most of what you will see.

### Key Terms
- Targeted attack: an attack aimed at a specific victim for a chosen reason.
- Opportunistic attack: an attack on any victim that has a particular vulnerability.

### Think About This
1. Which kind of attack would patching your systems help prevent most?
2. Why might a small organization still be an opportunistic target?

**Source:** https://attack.mitre.org/

---

## Slide 16: Minimizing Avenues of Attack

**Layout:** concept
**Image:** NEW: attack surface shrinking, doors closing

### Card content
- `kicker`: "ch01"
- `title`: "Minimizing Avenues of Attack"
- `subhead`: "Shrink the surface"
- `section_kicker`: "DEFENSE"
- `card_heading`: "Patch what you run and remove what you do not."
- `lead`: "Two steps shrink the surface an attacker can reach."

### Bullets
- Install all operating system and app patches.
- Harden the system by limiting its services.
- Fewer running services means fewer entry points.
- Unpatched old flaws still cause many attacks.

### Video Script
There are many parts to a solid defense, but two of them are about limiting an attacker's avenues of attack. The first step is to make sure every patch for the operating system and the applications is installed. A surprising number of successful attacks still use old vulnerabilities that a patch fixed long ago. The second step is system hardening, which means limiting what is running. Every service you leave on is another way in, and a system with only the services it needs has fewer doors to guard. None of this is glamorous, and it is not clever. But if you do only two things, these are the two, and they are exactly what you will use in the lab.

### Key Terms
- Patch: a software update that fixes a known flaw.
- System hardening: reducing a system's services and settings to only what is needed.

### Think About This
1. List three services a typical laptop runs that you may never use.
2. Why do old attacks keep working years after a fix is available?

**Source:** https://csrc.nist.gov/pubs/sp/800/123/final

---

## Slide 17: Approaches to Computer Security

**Layout:** concept
**Image:** NEW: three layers and a chain of attack steps

### Card content
- `kicker`: "ch01"
- `title`: "Approaches to Computer Security"
- `subhead`: "Three ideas and a model"
- `section_kicker`: "APPROACHES"
- `card_heading`: "Three approaches and one model of the attacker."
- `lead`: "Correctness, isolation and obfuscation each reduce risk differently."

### Bullets
- Correctness: patched, configured, up to date.
- Isolation: access control and physical security.
- Obfuscation: hide whether the attack worked.
- Kill chain: the steps an attack follows.

### Video Script
Defenders use a handful of approaches again and again. Correctness means making sure a system is entirely up to date, with all patches installed and proper security controls in place. That alone goes a long way toward minimizing risk. Isolation means protecting a system from unauthorized use through access control and physical security. Obfuscation means making it difficult for an adversary to know when they have succeeded. And then there is a way of thinking about the attacker rather than the defense: the cyberattack kill chain, a step-by-step process that attacks follow to reach their results on a victim system. If you know the steps, you can look for ways to break the chain at each one.

### Key Terms
- Kill chain: the step-by-step process an attack follows to achieve its result.
- Obfuscation: making it hard for an adversary to tell whether an attack succeeded.

### Think About This
1. Which approach is easiest to start doing today on your own computer?
2. How could breaking one step in the kill chain stop the whole attack?

**Source:** https://attack.mitre.org/

---

## Slide 18: Ethics in Security Work

**Layout:** concept
**Image:** NEW: balance scale with a handshake

### Card content
- `kicker`: "ch01"
- `title`: "Ethics in Security Work"
- `subhead`: "Trust is the job"
- `section_kicker`: "ETHICS"
- `card_heading`: "Trust is the foundation of the people side."
- `lead`: "Security staff keep secrets that could harm the organization if revealed."

### Bullets
- Ethics: moral principles that guide behavior.
- Security work depends on trusting people.
- A code of ethics states shared expectations.
- It clarifies responsibilities for everyone.

### Video Script
Ethics is commonly defined as a set of moral principles that guides an individual's or a group's behavior. It matters in this field more than most, because security work frequently means trusting people to keep secrets that could harm the organization if they got out. Trust is a foundational element on the people side of security. And trust is built on a code of ethics, a norm that lets everyone understand what is expected and who is responsible for what. When you work as a security professional, you will be given access to things most people never see. The code you hold yourself to is what makes that access safe to give.

### Key Terms
- Ethics: a set of moral principles that guides behavior.
- Code of ethics: a shared norm describing expected conduct and responsibilities.

### Think About This
1. What secrets would a security analyst see that a typical employee does not?
2. Why is a written code of ethics better than an assumed one?

**Source:** https://www.isc2.org/ethics

---

## Slide 19: Authorization Is the Line

**Layout:** concept
**Image:** NEW: a gate with a signed permission scroll

### Card content
- `kicker`: "ch01"
- `title`: "Authorization Is the Line"
- `subhead`: "Skills are neutral, permission is not"
- `section_kicker`: "ETHICS"
- `card_heading`: "The same skills are legal only with permission."
- `lead`: "Hacking means accessing systems without authorization, or exceeding it."

### Bullets
- Without permission, it is a crime.
- Exceeding granted access counts as well.
- In this course you scan only listed targets.
- Written scope protects you and the client.

### Video Script
This is the most important slide in the deck. The definition of hacking, in the sense we are using it, is accessing systems without authorization, or exceeding the authority you were given. The skills of a penetration tester and the skills of a criminal are largely the same. What separates them is permission. Scanning a system you do not have permission to test can be illegal, even if you mean no harm, and even if you never touch anything. So in this course, you will test only the targets the assignment tells you to, and nothing else. In a professional engagement, the written scope plays that role. It protects the client, and it protects you.

### Key Terms
- Authorization: explicit permission to access or test a system.
- Scope: the written list of what you may and may not test.

### Think About This
1. Why is good intent not a defense for scanning a system you do not own?
2. What belongs in a written scope for a security test?

**Source:** https://www.justice.gov/criminal/criminal-ccips

---

## Slide 20: Reading Threat Reports

**Layout:** concept
**Image:** NEW: three report stacks for three audiences

### Card content
- `kicker`: "ch01"
- `title`: "Reading Threat Reports"
- `subhead`: "Intelligence you can use"
- `section_kicker`: "INTELLIGENCE"
- `card_heading`: "Three kinds of report, three audiences."
- `lead`: "Threat intelligence is actionable information about attackers and their tools."

### Bullets
- Strategic: broad trends for nontechnical readers.
- Tactical: attacker methods for technical readers.
- Operational: details of specific campaigns.
- OSINT gathers intelligence from public sources.

### Video Script
Defenders do not have to guess what attackers are doing, because a great deal of it is reported. Threat intelligence is actionable information about malicious actors and their tools, and it comes in three levels. Strategic intelligence covers broader trends, usually meant for a nontechnical audience such as managers. Tactical intelligence outlines the tactics, techniques, and procedures of threat actors for a more technical audience. Operational intelligence gives technical details about specific attacks and campaigns. And organizations also gather it themselves through open source intelligence, or O S I N T: news articles, blogs, government reports, and other public sources. As an analyst you will read these reports constantly, so learn which kind you are holding.

### Key Terms
- Threat intelligence: actionable information about malicious actors and their tools.
- Open source intelligence: intelligence collected from publicly available sources.

### Think About This
1. Which level of report would you give a chief executive, and why?
2. What is one public source you could use to learn about a current threat?

**Source:** https://www.cisa.gov/topics/cyber-threats-and-advisories

---

## Slide 21: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch01"
- `title`: "How It Comes Together"
- `subhead`: "Attacker, target, approach"
- `lead`: "Every security question starts by sorting out the same three things."

### Cards (label, heading, body)
1. `WHO` | Know the attacker | Skill, motive and starting access, from script kiddie to nation-state.
2. `WHY` | Know the reason | Targeted for who you are, or opportunistic for a flaw you carry.
3. `WHAT` | Choose the response | Patch, harden, isolate, and act only with authorization.

### Video Script
Let me put the chapter in three questions. Who is attacking? A beginner, an insider, a criminal organization, or a nation, each with different skill, money, and access. Why this system? Because of who you are, or because of a flaw you happen to have. And what do you do about it? You shrink the surface by patching and hardening, you isolate what matters, you read the reports so you know what is coming, and you do all of it inside the line of authorization. Everything else in this course is detail on one of those three questions.

### Key Terms
- Threat model: a description of who might attack, why, and how.

### Think About This
1. Which of the three questions do you find hardest to answer for your own computer?
2. Which is most often skipped by organizations you know?

**Source:** https://www.cisa.gov/topics/cyber-threats-and-advisories

---

## Slide 22: Into the Lab

**Layout:** support
**Image:** none

### Card content
- `kicker`: "ch01"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Labs 1.1 and 1.2 build your toolkit, then use it."
- `philo_body`: "You will set up your Kali environment and Docker, then run reconnaissance tools against targets you are authorized to test."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapters 1 and 2
- `DISCORD` | Post in #module-1-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go build something. In Lab 1.1 you will set up your own Kali Linux environment and install Docker, and verify that everything works. In Lab 1.2 you will use that environment to run reconnaissance tools against targets you are authorized to test. Remember the line we drew a few minutes ago. If it is not listed in the assignment, it is not yours to scan. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. The reading is chapters one and two of the textbook. If you get stuck, post in the module one help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which tool in the lab are you most curious to see work?
2. What will you check first if your environment does not start?

**Source:** https://www.kali.org/docs/
