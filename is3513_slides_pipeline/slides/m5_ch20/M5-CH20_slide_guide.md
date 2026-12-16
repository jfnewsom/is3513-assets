# M5-CH20 Slide Guide: Risk Management

**Deck ID:** M5-CH20
**Title:** Module 5 • Chapter 20: Risk Management
**Source structure:** Approved outline (41 slides, one video, merged); content from the 2022 CH20 deck
**Target length:** about 28 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch20`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Source URLs are unverified from the build container and need a check before release.

---


## Slide 1: Risk Management

**Layout:** title
**Image:** none (this layout has no image slot)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 5 • Chapter 20: Risk Management"

### Video Script
Welcome to the last chapter deck of the course. Everything you have learned so far, the devices, the attacks, the defenses, the tools, serves one purpose: helping an organization decide what to protect, how much to spend protecting it, and what to leave alone. That decision process is risk management. It is not a technical subject. It is a decision subject, and it is where a security analyst stops being a technician and starts being an adviser. In this chapter you will learn the vocabulary, a few models, how to rate risk with words and with numbers, and how testing feeds the picture. In Lab 5.1 you will put it into practice by scoring findings and ranking them for a client.

### Key Terms
- None.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "What This Deck Covers"
- `subhead`: "From vocabulary to decisions"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Risk vocabulary, models, calculation and testing."
- `lead`: "The goal is a defensible decision about what to fix first."

### Bullets
- The terms: asset, threat, vulnerability, impact.
- Controls, mitigation and business impact.
- Models, and rating risk with words or numbers.
- Testing that feeds the risk picture.

### Video Script
This deck builds from the ground up. We start with the vocabulary, because risk management is full of terms that sound alike. Then we look at the process, who owns risk, and the controls that reduce it. Next comes business impact analysis, which tells you what must keep running. After that, mitigation strategies and the day-to-day processes that support them. Then risk models, qualitative and quantitative assessment, and the calculations behind annual loss. We finish with testing, cost-effectiveness, and best practices. Keep one question in mind throughout: what decision does this help someone make?

### Key Terms
- Risk management: the process of identifying, assessing and treating risk.

### Think About This
1. What decision would a business owner want from a security analyst?
2. Why is risk management a decision subject, not only a technical one?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 3: An Overview of Risk Management

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "An Overview of Risk Management"
- `subhead`: "Why it matters"
- `section_kicker`: "FOUNDATIONS"
- `card_heading`: "You cannot protect everything equally."
- `lead`: "Risk management decides where limited effort goes."

### Bullets
- Resources are limited, and threats are many.
- Risk management ranks what to protect first.
- It balances cost against loss.
- Good decisions can be explained and defended.

### Video Script
No organization can protect everything equally. Time, money, and people are limited, and the list of possible threats is long. Risk management is how an organization decides where to put its effort. It identifies what could go wrong, weighs how likely and how costly each problem would be, and chooses what to do about it. The key idea is balance. Spending a million dollars to protect something worth ten thousand is a bad decision, and so is spending nothing to protect something the business cannot survive losing. A good risk decision is one you can explain and defend to someone who is paying for it.

### Key Terms
- Risk: the possibility of suffering harm or loss.

### Think About This
1. Why not protect everything as much as possible?
2. What makes a risk decision defensible?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 4: A Worked Example

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "A Worked Example"
- `subhead`: "A bank example"
- `section_kicker`: "FOUNDATIONS"
- `card_heading`: "Banks price risk into their capital rules."
- `lead`: "Better controls can cut the capital charge dramatically."

### Bullets
- The Basel Committee set a global framework.
- It applied a flat 8 percent capital charge.
- The charge varies with controls in place.
- Strong procedures: 0.37 percent. Poor: 45 percent.

### Video Script
A good example of risk management at scale comes from international banking. The Basel Committee on Banking Supervision created a basic global framework for managing market and credit risk. It set a flat eight percent capital charge for banks to cover their risks, and then adjusted that charge based on the risk mitigation procedures and controls in place. A bank with strong procedures could see a charge as low as point three seven percent, while a bank with poor procedures could face forty-five percent. The lesson is that controls have a measurable value. Better controls do not only feel safer, they change what the risk costs.

### Key Terms
- Capital charge: money a bank must hold in reserve against its risks.

### Think About This
1. Why would regulators reward strong controls?
2. What does this example show about the value of controls?

**Source:** https://www.bis.org/publ/bcbs128.htm
**Source note:** The 8 percent charge and the 0.37 and 45 percent figures come from the textbook. The BIS page does not state them, so they are not independently verified.

---

## Slide 5: Vocabulary: Assets and Threats

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Vocabulary: Assets and Threats"
- `subhead`: "The terms"
- `section_kicker`: "VOCABULARY"
- `card_heading`: "Four words, and they are not interchangeable."
- `lead`: "An asset, a threat, a threat actor and a vulnerability."

### Bullets
- Asset: a resource or information the business needs.
- Threat: an event that could harm an asset.
- Threat actor and vector: who, and by what path.
- Vulnerability: a weakness a threat can exploit.

### Video Script
Let us fix the vocabulary. An asset is any resource or information an organization needs to conduct its business. A threat is any circumstance or event with the potential to cause harm to an asset. The threat actor is the entity behind the threat, and the threat vector is the method used to carry it out. For example, malware is a threat, and a watering-hole attack is the vector that delivers it. A vulnerability is any characteristic of an asset that a threat can exploit to cause harm. Notice how they chain together. An actor uses a vector to exploit a vulnerability in an asset. Break any link and the harm does not happen.

### Key Terms
- Threat vector: the path or method used to carry out a threat.
- Vulnerability: a weakness that can be exploited.

### Think About This
1. Name the asset, threat and vulnerability in a stolen laptop.
2. Which link in the chain is cheapest to break?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 6: Vocabulary: Likelihood and Impact

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Vocabulary: Likelihood and Impact"
- `subhead`: "The terms"
- `section_kicker`: "VOCABULARY"
- `card_heading`: "Risk is likelihood combined with impact."
- `lead`: "Controls are what reduce either one."

### Bullets
- Likelihood: how often it is expected to occur.
- Impact: the loss when a threat succeeds.
- Control: a measure that detects or prevents.
- Also called a countermeasure or safeguard.

### Video Script
Three more terms complete the set. Likelihood, or probability, is how often an event is expected to occur. Impact is the loss or harm that results when a threat exploits a vulnerability. Risk is the combination of the two, because something very likely but harmless and something catastrophic but nearly impossible are different problems from something both likely and costly. A control is a measure taken to detect, prevent, or reduce the risk from a threat. You will also hear it called a countermeasure or a safeguard. To mitigate a risk means to take action either to reduce the likelihood of a threat occurring, or to reduce the impact if it does.

### Key Terms
- Impact: the loss or harm resulting when a threat exploits a vulnerability.
- Mitigate: reduce likelihood or impact.

### Think About This
1. Which is worse, a likely small loss or an unlikely huge one?
2. How does a control change likelihood or impact?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 7: What Is Risk Management

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "What Is Risk Management"
- `subhead`: "The process"
- `section_kicker`: "PROCESS"
- `card_heading`: "It asks what can go wrong, and what to do."
- `lead`: "It is continuous, not a one-time report."

### Bullets
- Identify threats, vulnerabilities and impacts.
- Decide which risks are important enough to treat.
- Choose countermeasures, if any, by asset value.
- Repeat, because the environment keeps changing.

### Video Script
Several respected sources define risk management in similar ways. The Software Engineering Institute describes continuous risk management as a disciplined environment for proactive decision making: assess continuously what could go wrong, decide which risks are important to deal with, and implement strategies to deal with them. The auditors' association ISACA describes it as identifying vulnerabilities and threats and deciding what countermeasures, if any, to take to reduce risk to an acceptable level, based on the value of the asset to the organization. Notice the phrase if any. Sometimes the right answer is to do nothing. And notice continuous. The work is never finished, because the environment keeps changing.

### Key Terms
- Acceptable risk: the level of risk an organization is willing to live with.

### Think About This
1. When might doing nothing be the right decision?
2. Why must risk management be continuous?

**Source:** https://www.sei.cmu.edu/library/continuous-risk-management-guidebook/
**Source note:** The SEI page supports the continuous risk management idea. The ISACA definition is from the textbook and has no link.

---

## Slide 8: Risk Management Culture

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Risk Management Culture"
- `subhead`: "Who owns risk"
- `section_kicker`: "PROCESS"
- `card_heading`: "Culture decides whether the process is followed."
- `lead`: "Senior management sets the tone."

### Bullets
- Every organization has a culture around risk.
- Senior management usually sets and drives it.
- Culture affects what others actually do.
- Policy fails if leaders ignore it.

### Video Script
Every organization has a culture, and that culture is frequently set and driven by the activities of senior management. The risk culture of an organization affects the actions taken by everyone else. If leaders take risk seriously, document decisions, and fund controls, staff follow. If leaders bypass the rules, so will staff, and the best written policy becomes decoration. This matters to you as an analyst, because your recommendations only work if someone with authority will own them. When you report a risk, you are also asking someone to accept responsibility for a decision. Knowing who that person is, and what they care about, is part of the job.

### Key Terms
- Risk owner: the person accountable for a risk decision.

### Think About This
1. How can an analyst tell whether an organization takes risk seriously?
2. Who should own the decision to accept a risk?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 9: Security Controls

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Security Controls"
- `subhead`: "Types of controls"
- `section_kicker`: "CONTROLS"
- `card_heading`: "Controls are the mechanisms that reduce risk."
- `lead`: "They are grouped by purpose and by form."

### Bullets
- Purpose: deterrent, preventive, detective.
- Purpose: corrective and compensating.
- Form: technical, administrative, physical.
- Chosen to protect the CIA of data.

### Video Script
Security controls are the mechanisms used to minimize exposure to risk and mitigate the effects of loss. The security team chooses controls to achieve the security objectives, using the attributes of confidentiality, integrity, and availability. Controls can be grouped by purpose. Deterrent controls discourage an attack. Preventive controls stop it. Detective controls notice it happening. Corrective controls repair the damage. Compensating controls make up for a missing or weak control. They can also be grouped by form. Technical controls are things like firewalls and encryption. Administrative controls are policies and procedures. Physical controls are locks and fences. A strong design mixes them.

### Key Terms
- Preventive control: a control that stops an event from happening.
- Compensating control: an alternative control that makes up for a gap.

### Think About This
1. Give one example of a preventive and a detective control for the same asset.
2. Why mix technical, administrative and physical controls?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 10: Business Risks

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Business Risks"
- `subhead`: "Examples"
- `section_kicker`: "RISK TYPES"
- `card_heading`: "Risk is often split into business and technology."
- `lead`: "Technology risk is a subset of business risk."

### Bullets
- No list can identify every risk.
- Treasury, revenue and contract management.
- Fraud, environmental and regulatory risk.
- Business continuity is a risk area too.

### Video Script
No comprehensive identification of every risk in a business is possible. In today's technology-dependent environment, risk is often divided simply into business risk and technology risk, with technology risk being a subset of the first. Business risk includes treasury management, the handling of bonds, currencies, and other holdings. It includes revenue management, contract management with customers and vendors, and fraud, which is deliberate deception for personal gain. It includes environmental risk, regulatory risk from new or existing rules, and business continuity, the ability to recover and restore functions after a disaster. As a security analyst, your work sits inside this larger picture. The business cares about outcomes, not tools.

### Key Terms
- Business continuity: the ability to keep or restore operations after a disruption.

### Think About This
1. Which business risk could a security failure trigger?
2. Why does the business care about outcomes more than tools?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 11: Technology Risks

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Technology Risks"
- `subhead`: "Examples"
- `section_kicker`: "RISK TYPES"
- `card_heading`: "Technology risk covers how systems are run."
- `lead`: "Each area can fail in its own way."

### Bullets
- Security and privacy of confidential information.
- IT operations and control effectiveness.
- Testing, reliability and performance.
- Asset, project and change management.

### Video Script
Technology risk breaks down into areas of its own. Security and privacy covers protecting personal and confidential information. Information technology operations covers the day-to-day running of systems. Business systems control and effectiveness covers the manual and automated controls that safeguard company assets. There is also continuity, the technology and processes used after a disaster, and information systems testing, which concerns how systems are tested before and during use. Reliability and performance risk covers meeting agreed measures. Asset management covers safeguarding physical equipment, project risk covers managing technology projects, and change management covers configurations and changes. Most of what you assess in the lab lives in these areas.

### Key Terms
- Technology risk: risk arising from the use and operation of information technology.

### Think About This
1. Which technology risk area is the lab closest to?
2. How is reliability a risk and not only a quality issue?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 12: Business Impact Analysis

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Business Impact Analysis"
- `subhead`: "The idea"
- `section_kicker`: "IMPACT"
- `card_heading`: "A BIA shows what losing a function would mean."
- `lead`: "It starts from the business, not the technology."

### Bullets
- A document built around sources of risk.
- Outlines what loss of a critical function means.
- Records the steps taken to reduce the risk.
- Drives which defenses get the most effort.

### Video Script
A business impact analysis, or B I A, is a document created by working through questions about the sources of risk and the steps taken to reduce them. It outlines what the loss of any critical function will mean to the organization. The point is to start from the business and work toward the technology, not the other way around. A B I A answers questions such as: if this system goes down for an hour, a day, or a week, what happens? Who is affected? What does it cost? The answers tell you which systems deserve the most protection and the fastest recovery, and they give your recommendations a business reason.

### Key Terms
- BIA: business impact analysis, a study of the effect of losing critical functions.

### Think About This
1. What would a day without e-mail cost a small company?
2. Why start with the business and not the technology?

**Source:** https://www.ready.gov/business/planning/impact-analysis

---

## Slide 13: Mission-Essential Functions

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Mission-Essential Functions"
- `subhead`: "What must keep running"
- `section_kicker`: "IMPACT"
- `card_heading`: "Some functions are the mission itself."
- `lead`: "Protect those first, and spend the most there."

### Bullets
- Mission-essential functions affect the mission.
- Failure or error harms the mission.
- Separate them from other business functions.
- Most effort goes where the mission is at stake.

### Video Script
It is important to separate mission-essential functions from other business functions. A mission-essential function is one that, if it does not occur or is performed improperly, directly affects the mission of the organization. Identifying these functions is vital for risk management for a simple reason: this is where you spend the majority of your effort. A hospital can live without a working vending machine for a day, but not without its patient records or its life-support monitors. Not everything is equally important, and pretending it is just spreads protection too thin. Knowing which functions are essential is what lets you put the strongest controls in the right places.

### Key Terms
- Mission-essential function: a function whose failure directly affects the mission.

### Think About This
1. Which functions at your university are mission-essential?
2. What happens if everything is treated as equally important?

**Source:** https://www.ready.gov/business/planning/impact-analysis

---

## Slide 14: Critical Systems and Single Points of Failure

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Critical Systems and Single Points of Failure"
- `subhead`: "Dependencies"
- `section_kicker`: "IMPACT"
- `card_heading`: "Behind each essential function is a system."
- `lead`: "Find the systems and the single points of failure."

### Bullets
- Identify systems and data supporting each function.
- Prioritize defenses to match the risk.
- A single point of failure can stop a system.
- Management should hear about each one.

### Video Script
Part of identifying mission-essential functions is identifying the systems and data that support them. That lets the security team prioritize defenses in proportion to the risk. Within those systems, look for single points of failure. A single point of failure is any aspect that, if triggered, could result in failure of the system. For mission-essential systems, these need to be called to management's attention with a full explanation of the risk and costs. Sometimes it is not possible or practical to remove a single point of failure, and that is acceptable, as long as everyone understands the situation and the resulting risk. Hidden dependencies are what turn small failures into large ones.

### Key Terms
- Single point of failure: a component whose failure stops the whole system.

### Think About This
1. What is a single point of failure in a home network?
2. Why must management be told about the ones that cannot be fixed?

**Source:** https://security.cms.gov/posts/understanding-and-avoiding-single-points-failure-spof

---

## Slide 15: Measuring Impact

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Measuring Impact"
- `subhead`: "What loss looks like"
- `section_kicker`: "IMPACT"
- `card_heading`: "Impact is the cost of a risk that comes true."
- `lead`: "It can fall on people, property, money or reputation."

### Bullets
- Risk is the chance of a plan not working.
- Impact is the cost of a realized risk.
- Life, property, safety, finance and reputation.
- Different risk levels produce different impacts.

### Video Script
Risk is the chance of something not working as planned. Impact is the cost associated with a risk that actually happens. Impact comes in many forms. It can be harm to human life, as in injury or death, loss of property, loss of safety, financial loss, or loss of reputation. Different levels of risk lead to different levels of impact. Some of these are easy to measure, and some are not. A dollar figure for stolen equipment is straightforward. The value of lost customer trust is much harder to pin down. When you describe impact to a client, name the type of loss as well as the size, because different people care about different kinds.

### Key Terms
- Tangible impact: loss that can be measured directly, such as money.
- Intangible impact: loss that is hard to measure, such as reputation.

### Think About This
1. Which impact type is hardest to put a number on?
2. How would you describe impact to a non-technical manager?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 16: Risk Mitigation Strategies

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Risk Mitigation Strategies"
- `subhead`: "Accept, avoid, transfer, mitigate"
- `section_kicker`: "TREATMENT"
- `card_heading`: "Once a risk is understood, choose a response."
- `lead`: "There are four common ways to respond."

### Bullets
- Mitigate: reduce likelihood or impact.
- Avoid: stop doing the risky thing.
- Transfer: share the risk, such as by insurance.
- Accept: live with the risk on purpose.

### Video Script
Risk mitigation strategies are the action plans developed after a thorough evaluation of the possible threats, hazards, and risks. They focus on reducing the effects of threats and hazards. In practice there are four common responses. You can mitigate, which means adding controls to reduce likelihood or impact. You can avoid the risk by not doing the risky activity at all. You can transfer the risk, by buying insurance or contracting with a provider who takes responsibility. Or you can accept the risk, deliberately and with approval, because treating it costs more than it is worth. Accepting a risk is a decision, not a failure, as long as the person with authority makes it knowingly.

### Key Terms
- Risk transfer: shifting some of the risk to another party, such as an insurer.
- Risk acceptance: knowingly choosing to live with a risk.

### Think About This
1. When is accepting a risk the right choice?
2. What is the difference between avoiding and mitigating a risk?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 17: Change Management

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Change Management"
- `subhead`: "Controlled change"
- `section_kicker`: "OPERATIONS"
- `card_heading`: "Uncontrolled change is its own risk."
- `lead`: "Approved changes keep systems predictable."

### Bullets
- Change management takes the whole-system view.
- Configuration management covers component detail.
- A change control board approves production changes.
- Configuration control allows only approved changes.

### Video Script
Change management has its roots in systems engineering and takes the overall view of system components and processes. Configuration management is a lower-level subset that deals with the actual configuration of components. A normal enterprise has a change control board that approves all production changes and makes sure the procedures are followed before a change reaches a system. Configuration control is the process of controlling changes to items that have been baselined, and it makes sure only approved changes to a baseline are implemented. When change is controlled, managers are better informed, assets are used properly, and the organization avoids downtime from installing unapproved changes. Many outages and security holes begin as someone's good intention.

### Key Terms
- Baseline: an approved reference configuration.
- Change control board: a group that approves changes to production systems.

### Think About This
1. Why can a helpful unapproved change cause an outage?
2. What does a baseline let you detect?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 18: Incident Management

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Incident Management"
- `subhead`: "When it goes wrong"
- `section_kicker`: "OPERATIONS"
- `card_heading`: "An incident response method is itself a control."
- `lead`: "Plan before the incident, not during it."

### Bullets
- A key risk mitigation strategy.
- Defined roles, steps and communication.
- Reduces damage and recovery time.
- Practiced and improved after each event.

### Video Script
When an incident occurs, having an incident response methodology is a key risk mitigation strategy. Prevention will not stop everything, so an organization needs a plan for when something gets through. A good plan defines who is in charge, what the steps are, how to communicate, and how to preserve evidence. The goal is to reduce damage and shorten recovery. The plan also has to be practiced, and improved after each real event, because a plan nobody has rehearsed fails when the pressure is on. In risk terms, incident response mostly reduces impact. It does little to stop the event, but it can make the difference between a bad day and a business-ending one.

### Key Terms
- Incident response: the process of detecting, containing and recovering from a security incident.

### Think About This
1. Which part of risk does incident response mainly reduce?
2. Why rehearse a plan before it is needed?

**Source:** https://csrc.nist.gov/pubs/sp/800/61/r3/final

---

## Slide 19: User Rights and Permissions Reviews

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "User Rights and Permissions Reviews"
- `subhead`: "Access drift"
- `section_kicker`: "OPERATIONS"
- `card_heading`: "Access reviews are a powerful, fragile control."
- `lead`: "The control only works if the list stays current."

### Bullets
- Reviews of users and their rights are powerful.
- Strength depends on keeping them current.
- Hard to maintain in all but small organizations.
- Periodic audits help keep the list accurate.

### Video Script
User rights and permissions reviews are one of the more powerful security controls. But the strength of the control depends on keeping it up to date and properly maintained. In anything bigger than the smallest enterprise, making sure the list of users and their rights is complete and current is a challenging task. People change jobs, accumulate access, and leave without anyone removing it. That drift is a real risk, because old accounts and extra rights are what attackers and insiders use. A compensating control that helps is a set of periodic audits of the user base and associated permissions. Review who has access, ask whether they still need it, and remove what they do not.

### Key Terms
- Least privilege: giving users only the access they need.
- Access drift: accumulation of unneeded access over time.

### Think About This
1. Why do rights accumulate as people change jobs?
2. How often should access be reviewed?

**Source:** https://csrc.nist.gov/glossary/term/least_privilege

---

## Slide 20: Data Loss or Theft

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Data Loss or Theft"
- `subhead`: "The common impact"
- `section_kicker`: "OPERATIONS"
- `card_heading`: "Data is the main target of most attackers."
- `lead`: "Loss can be theft, or it can be accident."

### Bullets
- Data value varies, and so does the risk.
- Hardware failure and operator error lose data too.
- Backups give the ultimate protection against loss.
- Minimize, protect and segment to resist theft.

### Video Script
Data is the primary target of most attackers, and the value of data varies, so some data is more valuable and more at risk. Data can also be lost without any attacker, through hardware failure, operator error, and system errors. Whatever the cause, an organization can take action to limit the effect, and backups lead the list, because they provide the ultimate protection against loss. To prevent theft, controls include data minimization, which is simply not storing what you do not need. If data must be stored and has value, technologies such as data loss prevention can help. Simple controls such as firewalls and network segmentation make theft harder. Backups answer loss, and minimization and segmentation answer theft.

### Key Terms
- Data minimization: not collecting or storing data that is not needed.

### Think About This
1. What data would hurt most if stolen from a university?
2. Why are backups the best answer to accidental loss?

**Source:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

---

## Slide 21: Risk Management Models

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Risk Management Models"
- `subhead`: "Why use a model"
- `section_kicker`: "MODELS"
- `card_heading`: "A model gives the process an order."
- `lead`: "The concepts are the same across models."

### Bullets
- Concepts are fundamentally the same everywhere.
- Models organize the phases of risk work.
- One general model, one for software projects.
- Pick the model that fits the situation.

### Video Script
Risk management concepts are fundamentally the same however they are defined, and they require similar skills, tools, and methods. A model gives that work an order, so nothing is skipped and the result can be repeated and explained. Several models exist for managing risk through its various phases. We will look at a general model that applies to risk in any setting, a model from the Software Engineering Institute designed for software projects, and the NIST family of models. You do not need to memorize one as the correct answer. You need to see what they have in common: identify, assess, decide, act, and review, repeated over time.

### Key Terms
- Risk model: a structured process for identifying and treating risk.

### Think About This
1. What do all risk models have in common?
2. Why does a repeatable process matter for a consultant?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 22: The General Risk Model

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "The General Risk Model"
- `subhead`: "Step by step"
- `section_kicker`: "MODELS"
- `card_heading`: "Five steps lead to an orderly analysis."
- `lead`: "Each step feeds the next."

### Bullets
- 1. Asset identification.
- 2. Threat assessment.
- 3. Impact determination and quantification.
- 4. Control design, then 5. residual risk.

### Video Script
The general risk management model has five steps. Step one is asset identification: identify and classify the assets, systems, and processes that need protection, using a classification that fits your business. Step two is threat assessment: for each asset, identify the possible threats and vulnerabilities and how likely they are. Step three is impact determination and quantification: when a threat is realized it turns risk into impact, and tangible impact is easier to value than intangible. Step four is control design and evaluation: choose preventive and detective controls to reduce vulnerabilities to an acceptable level. Step five is residual risk management. Risk cannot be eliminated completely, so what remains is evaluated, and the process repeats.

### Key Terms
- Residual risk: the risk that remains after controls are applied.

### Think About This
1. Why does the process start with assets and not threats?
2. What is residual risk, and who accepts it?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 23: The SEI Paradigm

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "The SEI Paradigm"
- `subhead`: "Identify to control"
- `section_kicker`: "MODELS"
- `card_heading`: "The SEI model is a cycle of five activities."
- `lead`: "It is designed for managing risk in software projects."

### Bullets
- Identify risks before they become problems.
- Analyze and prioritize by impact and probability.
- Plan, track and control the response.
- Review periodically and find new risks.

### Video Script
The Software Engineering Institute model is a continuous cycle with five activities. Identify: look for risks before they become problems. Analyze: convert the gathered data into information for decisions, evaluate the impact, probability, and timeframe, and classify and prioritize each risk. Plan: review the risks and decide what to do about them. Track: monitor the risks and the mitigation plans, looking for trends that should trigger contingency plans, and review periodically to find new risks. Control: correct deviations from the plans, and adjust plans when business procedures change or when risks become real problems. The cycle never ends, which is the point. Each pass improves the next.

### Key Terms
- Continuous risk management: an ongoing cycle of identify, analyze, plan, track and control.

### Think About This
1. Which activity is the easiest to skip, and why is that dangerous?
2. How does tracking trigger a contingency plan?

**Source:** https://www.sei.cmu.edu/library/continuous-risk-management-guidebook/
**Source note:** The page does not name the five activities. They are from the textbook and the guidebook itself.

---

## Slide 24: NIST Risk Models

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "NIST Risk Models"
- `subhead`: "The framework family"
- `section_kicker`: "MODELS"
- `card_heading`: "NIST ties system risk to the mission."
- `lead`: "It works at the organization, mission and system tiers."

### Bullets
- SP 800-39 links system risk to mission success.
- It encourages senior leaders to own the risk.
- Risk framing is central to the model.
- Three tiers represent layers of the organization.

### Video Script
NIST Special Publication eight hundred thirty-nine, Managing Information Security Risk, presents a few key ideas. It establishes a relationship between the aggregated risk from information systems and the success of the mission or business. It encourages senior leaders to recognize the importance of managing information security risk. And it helps those with system-level responsibilities understand how system issues affect the whole organization. The model has a frame element, the organization's risk framing, which sets the context and a common perspective. Its principal output is a risk management strategy covering how the organization assesses, responds to, and monitors risk. Three tiers represent the distinct layers of an organization associated with risk.

### Key Terms
- Risk framing: establishing the context for how an organization manages risk.

### Think About This
1. Why does NIST connect system risk to the mission?
2. What does the three-tier idea help with?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 25: Applying a Model

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Applying a Model"
- `subhead`: "Choosing and using"
- `section_kicker`: "MODELS"
- `card_heading`: "Any model works for any size of project."
- `lead`: "Complexity grows with the size of what you manage."

### Bullets
- The steps apply to any project or business.
- Risk management works across the continuum.
- Complexity grows with size.
- Use as much model as the situation needs.

### Video Script
The models we have seen define steps to use in any general or software risk management process. The principles apply to any project, program, or business activity, no matter how simple or complex. Risk management can be applied across the whole continuum. The complexity of the work generally grows with the size of the project, program, or business being managed. A small organization may run the process on a single page and a single afternoon, while a large one may need dedicated staff and tools. The skill is to use as much of the model as the situation needs and no more. A model that is too heavy gets abandoned, and a model that is too light misses things.

### Key Terms
- Scalable process: a process that can be sized to the project.

### Think About This
1. How would you run a risk review for a small shop?
2. What happens to a process that is too heavy?

**Source:** https://csrc.nist.gov/pubs/sp/800/39/final

---

## Slide 26: Qualitative Assessment

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Qualitative Assessment"
- `subhead`: "Ratings and matrices"
- `section_kicker`: "ASSESSMENT"
- `card_heading`: "Qualitative assessment uses judgment and ratings."
- `lead`: "Compare impact with probability and assign levels."

### Bullets
- Expert judgment and experience lead.
- Assign an impact level and a probability level.
- Ratings can be binary, three-level or larger.
- A matrix combines the two ratings.

### Video Script
Qualitative risk analysis lets expert judgment and experience take a prominent role. To assess risk qualitatively, you compare the impact of a threat with the probability that it occurs, and assign an impact level and a probability level. The scale can be as simple as two levels, high and low, or three levels, or a larger grid such as three by five. Many organizations display the result as a matrix, with probability along one side and impact along the other, so each risk lands in a cell that tells you how urgent it is. You will build exactly this kind of matrix in Lab 5.1. Its strength is speed and clarity. Its weakness is that two analysts may rate the same risk differently.

### Key Terms
- Qualitative assessment: rating risk using descriptive levels such as high, medium and low.
- Risk matrix: a grid combining likelihood and impact ratings.

### Think About This
1. What risks would you rate high impact and low probability?
2. Why might two analysts rate the same risk differently?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 27: Quantitative Assessment

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Quantitative Assessment"
- `subhead`: "Numbers and money"
- `section_kicker`: "ASSESSMENT"
- `card_heading`: "Quantitative assessment uses data and numbers."
- `lead`: "It uses history to predict the future."

### Bullets
- Applies historical information and trends.
- Depends heavily on the quality of the data.
- Uses models that measure on a common scale.
- Models enhance judgment but cannot replace it.

### Video Script
Quantitative risk assessment applies historical information and trends to try to predict future performance. It depends heavily on that historical data, and gathering the data can be difficult. It can also rely on models that provide decision-making information as metrics measured on a common scale. There is an important caution. Key assumptions underlie every model, and different models can produce different results from the same input data. Significant research has gone into refining risk analysis models, but expert judgment and experience remain essential. Models can never replace judgment and experience, but they can significantly improve the decisions made with them. Treat a precise-looking number as an estimate, not a fact.

### Key Terms
- Quantitative assessment: measuring risk with numbers, usually in money.

### Think About This
1. Why can a precise number still be wrong?
2. Where would you find historical data for a small company?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 28: Adding Objectivity

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Adding Objectivity"
- `subhead`: "Making judgments consistent"
- `section_kicker`: "ASSESSMENT"
- `card_heading`: "You can make a qualitative rating more objective."
- `lead`: "Assign values and weights, then calculate."

### Bullets
- Assign numeric values to impacts.
- Assign values reflecting how each risk was rated.
- Multiply by weights to get a risk value.
- Consistent scoring allows fair comparison.

### Video Script
It is possible to move a qualitative assessment toward being more quantitative. Making it more objective can be as simple as assigning numeric values to the impact levels. Next, you assign values that reflect how each risk was assessed. The last step is to calculate an overall risk value for each risk area by multiplying by weights and adding the results together. The benefit is consistency. When two analysts use the same scale and weights, their scores can be compared and defended, and a reader can see how each number was reached. The Common Vulnerability Scoring System you will use in the lab applies this same idea, turning a set of ratings into a single comparable score.

### Key Terms
- Weighting: giving some factors more influence than others in a score.

### Think About This
1. How does a shared scale improve consistency?
2. Why are weights a judgment call?

**Source:** https://www.first.org/cvss/

---

## Slide 29: Risk Calculation: Exposure

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Risk Calculation: Exposure"
- `subhead`: "Asset value and exposure"
- `section_kicker`: "CALCULATION"
- `card_heading`: "Single loss expectancy prices one event."
- `lead`: "Asset value times exposure factor."

### Bullets
- Asset value: what the asset is worth.
- Exposure factor: share of the asset lost.
- SLE = asset value times exposure factor.
- The result is the loss from one occurrence.

### Video Script
Quantitative models often start with the annualized loss expectancy, which gives the impact a monetary value. The first piece is the single loss expectancy, or S L E, which is the loss from one occurrence of an event. It is calculated as asset value times exposure factor. The asset value is what the asset is worth to the organization. The exposure factor is a measure of the magnitude of loss, the share of the asset's value that would be lost if the event happened, expressed as a percentage. If an asset is worth two hundred thousand dollars and a fire would destroy a quarter of it, the single loss expectancy is fifty thousand dollars.

### Key Terms
- SLE: single loss expectancy, the loss from one occurrence.
- Exposure factor: the percentage of an asset lost in one event.

### Think About This
1. What would the exposure factor be if the asset were completely destroyed?
2. Why can asset value be hard to determine?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 30: Risk Calculation: Annual Loss

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Risk Calculation: Annual Loss"
- `subhead`: "Rate and expectancy"
- `section_kicker`: "CALCULATION"
- `card_heading`: "Annual loss expectancy puts a price on a year."
- `lead`: "Single loss times how often it happens."

### Bullets
- ARO: expected occurrences in a standard year.
- Once in 20 years gives an ARO of 1/20.
- ALE = SLE times ARO.
- Rates usually come from historical data.

### Video Script
Once you know the loss from one event, multiply it by how often the event is expected to happen in a year. That frequency is the annualized rate of occurrence, or A R O. If an event is expected once in twenty years, the A R O is one twentieth. The A R O typically comes from historical data, either the company's own experience or industry surveys. Annualized loss expectancy, or A L E, equals the single loss expectancy times the A R O. It tells you how much an event is expected to cost per year, which is a useful number for comparison. If a control costs less per year than the loss it prevents, it is probably worth buying.

### Key Terms
- ARO: annualized rate of occurrence, the expected frequency per year.
- ALE: annualized loss expectancy, the expected cost per year.

### Think About This
1. What A R O would an event that happens twice a year have?
2. How does A L E help justify a control?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 31: Worked Calculation

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Worked Calculation"
- `subhead`: "A full example"
- `section_kicker`: "CALCULATION"
- `card_heading`: "Here is the whole calculation, start to finish."
- `lead`: "A server worth 200,000 dollars, a flood risk, and a control."

### Bullets
- Asset value 200,000, exposure factor 25 percent.
- SLE = 200,000 times 0.25 = 50,000.
- Expected once in 4 years: ARO 0.25.
- ALE = 50,000 times 0.25 = 12,500 per year.

### Video Script
Here is a full example with numbers. A server room holds equipment worth two hundred thousand dollars. A flood would destroy about a quarter of it, so the exposure factor is twenty-five percent. The single loss expectancy is two hundred thousand times point two five, which is fifty thousand dollars. Floods of that size are expected about once in four years, so the annualized rate of occurrence is point two five. The annualized loss expectancy is fifty thousand times point two five, which is twelve thousand five hundred dollars per year. Now ask the decision question. A flood barrier that costs three thousand dollars a year and removes the risk is a good buy. One that costs thirty thousand dollars a year is not, on these numbers alone.

### Key Terms
- Worked example: a calculation shown step by step.

### Think About This
1. What would the A L E be if floods happened every two years?
2. At what yearly cost would the control stop being worth it?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 32: Qualitative vs Quantitative

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch20"
- `title`: "Qualitative vs Quantitative"
- `subhead`: "When each one fits"
- `left_kicker`: "JUDGMENT"
- `left_heading`: "Qualitative assessment"
- `right_kicker`: "NUMBERS"
- `right_heading`: "Quantitative assessment"

### Left bullets
- Uses ratings such as high, medium and low.
- Fast, and works with little data.
- Relies on expert judgment and experience.
- Can be done purely qualitatively.

### Right bullets
- Uses figures such as SLE and ALE.
- Needs historical data that can be hard to find.
- Gives results in money, easy to compare.
- Never purely quantitative in practice.

### Video Script
Which approach should you use? Qualitative assessment uses ratings and judgment. It is fast, it works when data is scarce, and it is possible to do an entire assessment this way. Its weakness is that results depend on who is rating. Quantitative assessment uses numbers and gives results in money that are easy to compare, but it needs historical data that is often hard to find. It is impossible to do risk management that is purely quantitative, because not every factor can be measured. In practice, most assessments mix both. The choice depends on how critical the project is, what resources are available, and the management style, and on how many of the key factors can actually be quantified.

### Key Terms
- Hybrid assessment: combining qualitative ratings with quantitative measures.

### Think About This
1. Which approach would you use when you have no historical data?
2. Why is a purely quantitative assessment impossible?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 33: Testing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Testing"
- `subhead`: "Why we test"
- `section_kicker`: "TESTING"
- `card_heading`: "Tests turn assumptions into evidence."
- `lead`: "Testing estimates how exposed a system really is."

### Bullets
- A series of tests estimates real risk.
- Vulnerability tests list known weaknesses.
- Zero-day weaknesses remain unknown.
- Penetration tests check whether controls work.

### Video Script
A risk assessment built only on assumptions is weak. Testing turns assumptions into evidence. Using a series of tests, you can estimate the risk a system poses to the enterprise. Vulnerability tests detail the known vulnerabilities and how exposed they are. A limit to remember is that zero-day vulnerabilities will not be known, so the risk from them remains unknown. Penetration testing simulates an adversary to see whether the controls in place perform to the desired level. You can think of the two as complementary. One lists the doors that appear unlocked, and the other checks whether someone can actually walk through. Both feed the likelihood side of your risk picture.

### Key Terms
- Zero-day: a vulnerability unknown to the vendor, with no patch available.

### Think About This
1. What does a scan tell you that an assumption cannot?
2. Why can testing never show risk is zero?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 34: Vulnerability Tests vs Penetration Tests

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch20"
- `title`: "Vulnerability Tests vs Penetration Tests"
- `subhead`: "Scan versus exploit"
- `left_kicker`: "FIND"
- `left_heading`: "Vulnerability test"
- `right_kicker`: "PROVE"
- `right_heading`: "Penetration test"

### Left bullets
- Scans for specific vulnerabilities and weaknesses.
- Often an ongoing process.
- Tests controls passively, without exploiting.
- Needs management authorization first.

### Right bullets
- Simulates an attack by a malicious outsider.
- Exploits vulnerabilities to show real access.
- Verifies that a risk actually exists.
- Needs authorization, often from several people.

### Video Script
These two tests are often confused, so let us separate them. A vulnerability test scans for specific vulnerabilities and weaknesses. It finds and lists them, without exploiting them, and most organizations treat it as an ongoing process. A penetration test simulates an attack by a malicious outsider. It actively exploits vulnerabilities and bypasses controls to show how much access an attacker could really get, which helps verify that a risk exists. Both need authorization before they begin. Management must approve a vulnerability test to prevent avoidable accidents, and a penetration test on live machines usually involves several people who understand the purpose and the risk. Testing without permission is not testing, it is an attack.

### Key Terms
- Authorization: written permission to perform a test.

### Think About This
1. Which test would you run weekly, and why?
2. Why is authorization the first step of any test?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 35: Vulnerability Scanning

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Vulnerability Scanning"
- `subhead`: "What a scan finds"
- `section_kicker`: "TESTING"
- `card_heading`: "A scan examines systems for known weaknesses."
- `lead`: "The goal is to find them before an attacker does."

### Bullets
- Examines systems and devices for holes.
- Specialized scanners help administrators.
- Finds misconfigurations and missing controls.
- False results are possible.

### Video Script
Vulnerability scanning is the process of examining systems and network devices for holes, weaknesses, and issues, and finding them before a potential attacker does. Specialized tools called vulnerability scanners help administrators discover and address those vulnerabilities, and most organizations treat scanning as an ongoing process. A scan can identify vulnerabilities, a lack of security controls, and common misconfigurations. Scans can be intrusive or non-intrusive, credentialed or non-credentialed, and they can produce false results, so every finding needs a human to judge it. In Lab 5.1 you will run network and application scans, then decide which findings are real and which matter most. The scanner gives you a list. You supply the judgment.

### Key Terms
- Vulnerability scanner: a tool that checks systems for known weaknesses.
- False positive: a reported finding that is not real.

### Think About This
1. Why must a person review scanner output?
2. What does a credentialed scan see that a non-credentialed scan does not?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 36: Penetration Testing

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Penetration Testing"
- `subhead`: "Phases and rules"
- `section_kicker`: "TESTING"
- `card_heading`: "A pen test simulates an attack, with permission."
- `lead`: "It asks whether an attacker can really get in."

### Bullets
- Starts with authorization, then reconnaissance.
- Passive tools stay hidden, active tools can be seen.
- Exploit, pivot, persist and escalate privilege.
- Focuses on real-world threat vectors.

### Video Script
A penetration test simulates an attack from a malicious outsider, probing the network and systems for a way in. It is often the most aggressive form of security testing, and its goal is to find out whether an attacker can bypass security and reach your systems. It begins with authorization, then reconnaissance, learning about the target using passive tools that do not touch it, or active tools that interact and can be detected. Then comes initial exploitation, which demonstrates the real level of risk. Pivoting means moving across the network. Persistence means keeping access, which is a hallmark of advanced persistent threats. Escalation of privilege means moving up to an account with higher authority. A good test focuses on the threat vectors seen in the real world.

### Key Terms
- Pivoting: using one compromised system to reach others.
- Privilege escalation: gaining higher-level access than originally obtained.

### Think About This
1. Why does the first step have to be authorization?
2. Which phase shows how serious a weakness really is?

**Source:** https://csrc.nist.gov/pubs/sp/800/115/final

---

## Slide 37: Cost-Effectiveness Modeling

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Cost-Effectiveness Modeling"
- `subhead`: "Is the control worth it"
- `section_kicker`: "DECISIONS"
- `card_heading`: "A control has to be worth what it costs."
- `lead`: "Total cost of ownership shows the whole price."

### Bullets
- Starts from the cost you are incurring.
- Asks what the value of that cost is.
- TCO includes every cost over the lifetime.
- Aim for overlapping controls with minimal TCO.

### Video Script
Cost-effectiveness modeling assumes you are incurring a cost and asks what the value of that cost is. A related term is total cost of ownership, or T C O, which is the set of all costs associated with a technology, from capital costs to operating costs to the cost of handling exceptions. The objective in risk management is to have a set of overlapping controls such that the total cost of ownership is minimized. Overlap matters because one control rarely covers everything, and a second layer catches what the first one misses. When you recommend a control, state its full cost and its expected benefit. The annual loss expectancy you calculated earlier is one way to measure that benefit.

### Key Terms
- TCO: total cost of ownership, all costs of a technology over its life.

### Think About This
1. What hidden costs does a security product have beyond its price?
2. How does A L E help judge a control?

**Source:** https://csrc.nist.gov/glossary

---

## Slide 38: Best Practices and Threat Vectors

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Best Practices and Threat Vectors"
- `subhead`: "Habits that work"
- `section_kicker`: "DECISIONS"
- `card_heading`: "Best practices are the strongest defenses we know."
- `lead`: "Understand the vector, not only the threat."

### Bullets
- Cover business continuity and disaster recovery.
- Include high availability and fault tolerance.
- A vulnerability must be accessible and exploitable.
- Track threat vectors, not only specific threats.

### Video Script
Best practices are the best defenses an organization can employ in any activity. At a minimum they cover business continuity, high availability, fault tolerance, and disaster recovery. Key elements include understanding your vulnerabilities, understanding threat vectors and how likely they are, and using mitigation to reduce residual risk to manageable levels. Remember that not every bug is a vulnerability. For one to count, the system must have a flaw, an attacker must be able to reach it, and the attacker must be able to exploit it. And it pays to pay attention to threat vectors rather than becoming fixated on specific threats, because the specific threats change constantly while the paths attackers use change slowly.

### Key Terms
- Threat vector: the path or tool an attacker uses.
- Fault tolerance: the ability to keep working despite a failure.

### Think About This
1. Why track vectors instead of individual threats?
2. What three things make a bug a real vulnerability?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 39: Cloud and Virtualization Risks

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch20"
- `title`: "Cloud and Virtualization Risks"
- `subhead`: "Where it adds risk"
- `section_kicker`: "DECISIONS"
- `card_heading`: "Cloud does not change how risk works."
- `lead`: "They change who holds the data and how complex it is."

### Bullets
- Risk works the same in the cloud.
- Complexity can increase exposure.
- Data leaves the enterprise, so control it.
- Encryption and SLAs support the data owner.

### Video Script
When you assess a complex system such as a cloud or virtual environment, keep a few ideas in mind. First, the fact that a system is in the cloud or virtualized does not change how risk works. The same assets, threats, and vulnerabilities apply. Second, complexity can increase exposure. The specific challenge is how to let data go outside your enterprise and still stay in control of how it is used. The common answer is encryption. The security requirements of confidentiality, integrity, and availability remain the responsibility of the data owner. Another layer of protection comes from service level agreements with the vendor, which put expectations in writing. Moving a system does not move the responsibility.

### Key Terms
- SLA: service level agreement, a written commitment about service performance.

### Think About This
1. Who is responsible for data confidentiality in a cloud service?
2. What can an S L A guarantee, and what can it not?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 40: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch20"
- `title`: "How It Comes Together"
- `subhead`: "Identify, weigh, treat"
- `lead`: "Every risk decision follows the same three moves."

### Cards (label, heading, body)
1. `IDENTIFY` | Find it | List assets, threats and vulnerabilities, from testing and from the business.
2. `WEIGH` | Rate it | Combine likelihood and impact, with ratings or with numbers.
3. `TREAT` | Decide | Mitigate, avoid, transfer or accept, and record who decided.

### Video Script
Here is the chapter in three words. Identify: find the assets that matter and the threats and vulnerabilities that surround them, using testing and talking to the business. Weigh: combine likelihood and impact, with a matrix when you need speed and with numbers like annual loss expectancy when you need comparison. Treat: decide whether to mitigate, avoid, transfer, or accept, and write down who made the call. Then repeat, because risk never stands still. Every vocabulary term, model, and calculation in this chapter supports one of those three moves. When you face a pile of findings in a client report, work through them in that order and the pile turns into a ranked list a business can act on.

### Key Terms
- Risk register: a list of identified risks with their ratings and owners.

### Think About This
1. Which of the three moves do you find hardest?
2. What should be recorded when a risk is accepted?

**Source:** https://csrc.nist.gov/pubs/sp/800/30/r1/final

---

## Slide 41: Into the Lab

**Layout:** support
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch20"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Lab 5.1 turns scan results into ranked risk."
- `philo_body`: "Lab 5.1 has you deploy the LoneStar infrastructure, scan it, score your top findings with CVSS, and build a risk matrix. Save your work for the Module 5 Engagement Packet."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 20
- `DISCORD` | Post in #module-5-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Now go do it. In Lab 5.1 you will deploy the LoneStar infrastructure, run network and vulnerability scans and application-specific scans, score your top findings with the Common Vulnerability Scoring System, and build a risk matrix to prioritize them. That is the identify, weigh, and treat cycle from this chapter, done on a real environment. Your results carry forward into the Module 5 Engagement Packet, so keep your notes organized. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. The reading is chapter twenty of the textbook. If you get stuck, post in the module five help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which finding do you expect to rank highest, and why?
2. How will you explain your ranking to a client who is not technical?

**Source:** https://www.first.org/cvss/

---
