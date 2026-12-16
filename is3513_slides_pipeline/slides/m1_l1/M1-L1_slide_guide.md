# M1-L1 Slide Guide: Lab 1.1 Kali Environment Setup

**Deck ID:** M1-L1
**Title:** Module 1 • Lab 1.1: Kali Environment Setup
**Source structure:** Approved outline (11 slides, one video)
**Source content:** lab1_1_COMPLETE.json (spring-2027 branch, after the 12-01 cleanup). Nothing here comes from memory.
**Target length:** about 8 minutes narrated (the lab's own time guide is 85 to 140 minutes of student work)
**Last updated:** 2026-12-01

**Conventions.** Kicker on every slide is `lab 1.1`. Professor voice, no character or client named, no em-dashes. Commands are never read aloud and none appears on a slide: the assignment sheet owns them. Acronyms and IDs are spelled with spaces in the Video Script (V M, A B C one two three) so ElevenLabs reads the letters; on-slide text collapses them. The title slide's notes are only the opening line. Slide 9 uses the new table layout, styled like the Time Guide table. Sources live only in this guide, as a Source line under each slide. Nothing is printed on the slides and nothing goes in the speaker notes. Where an outside page backs the slide the Source is that page, otherwise it is this lab's own page on the course site. Outside links were opened and checked on 12-01.


**Screenshot count.** Seven (01 to 07), per the screenshot table and each checkpoint. The lab JSON checklist line that said four was corrected to seven on 12-01.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 1 • Lab 1.1: Kali Environment Setup"

### Video Script
Welcome to Lab 1.1. By the end of this lab you will own the security platform you will use for the rest of the semester, and you will have built it yourself.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_1_Kali_Environment_Setup.html
---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: a laptop with a second machine glowing inside its screen

### Card content
- `kicker`: "lab 1.1"
- `title`: "What This Deck Covers"
- `subhead`: "Your platform for the semester"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Build Kali, add Docker, prove it works."
- `lead`: "Most hands-on labs this term run inside the environment you build here."

### Bullets
- Choose a hypervisor that fits your computer.
- Download Kali, create the VM, and install it.
- Install Docker for the containerized client targets.
- Verify the whole environment and capture the evidence.

### Video Script
This lab is the foundation for most of the hands-on work in the course. You will choose a hypervisor, which is the software that runs virtual machines, then build a Kali Linux machine inside it. You will install Docker, which we use to run the client systems you will assess, and then verify that everything works and capture the evidence. The lab's own time guide runs from eighty-five to one hundred forty minutes, and the first download alone can take a while, so start it early. If you hit a problem along the way, the lab sheet lists the common ones for each checkpoint.

### Key Terms
- Hypervisor: software that runs virtual machines on your computer.
- Virtual machine: a complete operating system running inside your existing one.

### Think About This
1. Why would a security professional test inside a machine they can throw away?
2. What would you want to be able to undo?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_1_Kali_Environment_Setup.html

---

## Slide 3: Choose Your Hypervisor

**Layout:** concept
**Image:** NEW: one laptop, several hypervisor icons, one chosen

### Card content
- `kicker`: "lab 1.1"
- `title`: "Choose Your Hypervisor"
- `subhead`: "Your computer comes first"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "A virtual machine is a computer inside a computer."
- `lead`: "That isolation is how professionals test tools without risking the machine they live on."

### Bullets
- Describe your computer to an AI assistant and ask for the best fit.
- Check its answer against the hypervisor's official page.
- Install it using the official instructions, then open it.
- Your VM must meet the same requirements whichever you choose.

### Video Script
Checkpoint one is choosing and installing a hypervisor. A virtual machine lets you run a complete operating system inside your existing one, which is how security professionals keep tool testing, malware analysis, and client work away from their primary system. This course does not pick the hypervisor for you. You describe your computer to an AI assistant, it recommends the best fit, and then you check that recommendation yourself against the sources it lists and the hypervisor's official page: does it run on your processor and operating system, what does it cost, and can it meet the requirements. Trust the source, not the AI. If you have no preference, the lab sheet names a default. Whichever you choose, your Kali machine has to meet the same requirements, so check them before you install. Your department requires you to own a laptop that meets its minimum requirements, and setup problems with your own hardware are yours to solve, though the help channels are there.

### Key Terms
- Type 2 hypervisor: a hypervisor that runs as an application on top of your normal operating system.
- Isolation: keeping one environment from affecting another.

### Think About This
1. What would you verify before trusting an AI's recommendation?
2. Which of your computer's specs limits your choices most?

**Source:** https://www.kali.org/docs/virtualization/

---

## Slide 4: Download Kali Linux

**Layout:** concept
**Image:** NEW: a download bar beside an official-site badge

### Card content
- `kicker`: "lab 1.1"
- `title`: "Download Kali Linux"
- `subhead`: "Only from the official source"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "Kali is purpose-built for security testing."
- `lead`: "It arrives pre-loaded with hundreds of tools you will use all semester."

### Bullets
- Get the installer image from the official Kali site only.
- Match the image to your processor, not your hypervisor.
- It is about four gigabytes, so start it early.
- Third-party images can contain malware.

### Video Script
Checkpoint two is a download. Kali Linux is built on Debian and designed for penetration testing and auditing, and it comes with hundreds of security tools already installed. Get the installer image from the official Kali site and nowhere else, because a third-party image can contain malware, and for a security tool that would be an unforgivable mistake. Choose the architecture that matches your processor: the standard 64 bit image for Intel and AMD, and the arm64 image for Apple Silicon. That choice depends on your processor, not on which hypervisor you picked. The file is about four gigabytes and can take ten to thirty minutes, so start it and keep reading while it runs.

### Key Terms
- Installer image: a file containing everything needed to install an operating system.
- Architecture: the processor family the image is built for.

### Think About This
1. Why does a security tool deserve extra care about where you download it?
2. How would you tell that you grabbed the wrong architecture?

**Source:** https://www.kali.org/get-kali/

---

## Slide 5: Create and Configure the VM

**Layout:** concept
**Image:** NEW: a settings panel with a name tag

### Card content
- `kicker`: "lab 1.1"
- `title`: "Create and Configure the VM"
- `subhead`: "Name it with your own ID"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "The VM name has to be visible in your screenshots."
- `lead`: "It appears in your terminal prompt and ties your evidence to you."

### Bullets
- Name the VM with your own abc123, not the placeholder.
- Memory 4 gigabytes minimum, 8 recommended, with 2 or more cores.
- An 80 gigabyte disk, dynamically allocated, on NAT networking.
- Attach the Kali image as the startup disk.

### Video Script
Checkpoint three is creating the virtual machine. Proper configuration affects performance and stability, and one setting matters more than the rest: the name. Name your machine with your own A B C one two three, the ID you use to log into Canvas, not your Banner number and not the placeholder text. That name shows up in your terminal prompt and has to be visible in your screenshots for verification. Give it at least four gigabytes of memory, eight if you can spare it, two or more processor cores, and an eighty gigabyte disk that grows as you use it. Use NAT networking, and attach the Kali image as the startup disk. If the steps your AI assistant gave you differ from the lab's requirements, the lab's requirements win.

### Key Terms
- NAT: a network mode where the VM shares your computer's connection.
- Dynamic allocation: a virtual disk that grows as it fills instead of claiming all its space at once.

### Think About This
1. Why does the course make you put your own ID in the machine's name?
2. What would you check before starting the VM?

**Source:** https://www.kali.org/docs/virtualization/

---

## Slide 6: Install Kali Linux

**Layout:** concept
**Image:** NEW: an installer progress screen

### Card content
- `kicker`: "lab 1.1"
- `title`: "Install Kali Linux"
- `subhead`: "Match the hostname to the VM"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "A proper install keeps the tools stable all semester."
- `lead`: "Follow the assignment sheet exactly, especially names and accounts."

### Bullets
- Choose the graphical install from the boot menu.
- Set the hostname to your abc123, the same as the VM name.
- Create the account exactly as the sheet specifies.
- Use the guided partitioning, install the boot loader, then reboot.

### Video Script
Checkpoint four is the installer, and it takes fifteen to twenty-five minutes, so this is a good time to be patient. Choose the graphical install. When it asks for a hostname, enter your own A B C one two three, exactly the same as your VM name. Create the account exactly as the assignment sheet says. Do not invent your own username or password, because a forgotten password means rebuilding the machine. Use guided partitioning on the whole disk, install the boot loader when it asks, and reboot. When you get to the desktop, you will take your first proof capture: the Kali desktop after login, with a terminal open showing your hostname.

### Key Terms
- Hostname: the name a machine calls itself on a network and in its prompt.
- Boot loader: the small program that starts the operating system.

### Think About This
1. Why must the hostname match the VM name?
2. What would you do if the installer stalled?

**Source:** https://www.kali.org/docs/installation/hard-disk-install/

---

## Slide 7: Install and Verify Docker

**Layout:** concept
**Image:** NEW: shipping containers stacked on a laptop

### Card content
- `kicker`: "lab 1.1"
- `title`: "Install and Verify Docker"
- `subhead`: "Containers for client targets"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Docker lets us run vulnerable systems safely."
- `lead`: "Every module's client engagement uses containers, so this has to work."

### Bullets
- Update and upgrade, then install Docker and Docker Compose.
- Enable the service and add your user to the Docker group.
- Log out and back in so the group change takes effect.
- Verify with the version check and the test container.

### Video Script
Checkpoint five installs Docker. A container is a lightweight, isolated system, and Docker lets us spin up deliberately vulnerable client systems that cannot harm anything else. Each module's client engagement uses them, so without Docker you cannot complete the labs. Update your packages, install Docker and Docker Compose, enable the service, and add your user to the Docker group. Then log out and back in, or reboot. That step is easy to skip and it is the most common cause of permission errors, because until you do it, you would need elevated privileges for every Docker command. Type the commands exactly as they appear in the assignment sheet, or copy and paste them. Finish by confirming the version and running the test container, which should greet you and confirm everything works.

### Key Terms
- Container: an isolated, lightweight environment that shares the host's kernel.
- Docker group: the permission group that lets a user run Docker without elevated privileges.

### Think About This
1. How is a container different from a virtual machine?
2. What error would you expect if you skipped the log out step?

**Source:** https://www.kali.org/docs/containers/installing-docker-on-kali/

---

## Slide 8: System Verification

**Layout:** concept
**Image:** NEW: a checklist of four green checks

### Card content
- `kicker`: "lab 1.1"
- `title`: "System Verification"
- `subhead`: "Catch problems now, not later"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "A working baseline lets you focus on learning."
- `lead`: "Four short checks confirm your environment is ready for the semester."

### Bullets
- Part A: your hostname and your system information.
- Part B: your network interfaces and an internet test.
- Part C: Nmap, Wireshark, and John the Ripper are installed.
- Part D: Docker's version, with no containers running yet.

### Video Script
Checkpoint six verifies the whole environment, and it is worth doing carefully, because catching a configuration problem now beats finding it in the middle of an engagement. There are four short parts. Confirm your hostname and system information. Confirm your network interfaces and that you can reach the internet. Confirm the three security tools are installed: Nmap, Wireshark, and John the Ripper. And confirm Docker's version and that nothing is running yet. Each part gets a screenshot, and in every one your hostname must be visible in the prompt. If a tool is missing, the assignment sheet tells you how to install it. Type the commands exactly as they appear in the sheet.

### Key Terms
- Baseline: a known-good starting state you can compare against later.

### Think About This
1. Why does the course ask for your hostname in every screenshot?
2. What would you do first if there were no network?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_1_Kali_Environment_Setup.html

---

## Slide 9: Required Screenshots

**Layout:** table (NEW layout, styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 1.1"
- `title`: "Required Screenshots"
- `subhead`: "Your hostname visible in every one"
- `columns`: "File | What it shows"

### Rows
1. `01-hypervisor-recommendation.png` | AI recommendation for your computer
2. `02-vm-settings.png` | VM configuration with the correct name
3. `03-kali-desktop.png` | Kali desktop after login
4. `04-docker-version.png` | Docker version output
5. `05-system-verification.png` | Hostname and system information
6. `06-network-connectivity.png` | Network interfaces and ping results
7. `07-tool-verification.png` | Tool version checks and docker ps

### Video Script
Here is the evidence list for Lab 1.1. Seven captures, named exactly as shown, taken at the checkpoints we just covered. Your hostname has to be visible in the terminal ones. Save each as an image file as you go, rather than hunting for them at the end.

### Key Terms
- None.

### Think About This
1. Which capture is easiest to forget at the time?
2. Where will you save them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_1_Kali_Environment_Setup.html

---

## Slide 10: Submitting Lab 1.1

**Layout:** guide

### Card content
- `kicker`: "lab 1.1"
- `title`: "Submitting Lab 1.1"
- `subhead`: "Verify it, save the evidence, take the quiz"

### Callouts
1. `ENVIRONMENT` | Verify the build | The VM and hostname use your own abc123, Kali boots to the desktop, and Docker runs the test container.
2. `EVIDENCE` | Save all seven captures | Keep every screenshot from the table together in your Module 1 screenshots folder.
3. `QUIZ` | Keep the VM running | Take the Lab 1.1 Quiz in Canvas. Questions ask about specific outputs you should have seen.

### Video Script
Three things to confirm before you finish. First, the environment: your machine and hostname carry your own ID, Kali boots to the desktop, and Docker runs the test container. Second, your evidence: all seven screenshots from the table, saved together in your Module 1 screenshots folder. Third, the quiz. Take it in Canvas, and keep your virtual machine running while you do, because the questions ask about specific outputs you should have seen.

### Key Terms
- None.

### Think About This
1. Which part of your environment would you re-check first?
2. How will you know you have every capture?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_1_Kali_Environment_Setup.html

---

## Slide 11: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 1.1"
- `title`: "What's Next"
- `subhead`: "Lab 1.2 puts the environment to work"
- `philo_kicker`: "BUILD, THEN USE"
- `philo_heading`: "Reconnaissance tools run inside what you just built."
- `philo_body`: "If anything in your environment is unstable, fix it now, while it is cheap."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-1-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Lab 1.2, Reconnaissance Tool Exploration, which runs entirely inside the environment you just built. So if anything feels unstable, fix it now. The module one help channel on Discord is the main place to ask. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What will you check before you start Lab 1.2?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_1_Kali_Environment_Setup.html
