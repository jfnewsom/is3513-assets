# M3-L1 Slide Guide: Lab 3.1 Network Addressing Fundamentals

**Deck ID:** M3-L1
**Title:** Module 3 • Lab 3.1: Network Addressing Fundamentals
**Source structure:** DRAFT outline, 12 slides, built from the lab JSON's six checkpoints and the art plan in `M3-L1_L2_L3_image_prompts.md` (generated art on slides 2 and 5). Same shape as the Module 2 lab decks. Needs John's review.
**Source content:** pages/labs/json/lab3_1_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 8 minutes narrated (the lab's own time guide is 2 to 3 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `lab 3.1`. Professor voice, no character or client named (the topology checkpoint's client cloud target is called "the cloud environment you will assess"), no em-dashes. Commands, addresses and the exercise values are never read aloud and none appears on a slide: the assignment sheet owns them, and the worked answers are the student's to produce, so the deck teaches the method and states no answer. Acronyms are spelled with spaces in the Video Script (C I D R, I P, M A C, D N S, A R P, V M, A B C one two three) so ElevenLabs reads the letters; on-slide text collapses them. The title slide's notes are only the opening line. Slide 10 uses the table layout. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says.

**Screenshot count.** Six captures (01 to 06), per the lab JSON screenshot table. Module 3 numbering restarts at 01. Only two are real terminal or browser captures and are filed under Screenshots/Lab 3.1: `fig-01-kali-network-config.png` (the Kali network configuration) and `fig-02-mxtoolbox.png` (the verification result). The other four are handwritten work and the student's own diagram, so their slides (3, 4, 6, 9) carry no screenshot.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 3 • Lab 3.1: Network Addressing Fundamentals"

### Video Script
Welcome to Lab 3.1. In this lab you build the number skills behind every network address, learn to carve a network into smaller pieces, and document the networks you are actually working on.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab31-02-address-map.png (see M3-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 3.1"
- `title`: "What This Deck Covers"
- `subhead`: "The math behind every capture"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Read an address block the way a network does."
- `lead`: "These skills pay off in the next lab, when you start filtering traffic."
- (bullets below)

### Bullets
- Convert between decimal, binary and hexadecimal.
- Count out a CIDR block and subnet it by hand.
- Check your work with an industry tool.
- Document your own networks and draw the path to a target.

### Video Script
Before you can analyze network traffic, you need to read network addresses the way the network does. This lab builds that fluency in six checkpoints. You will convert numbers between decimal, binary and hexadecimal, because addresses are stored in binary and hardware addresses are written in hexadecimal. You will work out the size and boundaries of an address block by hand, then divide a block into subnets. You will verify your work with a professional tool, document the networks on your own machine, and draw the path from your virtual machine to a target in the cloud. Most of the work is paper and a pencil. The lab's own time guide runs from two to three hours, and the payoff is next lab, when the same skills turn packet filters from magic incantations into precise tools.

### Key Terms
- CIDR: a notation that describes the size of an address block with a slash and a number.
- Subnet: a smaller network carved out of a larger one.

### Think About This
1. Why do networks work in binary even though people read decimal?
2. Where would an attacker and a defender both use subnet boundaries?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 3: Number Systems

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 3.1"
- `title`: "Number Systems"
- `subhead`: "Decimal, binary and hexadecimal"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Addresses are binary, and hardware addresses are hex."
- `lead`: "A subnet mask only makes sense when you see it in binary."
- (bullets below)

### Bullets
- Convert in both directions between decimal and binary.
- Convert decimal values to hexadecimal.
- Work a hardware address and read its parts.
- Write your abc123 at the top of the page you photograph.

### Video Script
Checkpoint one is number systems. An I P address is stored and processed as binary. A hardware address is written in hexadecimal. And a subnet mask makes sense only when you see it in binary. Without that fluency, address blocks and capture filters are just incantations. With it, they are precise tools. You will work a set of practice conversions on paper, in both directions, and handwritten is fine. Write your A B C one two three at the top of the page so the capture is tied to you, and photograph the page. The pitfalls are the usual ones. Do not lean on an online converter, because you need this skill for the quizzes. Remember that binary positions are powers of two, counting down from one hundred twenty eight. And always convert back to check yourself.

### Key Terms
- Binary: counting in base two, using only zero and one.
- Hexadecimal: counting in base sixteen, used for hardware addresses.

### Think About This
1. Why check a conversion by converting it back?
2. Which of the three systems is hardest for you to read quickly?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 4: Flat Network Analysis

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 3.1"
- `title`: "Flat Network Analysis"
- `subhead`: "Count out a CIDR block"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "A slash and a number tell you the whole block."
- `lead`: "The visual count-out method turns a prefix into a size, a start, an end and a host range."
- (bullets below)

### Bullets
- The prefix counts the fixed bits. The rest are host bits.
- Each host bit you add doubles the block.
- Two addresses are not usable: the network and the broadcast.
- Work two blocks, a mid-sized one and a very large one.

### Video Script
Checkpoint two is the count-out method. CIDR notation is the universal way to describe a network's size. The number after the slash says how many bits are fixed. Everything left over is host bits, and those decide how many addresses the block holds. Each additional host bit doubles the block, so the sizes grow by powers of two. From there you work out the network address, the broadcast address, and the first and last usable hosts. Two addresses in every block are not usable, the network address and the broadcast address, so remember to subtract them. The broadcast address is every host bit set to one, not the start of the next network. This matters well beyond the classroom. Firewall rules, capture filters and vulnerability scans are all written in this notation. Work the two blocks on the sheet, on paper, with your A B C one two three at the top.

### Key Terms
- Host bits: the bits of an address left for individual machines.
- Broadcast address: the last address in a block, used to reach every host in it.

### Think About This
1. Why are two addresses in every block unusable?
2. What changes in the block when you add one host bit?

**Source:** https://www.rfc-editor.org/rfc/rfc4632

---

## Slide 5: Splitting a Network

**Layout:** concept
**Image:** NEW: lab31-05-subnet-split.png (see M3-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 3.1"
- `title`: "Splitting a Network"
- `subhead`: "Why subnet at all"
- `section_kicker`: "CONCEPT"
- `card_heading`: "Segmentation is a security control."
- `lead`: "Dividing a network into subnets isolates sensitive systems and limits how far an incident can spread."
- (bullets below)

### Bullets
- Borrow bits from the host side to make more, smaller networks.
- Borrow n bits and you get two to the n subnets.
- Firewalls, VLANs and access controls all depend on subnet boundaries.
- Separate zones can follow separate security policies.

### Video Script
Before the next checkpoint, the reason for it. Subnetting is not just arithmetic. It is how architects separate a payroll system from a guest network, and how a defender limits the blast radius when something is compromised. You split a block by borrowing bits from the host side and moving them to the subnet side. Borrow one bit and you get two subnets, borrow two and you get four, and so on, two to the power of the bits you borrowed. Each smaller network then has fewer hosts. Firewalls, V LANs and access controls all depend on knowing where those boundaries fall, and the picture shows the idea: one large space, divided into zones that can be treated differently. A red team uses the same boundaries to decide what to scan and what to leave alone.

### Key Terms
- Segmentation: dividing a network into separate zones.
- Blast radius: how far damage can spread from a single compromise.

### Think About This
1. Which systems at a company would you want in their own subnet?
2. How does a smaller subnet limit an incident?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 6: Subnet the Network

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 3.1"
- `title`: "Subnet the Network"
- `subhead`: "Borrow bits, build the table"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Every subnet starts where the last one ended."
- `lead`: "You build a complete table of subnets, then do it again yourself on a different block."
- (bullets below)

### Bullets
- Borrow bits and find the new prefix.
- Count the subnets and the hosts in each.
- List each subnet with its host range and broadcast.
- Then work a fresh block of your own on paper.

### Video Script
Checkpoint three is building the subnet table. You start from a block, borrow bits, and write out every resulting subnet with its usable host range and its broadcast address. The worked example on the sheet shows the pattern. Then you do the same thing yourself on a different block, borrowing a different number of bits. Work out the new prefix, how many subnets you get, how many hosts fit in each, and write the first four subnets. The pitfalls: use two to the power of the bits borrowed for the number of subnets, subtract two from the host count for each, and watch the increment pattern, because each subnet begins exactly where the previous one ended. Handwritten work is fine. Put your A B C one two three at the top.

### Key Terms
- Prefix: the number after the slash, counting the fixed bits.
- Increment: the gap between the start of one subnet and the next.

### Think About This
1. Why must each subnet start exactly where the last one ends?
2. How do you know how many hosts fit in a subnet?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 7: Verify with MX Toolbox

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-02-mxtoolbox.png

### Card content
- `kicker`: "lab 3.1"
- `title`: "Verify with MX Toolbox"
- `subhead`: "Trust, but check"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Professionals verify before they implement."
- `lead`: "A configuration error can cause an outage or a security gap, so you check your hand math against a trusted tool."
- (bullets below)

### Bullets
- Enter each block into an online subnet calculator.
- Compare the tool's results with your own.
- If they differ, find where you went wrong.
- Capture the result with your computer's own screenshot tool.

### Video Script
Checkpoint four is verification. In real networks, a miscalculated boundary can cause an outage or leave a gap, so professionals check their numbers with a trusted tool before they implement anything. You will enter your blocks into an online subnet calculator, which reports the network address, the broadcast address and the usable host range, and compare them with your own work. If anything differs, do not just copy the tool's answer. Go back and find the step where you made the mistake. For the screenshot, use your computer's own screenshot tool rather than the one inside the virtual machine, so that the virtual machine's window title, with your A B C one two three, is in the picture. The sheet gives the shortcuts for Windows and Mac.

### Key Terms
- Verification: confirming a result with an independent source.
- Window title: the label on the VM window that carries your abc123.

### Think About This
1. Why trace an error instead of copying the tool's answer?
2. Why does the screenshot need the VM window title in it?

**Source:** https://mxtoolbox.com/subnetcalculator.aspx

---

## Slide 8: Document Your Networks

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-kali-network-config.png

### Card content
- `kicker`: "lab 3.1"
- `title`: "Document Your Networks"
- `subhead`: "Know what normal looks like"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "You cannot analyze traffic until you know your baseline."
- `lead`: "Every engagement starts with understanding your own network position."
- (bullets below)

### Bullets
- Record your host's address, mask, gateway and DNS servers.
- Do the same inside the Kali VM, and note the hypervisor's network mode.
- Convert each mask to a CIDR prefix.
- One capture with the VM name visible.

### Video Script
Checkpoint five is your own network. Every engagement starts with understanding your own position, and this is the baseline for later labs, where you decide what is normal and what is anomalous. On your host machine, record the I P address, the subnet mask converted to a C I D R prefix, the default gateway, the D N S servers, and whether you are on Wi-Fi or Ethernet. On macOS the mask appears in hexadecimal, so use the skill from checkpoint one. Then do the same inside your Kali virtual machine, and also record the A R P cache and the network mode your hypervisor calls it. Look for the real interface, not the loopback and not the Docker bridge. The pitfalls: pick the active adapter and not the virtual ones your hypervisor adds, remember that a V P N can change the address you see, and make sure the virtual machine is running and has a connection.

### Key Terms
- Baseline: the normal state you compare later observations against.
- Default gateway: the router a machine sends traffic to when the destination is off its network.

### Think About This
1. Why would a V P N change what you document?
2. How would you use this baseline in a later incident?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 9: Network Topology Diagram

**Layout:** concept
**Image:** none

### Card content
- `kicker`: "lab 3.1"
- `title`: "Network Topology Diagram"
- `subhead`: "From your VM to the target"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "A diagram shows how traffic really flows."
- `lead`: "It belongs in a professional security report, and it will appear in your engagement packet."
- (bullets below)

### Bullets
- Draw the whole path: VM, host, router, internet, cloud target.
- Label every device with an address or range.
- Include your hypervisor and its network mode.
- Export a clear, high resolution picture.

### Video Script
Checkpoint six is the topology diagram. Draw the complete path from your Kali virtual machine to the cloud environment you will assess in the engagement: the virtual machine, your hypervisor and its network mode, your host, your home router, the internet, and the cloud region with the target's subnet. Label every device and every link with an address or a range, using what you documented in checkpoint five. A free diagramming tool is fine, and so is PowerPoint or a hand drawing, because the content matters more than the polish. Export it as a clear picture. A blurry export looks unprofessional, and an incomplete path defeats the point. This is the last capture of the lab, and this diagram goes into your engagement packet, so it is a skill you will use for real.

### Key Terms
- Topology: the layout of devices and links in a network.
- Hop: one step along the path a packet takes.

### Think About This
1. Which hop would you draw first, and why?
2. What would a client learn from your diagram?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 10: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 3.1"
- `title`: "Required Screenshots"
- `subhead`: "Your abc123 on every capture"
- `columns`: "File | What it shows"

### Rows
1. `01-number-conversions.png` | your number conversions, abc123 on the page
2. `02-flat-network-analysis.png` | your CIDR count-out work
3. `03-subnet-table.png` | your complete subnet table
4. `04-mxtoolbox-verification.png` | the verification result, VM title visible
5. `05-host-kali-config.png` | host and Kali network configurations
6. `06-topology-diagram.png` | your network topology diagram

### Video Script
Here is the evidence list for Lab 3.1. Six captures, numbered one through six, named exactly as shown. Numbering starts over at one in each module, so these are the first six of Module three. The first three are handwritten work, with your A B C one two three at the top of the page, and the fourth uses your computer's own screenshot tool so the virtual machine's title shows. The fifth needs your Kali VM name visible, and the sixth is your exported diagram. Create your Module three screenshots folder now and save each one as you go, because they all go into your Module three engagement packet.

### Key Terms
- None.

### Think About This
1. Which capture is easiest to forget at the time?
2. Where will you save them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 11: Submitting Lab 3.1

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "lab 3.1"
- `title`: "Submitting Lab 3.1"
- `subhead`: "Check the captures, then take the quiz"

### Callouts
1. `CAPTURES` | Check every capture | Your abc123 is on the handwritten pages and the VM name is visible where required.
2. `EVIDENCE` | Keep them together | Save all six in your Module 3 screenshots folder. They go into your Engagement Packet.
3. `QUIZ` | Keep your notes handy | Take the Lab 3.1 Quiz in Canvas. You may be asked to do CIDR calculations or refer to your own network configuration.

### Video Script
Three things to confirm before you finish. First, check each capture: your A B C one two three is on the handwritten pages, and the VM name is visible where the sheet requires it. Second, keep all six together in your Module three screenshots folder, because they go into your Engagement Packet. Third, take the quiz in Canvas, and keep your notes handy, because you may be asked to do a C I D R calculation or to refer to your own network configuration.

### Key Terms
- None.

### Think About This
1. Which capture would you re-check first?
2. Which skill from this lab do you expect the quiz to test?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html

---

## Slide 12: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 3.1"
- `title`: "What's Next"
- `subhead`: "Lab 3.2 puts these skills to work"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you filter and analyze real traffic."
- `philo_body`: "Lab 3.2 installs Wireshark and uses the address skills from this lab to write capture filters."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-3-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Lab 3.2, where you install Wireshark and analyze packet captures. You will write capture filters using exactly the C I D R skills from this lab, plus display filters and traffic visualization. The module three help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. Which skill from this lab will you reuse first in Wireshark?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_1_Network_Addressing_Fundamentals.html
