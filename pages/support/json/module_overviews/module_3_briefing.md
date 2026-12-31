## The client

We're going back to Gulf Coast Healthcare Partners, the Houston network with three hospitals, fifteen clinics and about 2.1 million patient records.

After their ransomware attack 18 months ago, they moved their patient portal to Microsoft Azure, hosted by a company called LoneStar DevOps. An audit by the Office for Civil Rights is coming, and their own team has flagged some odd network patterns they can't explain.

@jennifer-walsh|Jennifer Walsh|CISO, Gulf Coast Healthcare|The OCR auditors will ask about our cloud traffic. I need evidence that we know what's flowing to Azure. Not assumptions, evidence.

@thomas-kowalski|Thomas Kowalski|VP Infrastructure, Gulf Coast Healthcare|After the ransomware, I moved everything I could to cloud. Tell me it was the right call, and tell me what I should be watching.

Thomas made that call himself. Be honest with him, and be constructive.

## What we owe them

A network traffic analysis of the portal, and a clear answer to one question: should Jennifer escalate, or stand down? You get there in three parts, each graded on its own: two training labs, then the engagement.

## Ground rules

On the live portal, do what the assignment page asks and nothing beyond it. You need your Kali VM. Put every capture from all three assignments in one folder, Module3_Screenshots. Anything you capture from Kali has to show your abc123. We know it won't show up in your Wireshark screenshots, because Wireshark runs on your own computer, and that's okay here.

## Lab 3.1: Network Addressing Fundamentals (about 2 to 3 hours)

@derek-mitchell|Derek Mitchell|Blue Team Lead, NEXUS Security|CIDR isn't just math. It's how you define your attack surface.

You can't read traffic until you can read addresses.

- **Number systems:** convert between decimal, binary and hexadecimal.
- **CIDR:** work out how big a network is, where it starts and where it ends.
- **Subnetting:** split a network into smaller pieces and list every one.
- **Check your math** with the MX Toolbox subnet calculator.
- **Document your own networks:** address, gateway and DNS for both your computer and Kali.
- **Draw the path** from your Kali VM to Gulf Coast's portal in Azure.

This is screenshots 01 through 06, plus a Canvas quiz. Learn the method, because the quiz can ask you to calculate.

## Lab 3.2: Protocol Analysis Tools (about 3 to 4 hours)

This is Wireshark. Install it on your own computer, not inside Kali. In the engagement you'll capture traffic leaving your machine, and Kali's virtual adapter won't show you that.

@carmen-vega|Carmen Vega|Junior Analyst, NEXUS Security|I once captured on the wrong interface for 30 minutes. Check your interface BEFORE you start.

You'll learn:

- **Two kinds of filters.** A capture filter limits what you record. A display filter limits what you see. They use different syntax.
- **Six protocols:** TCP, UDP, HTTP, TLS, DNS and ICMP. For each, what it does, which port it uses and whether it's safe.
- **Four techniques:** follow a TCP stream, endpoint statistics, IO graphs and flow graphs.
- **A training capture** with a real problem in it. Find it, and say how you'd fix it.

This is screenshots 07 through 19, and its own quiz. Take notes as you go. They become your Runbook.

## EP 3: the engagement (about 4 to 5 and a half hours)

Now the traffic is real, and the time is billable.

**Set up the document first.** Download the EP 3 template, open it in desktop Word, turn on the Navigation Pane, set your name and abc123 in the document properties, and fill in the cover page.

**Aim your capture.** On your computer, look up the portal's address with nslookup. Start Wireshark on the adapter your traffic really leaves through, with a capture filter for that address.

**Then make traffic from Kali.** Start capturing first, then:

1. SSH into the portal with the account on the assignment page.
2. Browse it over HTTPS, then over plain HTTP.
3. Request the headers both ways with curl, and compare them.
4. Look around the server: the web folders, the Gulf Coast application files and the web server configuration.

**Check before you stop.** Protocol Hierarchy has to show SSH, HTTP and TLS. If something's missing, go back and generate it. Then save the capture file.

These are screenshots 20 through 24.

**Analyze it.** Apply every technique to your live capture: protocol distribution, endpoints, TCP streams, IO graph and flow graph. Rank what you find as Critical, High, Medium or Low. These are screenshots 25 through 30.

If you come across sensitive data, prove you could reach it and leave it where it is. Redact anything sensitive in your evidence.

## The packet

One .docx file, two parts.

**Part I is for us, and it's 40 percent.** A timesheet with the two labs as internal training and EP 3 as billable. A Runbook entry for every tool from all three assignments. An honest Analyst Reflection.

**Part II is for Gulf Coast, and it's 60 percent.** Executive Summary, Methodology, Findings, Risk Analysis, Recommendations and an Appendix.

- The **Executive Summary** is one page at most, for people who don't read packet captures. Answer the question: escalate or stand down.
- **Findings** are numbered and ordered by severity, each with packet or screenshot evidence and business impact.
- **Risk Analysis** weighs likelihood against impact. Rate each finding on its own merits.
- **Recommendations** separate Monday morning fixes from next quarter's budget.

## Where people lose points

- **References.** You need at least 10, each one cited in the text. The textbook doesn't count. Collect them while you do the labs, not the night it's due.
- Fewer than 20 qualifying screenshots.
- A leftover duck. One costs 10 percent.
- An Executive Summary that runs past one page.
- A claim your own evidence doesn't support.
- Hand-typed captions or references, fields not updated, or a PDF.

Submit at least ten minutes early, then open the file in Canvas to confirm it's the right one. Late work is not accepted.

## Help

AI can explain a filter or decode an error. It doesn't write your report or fake your evidence. When you're stuck: #module-3-help on Discord, email for anything private, a one-on-one, or the Tuesday drop-in at 6:00 p.m. Central.

## Action items

1. **Get ready:** confirm your Kali VM works and create Module3_Screenshots.
2. **Lab 3.1:** number systems, subnetting, your network details and the diagram. Screenshots 01 through 06, then the quiz.
3. **Lab 3.2:** install Wireshark on your computer, practice filters and techniques. Screenshots 07 through 19, then the quiz.
4. **EP 3 setup:** download the template, set the document properties, fill in the cover.
5. **Capture:** generate the traffic and check for SSH, HTTP and TLS. Screenshots 20 through 24.
6. **Analyze:** apply every technique and rank your findings. Screenshots 25 through 30.
7. **Write the packet:** internal section for us, client deliverable for Gulf Coast.
8. **Check and submit:** references, screenshots, ducks, fields, Word format, then confirm the upload.

Log your hours as you go. All three assignments land on the EP 3 timesheet.
