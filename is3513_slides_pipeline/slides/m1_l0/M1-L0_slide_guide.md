# M1-L0 Slide Guide: Lab 1.0 Document Standards

**Deck ID:** M1-L0
**Title:** Module 1 • Lab 1.0: Document Standards
**Source structure:** Approved outline (12 slides, one video; CP1 to CP7 kept as separate slides)
**Source content:** lab1_0_COMPLETE.json (spring-2027 branch, after the 12-01 cleanup). Nothing here comes from memory.
**Target length:** about 8 minutes narrated (the lab's own time guide is 55 to 85 minutes of student work)
**Last updated:** 2026-12-01

**Conventions.** Kicker on every slide is `lab 1.0`. Professor voice, no character or client named, no em-dashes. No command is read aloud (this lab has none). Acronyms and IDs are spelled with spaces in the Video Script (V M, B I O S, A B C one two three) so ElevenLabs reads the letters; on-slide text collapses them. The title slide's notes are only the opening line, with no heading or preamble. Slide 10 uses the new table layout, styled like the Time Guide table. Sources live only in this guide, as a Source line under each slide. Nothing is printed on the slides and nothing goes in the speaker notes. Where an outside page backs the slide the Source is that page, otherwise it is this lab's own page on the course site. Outside links were opened and checked on 12-01.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 1 • Lab 1.0: Document Standards"

### Video Script
Welcome to Lab 1.0. Last term, the largest avoidable loss on Engagement Packets had nothing to do with security. It was document mechanics. This lab fixes that, once, before it can cost you anything.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_0_Document_Standards.html
---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: two jobs, a laptop check and a repaired document

### Card content
- `kicker`: "lab 1.0"
- `title`: "What This Deck Covers"
- `subhead`: "Mechanics, learned once"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Check your machine, then fix a document."
- `lead`: "This lab has two jobs: confirm you can run the course, and teach document mechanics before they cost you points."

### Bullets
- Four hardware checks before Lab 1.1.
- Five planted faults in a sandbox Word document.
- Fields, captions, citations, and your identity on a file.
- An unlimited-attempt quiz is the whole grade.

### Video Script
Here is the map. First, a five minute check of the computer you plan to use, because everything after Lab 1.1 runs inside a virtual machine. Then the main event: a practice document with faults planted in it, the same faults that cost real points on real packets. You will find them, fix them with Word's own tools, and learn to prove the document is clean before you hand it in. The lab's own time guide runs from fifty-five to eighty-five minutes. Nothing you do to the practice document is submitted. The only graded piece is a quiz you can take as many times as you need.

### Key Terms
- Sandbox: a practice document you cannot break in any way that matters.
- Mechanics: the parts of a report that are graded on how they are built, not on what they say.

### Think About This
1. Which part of a report do you trust Word to keep correct on its own, and which part do you check by hand?
2. What would a client think about a table of contents that does not match the document?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_0_Document_Standards.html

---

## Slide 3: Pre-Flight Check

**Layout:** concept
**Image:** NEW: four gauges on a laptop (memory, disk, processor, virtualization)

### Card content
- `kicker`: "lab 1.0"
- `title`: "Pre-Flight Check"
- `subhead`: "Know in week one, not week three"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Four checks decide whether your machine can host Kali."
- `lead`: "Most labs run inside a virtual machine, so this is the one hardware check."

### Bullets
- Memory: the VM gets 4096 megabytes, and eight gigabytes total is workable.
- Free disk: an 80 gigabyte virtual disk that grows as you use it.
- Processor: Intel or AMD takes amd64, Apple Silicon takes arm64.
- Virtualization: on Windows it must be enabled in BIOS or UEFI.

### Video Script
Checkpoint one is the only part of this lab about hardware. You are checking four things about the computer you intend to use this term: how much memory it has, how much free disk it has, what kind of processor it has, and, on Windows, whether virtualization is switched on. Lab 1.1 asks you to build a Kali Linux virtual machine, and nearly every lab after it runs inside that machine. The processor check matters most, because it decides which Kali image you download, and the wrong one will not boot. Apple Silicon Macs need the arm64 image no matter which hypervisor you use. Take a screenshot of each check and save it as a file, not a copy on the clipboard. And if your machine falls short on anything, post in the module one help channel now. Every fix takes time, and none of them work well the night before Lab 1.1 is due.

### Key Terms
- Virtualization: the processor feature that lets one computer run another operating system inside it.
- BIOS or UEFI: the firmware settings that sit below the operating system, where virtualization is switched on.
- Architecture: the processor family, amd64 for Intel and AMD, arm64 for Apple Silicon.

### Think About This
1. Why does the course ask you to check this in week one?
2. Which of the four checks could you not fix in an afternoon?

**Source:** https://support.microsoft.com/en-us/windows/experience/enable-virtualization-on-windows

---

## Slide 4: Open the Sandbox

**Layout:** concept
**Image:** NEW: a document with a navigation panel down the left side

### Card content
- `kicker`: "lab 1.0"
- `title`: "Open the Sandbox"
- `subhead`: "One panel tells you if the document is healthy"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "The pane and the table of contents read one source."
- `lead`: "Keep the pane open and you catch a problem in ten seconds instead of an hour."

### Bullets
- Open the sandbox in desktop Word, not a browser.
- Maximize the window so the ribbon keeps its labels.
- Turn on the Navigation Pane and leave it open all lab.
- Nothing here is submitted, so break it on purpose.

### Video Script
Checkpoint two is setup, and it is short. Download the sandbox document from the assignment sheet and open it in desktop Word. Not a browser, not Google Docs, not Preview. Maximize the window, because in a narrow window Word shrinks the ribbon to unlabeled icons. Then turn on the Navigation Pane and leave it open. Here is why that one panel matters. The Navigation Pane and the table of contents are built from the same thing, heading styles. Whatever is wrong in the pane will be wrong in the table of contents, so the pane is your early warning. If the file opens in Protected View, click Enable Editing, or you cannot change anything.

### Key Terms
- Heading style: the formatting label Word uses to decide what counts as a section.
- Navigation Pane: the panel that lists every section Word thinks your document has.

### Think About This
1. What does the pane show you that the page itself hides?
2. Why open the file in desktop Word and not a browser?

**Source:** https://support.microsoft.com/en-us/word/use-the-navigation-pane-in-word

---

## Slide 5: Read the Four Pairs

**Layout:** concept
**Image:** NEW: right way and wrong way side by side, four times

### Card content
- `kicker`: "lab 1.0"
- `title`: "Read the Four Pairs"
- `subhead`: "The right way next to the wrong way"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Each mechanic appears twice: right and wrong."
- `lead`: "The sandbox puts both versions side by side so you can see the difference in the pane."

### Bullets
- Captions: one styled as a heading shows up as a section.
- The blank heading: an empty paragraph with a heading style.
- Cross-references: Word computed it, or somebody typed it.
- Citations: a real one shades gray when you click it.

### Video Script
Checkpoint three is reading, not fixing. The sandbox has four pairs, and in each pair one version is correct and one is the way that costs points. A caption styled as a heading appears in the Navigation Pane as if it were a section. A blank paragraph carrying a heading style is invisible in the body but shows up as an empty entry in the pane. A cross-reference might say Figure one because Word computed it, or because somebody typed it, and they look identical until the figures move. Citations work the same way. Here is the trick that sorts all of it: click. A real field shades gray when the cursor enters it, and typed text does not. If you are ever unsure whether something in your own packet is real, click it.

### Key Terms
- Field: content Word computes and can refresh, such as a caption number or a citation.
- Cross-reference: a live link to a figure or section that renumbers when things move.

### Think About This
1. Which of the four faults would you miss by reading the page alone?
2. What does gray shading tell you when you click?

**Source:** https://support.microsoft.com/en-us/office/add-format-or-delete-captions-in-word-82fa82a4-f0f3-438f-a422-34bb5cef9c81

---

## Slide 6: Repair the Five Planted Faults

**Layout:** concept
**Image:** NEW: toolbox over a document, built-in tools only

### Card content
- `kicker`: "lab 1.0"
- `title`: "Repair the Five Planted Faults"
- `subhead`: "Built-in tools, not manual formatting"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Fix every fault with Word's own tools."
- `lead`: "Each fault appeared in real packets last term and cost points unrelated to the security work."

### Bullets
- Reset the blank heading and the heading-styled caption to Normal.
- Insert a hardware screenshot and give it a real caption.
- Replace the typed cross-reference with a real one.
- Replace the typed citation with a real one.

### Video Script
Checkpoint four is the whole lab. You will repair every planted fault using Word's built-in tools instead of formatting things by hand. Click into a bad heading and set it back to Normal rather than dragging a selection, because highlighting a heading plus the line under it can create a new blank entry while you fix the old one. Insert one of your hardware screenshots from checkpoint one and give it a caption using the caption tool, and let Word supply the word Figure and the number. Then replace the typed cross-reference and the typed citation with real ones from the References tab. The reason to do all this the proper way comes in the next checkpoint, and it is the payoff of the lab.

### Key Terms
- Insert Caption: the Word tool that numbers a figure and makes it available to cross-references.
- Citation manager: the Word tool that stores sources and builds the reference list for you.

### Think About This
1. Why is clicking into a heading safer than drag-selecting it?
2. What do you give up when you type a figure number by hand?

**Source:** https://support.microsoft.com/en-us/word/create-a-cross-reference

---

## Slide 7: Update Every Field

**Layout:** concept
**Image:** NEW: a refresh arrow looping through a table of contents

### Card content
- `kicker`: "lab 1.0"
- `title`: "Update Every Field"
- `subhead`: "The step people skip"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Fields do not update themselves."
- `lead`: "A table of contents built before you finished writing describes a document you no longer have."

### Bullets
- Select everything and update every field.
- Update the table of contents as an entire table, not page numbers only.
- The Navigation Pane and the table of contents must match.
- Add a figure and watch the numbers renumber themselves.

### Video Script
Checkpoint five is the habit that earns its keep. Fields do not update themselves. A table of contents you built before you finished writing is a table of contents for a document you no longer have. So select the whole document, update every field, and then update the table of contents as an entire table, because the page numbers only option will not pick up sections you added or removed. Read the Navigation Pane from top to bottom. No blank entries, no captions. Then read the table of contents. It should match the pane exactly. Finally, add a figure above your first one and update again, and watch the captions and the cross-reference renumber on their own. That is what you bought by doing it properly. Make this the last thing you do before you save any packet, every time. It costs five seconds. If the update keys do nothing on your laptop, your function keys are probably set to media controls, so hold Function as well.

### Key Terms
- Update field: the command that makes Word recompute numbers, captions, and the table of contents.

### Think About This
1. When in your own workflow does this step belong?
2. What breaks silently if you skip it?

**Source:** https://support.microsoft.com/en-us/word/update-fields

---

## Slide 8: Set Your Document Identity

**Layout:** concept
**Image:** NEW: a document tag showing an ID

### Card content
- `kicker`: "lab 1.0"
- `title`: "Set Your Document Identity"
- `subhead`: "Your ID, not your filename"
- `section_kicker`: "CHECKPOINT 6"
- `card_heading`: "Your abc123 identifies the file as yours."
- `lead`: "Practice it here, where it does not count."

### Bullets
- Open document properties and add your ID to the Author field.
- Word appends it to the existing author, which is expected.
- Set the custom property to your ID, then save.
- Use your own ID, never the literal placeholder.

### Video Script
Checkpoint six is two small settings. Your work in this course is identified by your A B C one two three, the ID you use to log into Canvas, not by your filename. Later it also has to match the hostname visible in your screenshots, so together they tie a document to the machine that produced its evidence. Open the document properties, add your ID to the Author field, and set the custom property. Word appends your ID to the author that is already there rather than replacing it. That is expected, so leave it. And use your own ID. Last term, packets that kept the literal placeholder text could not be matched to the student who wrote them.

### Key Terms
- Document properties: the metadata stored inside a Word file, including the author and custom fields.

### Think About This
1. Why does the course tie a file to a hostname and an ID?
2. What happens to a packet that cannot be matched to you?

**Source:** https://support.microsoft.com/en-us/office/collab-files/view-or-change-the-properties-for-an-office-file

---

## Slide 9: Take the Lab 1.0 Quiz

**Layout:** concept
**Image:** NEW: a quiz with an unlimited retry loop

### Card content
- `kicker`: "lab 1.0"
- `title`: "Take the Lab 1.0 Quiz"
- `subhead`: "The graded part of the lab"
- `section_kicker`: "CHECKPOINT 7"
- `card_heading`: "The quiz is the whole grade, and attempts are unlimited."
- `lead`: "Nothing you did to the sandbox is submitted or looked at."

### Bullets
- Take the quiz in Canvas as many times as you need.
- Your highest score counts.
- A miss returns the rule, not the answer.
- Retake until you reach 100.

### Video Script
Checkpoint seven is the quiz, and it is the graded part of the lab. Take it in Canvas. Attempts are unlimited and your highest score counts. When you miss something, you get an explanation of the rule instead of the answer, so read it, go back to the sandbox, and try the thing it describes. This is the only unlimited-attempt quiz in the course, and there is a reason. This is mechanics, and mechanics have one published right answer. Every other assessment judges work you performed. So take advantage of it, and retake until you have one hundred.

### Key Terms
- Unlimited attempts: you may retake the quiz, and only your highest score counts.

### Think About This
1. Why is this quiz the one place the course allows unlimited attempts?
2. What will you do with a missed question?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_0_Document_Standards.html

---

## Slide 10: Pre-Flight Captures

**Layout:** table (NEW layout, styled like the Time Guide table; columns and rows as below, no total row)
**Image:** none

### Card content
- `kicker`: "lab 1.0"
- `title`: "Pre-Flight Captures"
- `subhead`: "Four saved files, not four clipboard copies"
- `columns`: "Capture | What it shows"

### Rows
1. `Memory` | Installed memory
2. `Free disk` | Free storage space
3. `Processor` | Chip or processor type
4. `Virtualization` | Windows only: enabled or disabled

### Video Script
Lab 1.0 asks for only four captures, all from checkpoint one: your memory, your free disk, your processor type, and on Windows your virtualization status. Each one should be a saved image file on your computer. A snip that only lives on the clipboard disappears the moment you copy anything else. You will insert one of these into the sandbox in checkpoint four, so make sure you can find them.

### Key Terms
- None.

### Think About This
1. Where did you save yours?
2. Which one would you redo if Lab 1.1 told you something different?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_0_Document_Standards.html

---

## Slide 11: Submitting Lab 1.0

**Layout:** guide

### Card content
- `kicker`: "lab 1.0"
- `title`: "Submitting Lab 1.0"
- `subhead`: "Nothing to upload, one quiz to take"

### Callouts
1. `PRE-FLIGHT` | Four checks, four files | Memory, free disk, processor, and on Windows virtualization. Post in the module one help channel in week one if anything fell short.
2. `SANDBOX` | Check it yourself | The pane has no blank entries or captions, the table of contents matches it, and your ID is in the Author field and the custom property. It is never submitted.
3. `QUIZ` | The whole grade | Take the Lab 1.0 quiz in Canvas. Attempts are unlimited and your highest score counts.

### Video Script
Here is what finishing looks like. First, your four pre-flight checks and the saved image for each, with a post in the help channel in week one if anything came up short. Second, a sandbox you have verified yourself: no blank entries, no captions in the pane, a table of contents that matches, and your ID in the document properties. You never submit it. Third, the quiz. That is the entire grade for this lab, and you can retake it until you have a hundred.

### Key Terms
- None.

### Think About This
1. What would you check one more time before the quiz?
2. What habit from this lab will you carry into your first packet?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_0_Document_Standards.html

---

## Slide 12: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 1.0"
- `title`: "What's Next"
- `subhead`: "Lab 1.1 builds your Kali environment"
- `philo_kicker`: "PRACTICE, THEN ASK"
- `philo_heading`: "Most labs from here run inside your virtual machine."
- `philo_body`: "If your machine fell short in the pre-flight, tell me now, while there is still time to do something about it."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-1-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Lab 1.1, where you build the Kali Linux virtual machine that most later labs run in. If your pre-flight turned up a problem, tell me this week. The module one help channel on Discord is the main place to ask. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom. See you in Lab 1.1.

### Key Terms
- None.

### Think About This
1. Which help channel will you try first?
2. What would you want to know before you start Lab 1.1?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab1_0_Document_Standards.html
