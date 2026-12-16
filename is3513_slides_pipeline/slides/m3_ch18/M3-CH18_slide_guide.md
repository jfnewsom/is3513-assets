# M3-CH18 Slide Guide: Cloud Computing

**Deck ID:** M3-CH18
**Title:** Module 3 • Chapter 18: Cloud Computing
**Source structure:** Approved outline (22 slides, one video); content from the 2022 CH18 deck
**Target length:** about 11 minutes narrated
**Last updated:** 2026-11-28

**Conventions.** Kicker on every slide is `ch18`. Professor voice, no character or client named, no em-dashes, no command read aloud. Acronyms are spelled with spaces in the Video Script so ElevenLabs reads the letters. Source URLs are unverified from the build container and need a check before release.

---


## Slide 1: Cloud Computing

**Layout:** title
**Image:** none (this layout has no image slot)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 3 • Chapter 18: Cloud Computing"

### Video Script
Welcome back to Module 3. So far this module has been about how networks are built and watched. Now we move part of that network somewhere you cannot walk up to. Cloud computing means using computers, storage and applications that belong to someone else and are reached across a network. That is convenient, and it changes who is responsible for security. In this chapter we cover what makes something a cloud, the service models, the ways clouds are deployed, who provides them, and the virtualization that makes it all possible. Keep one question in mind throughout: when something goes wrong, who is responsible for stopping it?

### Key Terms
- None.

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "What This Deck Covers"
- `subhead`: "From definition to hypervisor"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "What a cloud is, and who secures what."
- `lead`: "Characteristics, service models, deployment types and virtualization."

### Bullets
- The five characteristics of a cloud.
- Service models: IaaS, PaaS, SaaS and more.
- Public, private, hybrid and community clouds.
- Providers, security services and hypervisors.

### Video Script
This deck follows the chapter in five steps. First, what makes something a cloud, using the five characteristics the National Institute of Standards and Technology lays out. Second, the service models, which describe how much of the stack the provider runs for you. Third, the deployment types: public, private, hybrid, and community. Fourth, who provides clouds, and how security itself can be bought as a service. Fifth, virtualization, because every cloud is built on it. Throughout, the practical question is who controls what, because the party that controls a piece is usually the party responsible for securing it.

### Key Terms
- Cloud computing: computer services delivered over a network.

### Think About This
1. Which cloud services do you already use every day?
2. What might change about security when someone else runs the hardware?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 3: What Cloud Computing Is

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "What Cloud Computing Is"
- `subhead`: "The definition"
- `section_kicker`: "FOUNDATIONS"
- `card_heading`: "Cloud means computing delivered over a network."
- `lead`: "Computing, storage and applications from a remote provider."

### Bullets
- Services are offered over the Internet Protocol.
- The user does not see the machinery underneath.
- The provider may be inside or outside your firm.
- Security is harder when someone else holds the data.

### Video Script
Cloud computing is the common term for computer services provided over a network. That includes computing, storage, applications, and services offered using the Internet Protocol. One defining trait is transparency to the end user: you do not see or care which machine does the work. Clouds can be created by many parties, both outside an organization and inside it. The National Institute of Standards and Technology describes it as a system that enables convenient, on-demand network access to a shared pool of configurable resources that can be rapidly provisioned and released with minimal management effort. The security challenge is built right into that definition. When data and computation are handled by a remote party, you are trusting someone else's controls, and you have to know what they are.

### Key Terms
- Transparency: the user does not need to know where or how work is done.

### Think About This
1. What do you lose control of when data lives with a provider?
2. Why might a company build a cloud inside its own walls?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 4: On-Demand Self-Service

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "On-Demand Self-Service"
- `subhead`: "First characteristic"
- `section_kicker`: "CHARACTERISTICS"
- `card_heading`: "Customers provision what they need themselves."
- `lead`: "No phone call and no waiting for a person."

### Bullets
- Provision server time and storage as needed.
- It happens automatically, without a human.
- Governed by the cloud service agreement.
- Speed is what separates it from a data center.

### Video Script
The first characteristic is on-demand self-service. A cloud customer can unilaterally provision computing capabilities, such as server time and network storage, as needed and automatically, without requiring a human at the provider to handle each request. You click or script a request, and resources appear, under the terms of the cloud service agreement. Compare that with ordering a physical server, which can take weeks. For security, this cuts two ways. It makes it easy to build things quickly, and it also makes it easy to build things carelessly, so a misconfigured service can be created in seconds by anyone with the right permissions.

### Key Terms
- Provisioning: setting up resources so they are ready to use.
- Service agreement: the contract that defines what the provider delivers.

### Think About This
1. What is the risk of resources that anyone can create in seconds?
2. Why does a service agreement matter for security?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 5: Broad Network Access and Resource Pooling

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Broad Network Access and Resource Pooling"
- `subhead`: "Second and third"
- `section_kicker`: "CHARACTERISTICS"
- `card_heading`: "Standard access to shared pools."
- `lead`: "Standard access, shared hardware, many customers."

### Bullets
- Capabilities reached through standard mechanisms.
- Works from many kinds of client devices.
- Resources are pooled for many customers.
- Pooling is called a multitenant model.

### Video Script
The second characteristic is broad network access. Cloud capabilities are available over the network and accessed through standard mechanisms that work with many kinds of client platforms, from thin to thick. Because they rely on standard protocols, they give you flexibility in how you reach them. The third is resource pooling. The provider's computing resources are pooled to serve multiple consumers using a multitenant model, with physical and virtual resources dynamically assigned and reassigned according to demand. Storage, processing, memory, and network bandwidth can all be pooled. This is what makes self-service and elasticity possible, and it also gives a sense of location independence, since you reach it over the network. Multitenant means other customers share the same hardware, which is a security matter in itself.

### Key Terms
- Multitenant: serving multiple customers from shared resources.

### Think About This
1. What does multitenant mean for a customer with sensitive data?
2. Why does broad network access make identity so important?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 6: Rapid Elasticity and Measured Service

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Rapid Elasticity and Measured Service"
- `subhead`: "Fourth and fifth"
- `section_kicker`: "CHARACTERISTICS"
- `card_heading`: "Resources grow and shrink, and are metered."
- `lead`: "Capacity tracks demand, and use is measured and reported."

### Bullets
- Resources are added or released to match demand.
- Scaling out adds more machines.
- Scaling up adds power to one machine.
- Usage is metered, monitored and reported.

### Video Script
The fourth characteristic is rapid elasticity and scalability. Capabilities can be provisioned and released, in some cases automatically, to match demand. When web traffic spikes, more resources are added, and when it drops, they are released. Adding more machines is called horizontal scaling, or scaling out and in. Giving one machine more processor power, memory or bandwidth is vertical scaling, or scaling up and down. To the customer, the available capacity often appears unlimited. The fifth is measured service. The cloud meters what you use, whether it is storage, processing, bandwidth, or active user accounts, and the usage can be monitored, controlled and reported, so both provider and customer see what was used. That metering is why you pay for what you use, and it is also a useful security signal, since a sudden jump in usage may mean someone is misusing your account.

### Key Terms
- Horizontal scaling: adding or removing machines to match demand.
- Vertical scaling: adding or removing power on a given machine.

### Think About This
1. Why might a spike in cloud usage be a warning sign?
2. Which kind of scaling does a sudden traffic surge call for?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 7: Infrastructure as a Service

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Infrastructure as a Service"
- `subhead`: "What you manage"
- `section_kicker`: "SERVICE MODELS"
- `card_heading`: "IaaS rents you the virtual hardware."
- `lead`: "You bring the system, and the provider supplies the machines."

### Bullets
- A cloud-based virtual solution for computing.
- No need to build your own data center.
- Marketed as pay per use, scaling with need.
- You manage the system you put on it.

### Video Script
Infrastructure as a Service, or I a a S, describes cloud-based systems delivered as a virtual solution for computing. Instead of building a data center, a firm contracts for utility computing as needed. It is specifically marketed on a pay-per-use basis, scaling directly with need. Think of it as renting the virtual machines and the network, while you remain responsible for what you install and run on them: the operating system, the applications, and the data. That means you also remain responsible for patching them and configuring them securely. The provider keeps the data center running, and you still have to lock your own front door.

### Key Terms
- IaaS: infrastructure as a service; virtual computing delivered by a provider.

### Think About This
1. What would you still have to patch in an I a a S machine?
2. Why might a startup choose I a a S over its own data center?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 8: Platform as a Service

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Platform as a Service"
- `subhead`: "What you manage"
- `section_kicker`: "SERVICE MODELS"
- `card_heading`: "PaaS hands you a ready-made platform."
- `lead`: "Databases and runtime services delivered from the cloud."

### Bullets
- A computing platform offered in the cloud.
- Several software pieces work together as one.
- A database service is a typical example.
- Security and scalability are key selling points.

### Video Script
Platform as a Service, or P a a S, is the offering of a computing platform in the cloud. Several sets of software work together to provide a service, such as a database, and are delivered as a platform you can build on. P a a S offerings generally focus on security and scalability, which suit the needs of a cloud platform. Compared with I a a S, you give up some control, because the provider runs the operating system and much of the stack, and in exchange you have less to maintain. You are still responsible for your own application and your own data, and for who is allowed to use them. Less to manage does not mean nothing to secure.

### Key Terms
- PaaS: platform as a service; a ready-to-use software platform in the cloud.

### Think About This
1. What do you stop managing when you move from I a a S to P a a S?
2. What would you still be responsible for on a P a a S database?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 9: Software as a Service

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Software as a Service"
- `subhead`: "What you manage"
- `section_kicker`: "SERVICE MODELS"
- `card_heading`: "SaaS delivers the finished application."
- `lead`: "You use the software, and the provider runs everything else."

### Bullets
- Software offered to users from within the cloud.
- Nothing to install on the client machines.
- Updates arrive seamlessly for every user.
- Web subscriptions are the common example.

### Video Script
Software as a Service, or S a a S, is the offering of software to end users from within the cloud. Rather than installing software on every machine, it acts as software on demand, running from the cloud. The advantages are that updates can be seamless to end users and that integration between components can be better. Common examples are web-based subscription products such as Microsoft Office three sixty five and the Adobe Creative Suite. For the customer, this is the least to manage, and also the least control. You are responsible for your accounts, your passwords, your settings, and your data. A strong password and multifactor authentication still matter, even when the vendor runs everything else.

### Key Terms
- SaaS: software as a service; applications delivered from the cloud as a subscription.

### Think About This
1. Which S a a S products do you use for school or work?
2. Who is responsible if a user picks a weak password for a S a a S account?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 10: Anything as a Service

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Anything as a Service"
- `subhead`: "The pattern"
- `section_kicker`: "SERVICE MODELS"
- `card_heading`: "Anything can be packaged and sold as a service."
- `lead`: "Combining the parts creates a new marketable item."

### Bullets
- The cloud scale opened new kinds of offering.
- These are collectively called XaaS.
- It wraps I a a S and S a a S pieces together.
- Disaster recovery as a service is one example.

### Video Script
As cloud services grew, the scale that vendors reached opened the door to new offerings, collectively called Anything as a Service, or X a a S. The idea is to wrap together the earlier components, the infrastructure and software, into a particular service that becomes a new marketable item. An example is Disaster Recovery as a Service. You can buy it as a unit rather than building and running it yourself. The pattern to learn is not the list of names, which keeps growing. It is the question to ask about any of them: what exactly is the provider running for me, and what remains my job? That question is the same for every X a a S you will meet.

### Key Terms
- XaaS: anything as a service; any capability packaged and sold as a cloud service.

### Think About This
1. What capability might a business want to buy as a service?
2. What question should you ask about any new service?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 11: Level of Control in Each Model

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Level of Control in Each Model"
- `subhead`: "The control ladder"
- `section_kicker`: "SERVICE MODELS"
- `card_heading`: "The more the provider runs, the less you control."
- `lead`: "Moving up the ladder trades control for convenience."

### Bullets
- On-premises: you control and run everything.
- IaaS: you run the system and above.
- PaaS: you run your applications and data.
- SaaS: you control mainly accounts and data.

### Video Script
Here is the idea that ties the three models together. Imagine a ladder. With your own on-premises systems, you control everything, and you do all of the work. With I a a S, the provider takes the hardware and the virtual layer, and you run the operating system and everything above. With P a a S, the provider also takes the operating system and platform, and you run your applications and data. With S a a S, the provider runs nearly all of it, and you manage mainly your accounts, settings and data. As you move up, you give up control and gain convenience. Security follows control. The party that controls a layer is the party that has to protect it, and a gap appears when each side assumes the other has it covered.

### Key Terms
- Control: the ability to configure and manage a layer of the system.

### Think About This
1. Where on the ladder would you place an e-mail service?
2. What happens when each side assumes the other is securing a layer?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 12: Public Cloud

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Public Cloud"
- `subhead`: "Who shares it"
- `section_kicker`: "DEPLOYMENT"
- `card_heading`: "A public cloud is open for public use."
- `lead`: "Many customers, separated by security restrictions."

### Bullets
- Service runs on a system open to the public.
- Operations look much like a private cloud.
- Users are separated by security restrictions.
- The depth of those restrictions is shallower.

### Video Script
The term public cloud refers to cloud service rendered over a system that is open for public use. In most cases there is little operational difference between public and private cloud architectures, but the security implications can be substantial. Public cloud services separate their users with security restrictions, but by definition the depth of those restrictions is significantly less than in a private cloud, because many unrelated customers share the same system. That does not make a public cloud unsafe. The largest providers invest heavily in security. It does mean that you must use the controls available, configure them correctly, and think carefully about which data you place there.

### Key Terms
- Public cloud: cloud service open for public use.

### Think About This
1. What data would you hesitate to put in a public cloud, and why?
2. Why does sharing hardware with strangers add risk?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 13: Private Cloud

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Private Cloud"
- `subhead`: "Who owns it"
- `section_kicker`: "DEPLOYMENT"
- `card_heading`: "A private cloud is reserved for one organization."
- `lead`: "Your own little cloud within the cloud."

### Bullets
- Reserved resources used only by your organization.
- Costs considerably more than a public cloud.
- Carries less exposure to other customers.
- Lets you define handling of your data.

### Video Script
If your organization is highly sensitive to sharing resources, you may consider a private cloud. Private clouds are essentially reserved resources used only by your organization: your own little cloud within the cloud. The service is considerably more expensive, but it should also carry less exposure and should let your organization better define the security, processing, and handling of the data that occurs within it. Notice the trade. You are paying for isolation and control. Whether that is worth it depends on what you are protecting, which is a business decision about risk as much as a technical one.

### Key Terms
- Private cloud: cloud resources reserved for a single organization.

### Think About This
1. What kind of organization might need a private cloud?
2. How would you decide whether the extra cost is worth it?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 14: Hybrid and Community Clouds

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Hybrid and Community Clouds"
- `subhead`: "Mixes"
- `section_kicker`: "DEPLOYMENT"
- `card_heading`: "Hybrid mixes clouds. Community shares one."
- `lead`: "Two more ways clouds are combined or shared."

### Bullets
- Hybrid combines private, public and community parts.
- The parts may be used together, not joined.
- Community: groups with a shared purpose.
- It can be an attractive way to share costs.

### Video Script
Two more types round out the list. A hybrid cloud combines elements from private, public, and community structures. Be aware that operationally these differing environments may not actually be joined, but rather used together. For example, sensitive information might live in a private cloud while less sensitive information sits in a community cloud, and an application reads from both. That makes the whole system hybrid. A community cloud is one where several organizations with a common interest share a cloud environment for a specific shared purpose, such as local public entities and local firms working on community initiatives. It can be an attractive way to share cost for a specific data-sharing initiative. For security, every seam between environments is a place to check.

### Key Terms
- Hybrid cloud: a combination of private, public and community cloud elements.
- Community cloud: a cloud shared by organizations with a common interest.

### Think About This
1. Why is each seam in a hybrid design a point of risk?
2. What kind of group might share a community cloud?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 15: On-Premises vs Hosted vs Cloud

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "On-Premises vs Hosted vs Cloud"
- `subhead`: "Where it runs"
- `section_kicker`: "DEPLOYMENT"
- `card_heading`: "Where the system lives changes what you control."
- `lead`: "Compare local, hosted and cloud environments."

### Bullets
- On-premises: total control, local resources.
- On-premises is harder to scale.
- Hosted: housed elsewhere, often shared.
- Cloud: elastic, but run by someone else.

### Video Script
Three places a system can live. On-premises means the system resides within a local enterprise. The advantage is total control and generally high connectivity. The disadvantages are that it requires local resources and is not as easy to scale. Hosted services have the system housed somewhere else, commonly in a shared environment. And cloud adds the elasticity and metering we described earlier. Each choice moves some work and some responsibility from you to somebody else. There is no universally right answer. A small company may find a hosted or cloud option cheaper and safer than building its own. A firm with strict data rules may find that on-premises is the only acceptable choice.

### Key Terms
- On-premises: systems that reside within the organization's own facilities.
- Hosted service: a service housed elsewhere, often in a shared environment.

### Think About This
1. What are two reasons a company might keep a system on-premises?
2. What is gained and lost by moving to a hosted service?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 16: Cloud Service Providers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Cloud Service Providers"
- `subhead`: "What the provider does"
- `section_kicker`: "PROVIDERS"
- `card_heading`: "Providers range from giants to local firms."
- `lead`: "Choose a provider by size, offerings, price and service level."

### Bullets
- Cloud service providers come in many shapes.
- Mega-providers can scale almost without limit.
- Smaller firms resell or host their own centers.
- Offerings, prices and service levels all vary.

### Video Script
Cloud service providers, or C S Ps, come in many sizes and shapes, with different offerings, price points and service levels. At the top are the mega-providers: Amazon, Google, Microsoft and Oracle, with virtually no limit to the size they can scale to when needed. There are also smaller firms, some that resell capacity from the large clouds and others that run their own data centers. Choosing among them is a security decision as well as a price decision. You are looking at what controls they provide, what they promise in the service agreement, where your data will physically be held, and how you get your data back if you leave. Read the agreement. It is where the responsibilities are written down.

### Key Terms
- Cloud service provider: a company that offers cloud services to customers.

### Think About This
1. What would you ask a provider before moving sensitive data there?
2. Why does it matter where the data is physically held?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 17: The Shared Responsibility Idea

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "The Shared Responsibility Idea"
- `subhead`: "Who secures what"
- `section_kicker`: "PROVIDERS"
- `card_heading`: "Security is split between provider and customer."
- `lead`: "The split depends on the service model you chose."

### Bullets
- The provider secures what it controls.
- The customer secures what it controls.
- Cloud deployments use the same controls as IT.
- Gaps appear when each assumes the other.

### Video Script
Cloud deployments use security controls just like normal I T deployments. Firewalls, access control, encryption, logging and patching all still apply. What changes is who does each job. The provider secures the layers that it controls. You secure the layers that you control. The service model decides where the line falls: with I a a S, the line is low, and you own most of the stack; with S a a S, the line is high, and you own mainly your accounts and data. The dangerous place is the gap in between, where each side assumes the other has handled something, and nobody has. Many cloud breaches begin that way, with a setting that the customer assumed the provider had taken care of. Know where your line is.

### Key Terms
- Shared responsibility: the division of security duties between provider and customer.

### Think About This
1. Which security tasks always stay with the customer?
2. How would you find out exactly where your provider's line is?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 18: Security as a Service

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Security as a Service"
- `subhead`: "Outsourced security"
- `section_kicker`: "SECURITY"
- `card_heading`: "Security itself can be bought as a service."
- `lead`: "A vendor with scale, cost or speed advantages does the work."

### Bullets
- Outsourcing security functions to a vendor.
- Vendors gain from scale, cost and speed.
- Different vendors specialize in different areas.
- Can be a compelling economic choice.

### Video Script
Security as a Service is the outsourcing of security functions to a vendor that has advantages in scale, cost, or speed. Different vendors specialize in different areas, and depending on your architecture, needs, and scale, a third-party vendor can often offer a compelling economic advantage for part of a security solution. A small organization may not be able to afford a team that watches for threats around the clock, but it can buy that watching as a service. The trade is trust. You are handing a vendor visibility into your systems and data, so choose carefully, and understand exactly what they are responsible for and what they are not.

### Key Terms
- Security as a Service: outsourcing security functions to a specialized vendor.

### Think About This
1. What security function would a small company most likely outsource?
2. What do you give up when you outsource security?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 19: Cloud Access Security Brokers

**Layout:** concept
**Image:** NEW: see image prompt file

### Card content
- `kicker`: "ch18"
- `title`: "Cloud Access Security Brokers"
- `subhead`: "Policy between you and the cloud"
- `section_kicker`: "SECURITY"
- `card_heading`: "A CASB enforces your policy at the cloud boundary."
- `lead`: "It sits between your users and the cloud provider."

### Bullets
- An integrated suite focused on cloud security.
- Offered as a service or by a managed provider.
- Protects cloud infrastructure and data.
- Acts as a policy enforcement point.

### Video Script
A cloud access security broker, or C A S B, is an integrated suite of tools or services offered as Security as a Service, or by a third-party managed security service provider, and it is focused on cloud security. C A S B vendors provide a range of security services designed to protect cloud infrastructure and data. The key idea is that a C A S B acts as a security policy enforcement point between a cloud service provider and its customers. It lets you apply your enterprise security policies as your people use cloud resources, even though you do not own those resources. That is the problem it solves: how to keep your own rules in force on someone else's platform.

### Key Terms
- CASB: cloud access security broker; a policy enforcement point between customers and cloud providers.

### Think About This
1. Why can you not simply rely on the provider's policy?
2. What kind of policy might a C A S B enforce?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 20: Type I vs Type II Hypervisors

**Layout:** two_column
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch18"
- `title`: "Type I vs Type II Hypervisors"
- `subhead`: "Two ways to virtualize"
- `left_kicker`: "BARE METAL"
- `left_heading`: "Type I hypervisor"
- `right_kicker`: "ON A HOST OS"
- `right_heading`: "Type II hypervisor"

### Left bullets
- Runs directly on the system hardware.
- Also called native or bare-metal.
- Built for speed and efficiency.
- Examples: KVM, Xen, Hyper-V, ESXi.

### Right bullets
- Runs on top of a host operating system.
- Easy to install on a server you already have.
- Was popular early in virtualization.
- Examples: VirtualBox, VMware Player and Fusion.

### Video Script
Underneath every cloud is virtualization: letting a computer run more than one operating system at the same time. It is an abstraction of the operating system layer, and it is made possible by a hypervisor, a low-level program that lets multiple operating systems run concurrently on a single host. There are two types. A Type One hypervisor runs directly on the system hardware, which is why it is called native or bare-metal. Because it does not operate through another operating system layer, it is designed for speed and efficiency. Examples include KVM, Xen, Microsoft Hyper-V, and the VMware ESXi platform. A Type Two hypervisor runs on top of a host operating system. It was the most popular early on, because you could install it on a server you already had. Examples include Oracle VirtualBox and VMware Player or Fusion. If you run Kali in VirtualBox, you are using a Type Two hypervisor.

### Key Terms
- Hypervisor: a low-level program that lets multiple operating systems run on one host.
- Virtual machine: an operating system running on virtualized hardware.

### Think About This
1. Which type would a cloud provider use for its main servers, and why?
2. Which type is your own virtual machine software?

**Source:** https://csrc.nist.gov/glossary/term/hypervisor

---

## Slide 21: How It Comes Together

**Layout:** structure
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch18"
- `title`: "How It Comes Together"
- `subhead`: "Model, type, control"
- `lead`: "Three questions describe any cloud you will meet."

### Cards (label, heading, body)
1. `MODEL` | What is delivered | IaaS, PaaS, SaaS or another service, which sets how much you run.
2. `TYPE` | Who shares it | Public, private, hybrid or community, which sets who else is on it.
3. `CONTROL` | Who secures what | The more the provider runs, the more you must verify.

### Video Script
Here is the chapter in three words. Model: what is being delivered to you, infrastructure, platform, software, or something else, which tells you how much you still run. Type: who shares the cloud with you, whether it is public, private, hybrid, or community, which tells you who else is on the same system. Control: who secures what, which follows directly from the first two. When someone proposes moving a system to the cloud, ask those three questions in that order. You will find that most cloud security problems are really answers to the third one that nobody checked.

### Key Terms
- None.

### Think About This
1. Which of the three questions is most often skipped?
2. How would your answers differ for a payroll system and a public web page?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---

## Slide 22: Into the Lab

**Layout:** support
**Image:** none (this layout has no image slot)

### Card content
- `kicker`: "ch18"
- `title`: "Into the Lab"
- `subhead`: "Now you do it yourself"
- `philo_kicker`: "READ, PRACTICE, ASK"
- `philo_heading`: "Labs 3.1 and 3.2 ask you to bring these ideas along."
- `philo_body`: "Labs 3.1 and 3.2 list this chapter as an introduction to the cloud ideas that run through the rest of the module."

### Channels (label, value; four distinct labels)
- `READING` | Conklin and White, Chapter 18
- `DISCORD` | Post in #module-3-help
- `DROP-IN` | Tuesdays 6 PM CT on Zoom
- `ONE-ON-ONE` | By appointment via Calendly

### Video Script
That is the concept. Labs 3.1 and 3.2 list this chapter as an introduction, so the cloud ideas here will sit alongside the addressing and packet analysis work you are doing in those labs. The reading is chapter eighteen of the textbook. As you work, keep the three questions from this deck in mind: what is the model, what is the type, and who secures what. If you get stuck, post in the module three help channel on Discord, come to the Tuesday drop-in, or book a one-on-one on Calendly. Good luck.

### Key Terms
- None.

### Think About This
1. Which of the three questions applies to the lab you are about to start?
2. What would you want to know before trusting a provider with your data?

**Source:** https://csrc.nist.gov/pubs/sp/800/145/final

---
