# M3-L2 Slide Guide: Lab 3.2 Protocol Analysis Tools

**Deck ID:** M3-L2
**Title:** Module 3 • Lab 3.2: Protocol Analysis Tools
**Source structure:** DRAFT outline, 15 slides, built from the lab JSON's five checkpoints and the art plan in `M3-L1_L2_L3_image_prompts.md` (generated art on slides 2 and 5). Same shape as the other lab decks, with real screenshots on every step slide. Needs John's review.
**Source content:** pages/labs/json/lab3_2_COMPLETE.json (spring-2027 branch). Nothing here comes from memory.
**Target length:** about 9 minutes narrated (the lab's own time guide is 3 to 4 hours of student work)
**Last updated:** 2026-12-03

**Conventions.** Kicker on every slide is `lab 3.2`. Professor voice, no character or client named, no em-dashes. Filter strings, commands and menu paths are never read aloud and none appears on a slide; the assignment sheet owns them. Protocol names are spelled in the Video Script so ElevenLabs reads the letters (T C P, U D P, H T T P, T L S, D N S, I C M P, F T P, P C A P, I P, V M, A B C one two three); on-slide text collapses them. No student-specific answer is stated: the training capture's finding is described only as "the issue in the exercise", never revealed. Slide 13 uses the table layout with every entry listed, 13 rows. Sources live only in this guide. Outside links were opened and checked on 12-03, and each Source line backs only what that page says.

**Screenshot count.** Thirteen numbered entries (07 to 19), every one listed individually on slide 13 continuing Module 3 after Lab 3.1's 01 to 06. Entry 13 is the same view as 08 and needs no new capture, so twelve real captures are filed under Screenshots/Lab 3.2 (`fig-01` to `fig-12`). Mapping: fig-01=07, fig-02=08, fig-03=09, fig-04=10, fig-05=11, fig-06=12, fig-07=14, fig-08=15, fig-09=16, fig-10=17, fig-11=18, fig-12=19.

---

## Slide 1: Title

**Layout:** title
**Image:** REUSE title background (default)

### Card content
- `course_id`: "IS3513"
- `course_name`: "Information Assurance and Security"
- `subtitle`: "Module 3 • Lab 3.2: Protocol Analysis Tools"

### Video Script
Welcome to Lab 3.2. This is your Wireshark deep dive: how to capture traffic, filter it, take it apart, and see the patterns in it.

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 2: What This Deck Covers

**Layout:** concept
**Image:** NEW: lab32-02-packet-microscope.png (see M3-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 3.2"
- `title`: "What This Deck Covers"
- `subhead`: "Capture, filter, dissect, visualize"
- `section_kicker`: "ORIENTATION"
- `card_heading`: "Read traffic the way a SOC analyst does."
- `lead`: "Wireshark is the industry-standard protocol analyzer."
- (bullets below)

### Bullets
- Install Wireshark on your host and pick the right interface.
- Use capture filters and display filters.
- Catalog six common protocols.
- Rebuild conversations and chart traffic, then analyze a training capture.

### Video Script
This lab is your Wireshark deep dive. By the end you will know how to capture, filter, dissect and visualize network traffic the way a S O C analyst does. SOC analysts, incident responders and penetration testers all rely on this tool daily. There are five checkpoints. You install Wireshark and learn to choose the right interface. You learn the two kinds of filters. You catalog six common protocols by capturing and filtering each one. You use four advanced views that turn packets into patterns. And you analyze a training capture and find a real security issue. The lab's own time guide runs three to four hours. Everything you learn here carries straight into the next engagement.

### Key Terms
- Protocol analyzer: a tool that captures and decodes network traffic.
- Packet capture: a recording of traffic that can be analyzed later.

### Think About This
1. Why does an analyst need to see individual packets at all?
2. Which of the five checkpoints sounds hardest to you?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 3: Install and Pick an Interface

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-01-wireshark-interfaces.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "Install and Pick an Interface"
- `subhead`: "Install on your host, not the VM"
- `section_kicker`: "CHECKPOINT 1"
- `card_heading`: "Capture on the interface that is actually live."
- `lead`: "Wireshark goes on your host operating system, even though Kali has a copy."
- (bullets below)

### Bullets
- Install with the default options and allow the capture driver.
- Find the live interface by its activity graph.
- Ignore the virtual adapters your hypervisor adds.
- Circle your active interface in the capture.

### Video Script
Checkpoint one is installing Wireshark on your host operating system. Kali already has a copy, but in the engagement you will capture traffic flowing between your host and a cloud server, and your Kali network adapter is virtualized. Capturing from the host gives you the complete picture. Because these captures come from the host, they do not need your V M name in them. Install with the default options, and allow the capture driver on Windows or grant the permissions on macOS. Then look at the interface list. The little graph beside each name shows which one is live. Choosing the wrong interface is the number one beginner mistake, so check before you start. Ignore the virtual adapters your hypervisor adds, and use your Wi-Fi or Ethernet. Circle your active interface and save the capture.

### Key Terms
- Interface: a network connection a computer can capture traffic on.
- Virtual adapter: a software network connection added by a hypervisor.

### Think About This
1. Why capture on the host instead of inside the VM?
2. How can you tell which interface is live?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 4: Capture and Display Filters

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-02-dns-filter.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "Capture and Display Filters"
- `subhead`: "Two filters, two languages"
- `section_kicker`: "CHECKPOINT 2"
- `card_heading`: "One filter records. The other displays."
- `lead`: "A large capture can hold millions of packets, so filtering is what separates efficient analysts from drowning ones."
- (bullets below)

### Bullets
- A capture filter works while recording and keeps only matches.
- A display filter works afterward and hides everything else.
- They use different syntax, so never mix them.
- The display filter bar turns red when your syntax is wrong.

### Video Script
Checkpoint two is the difference between the two kinds of filter. A capture filter is applied during the capture and limits what Wireshark records, so non-matching packets are never kept. A display filter is applied after the capture and limits what you see. They are different languages, and mixing them up is a common pitfall: using one kind in the other's box fails. Capture filters use the library syntax that tools like this share. Display filters are specific to Wireshark, with protocol names in lowercase and a double equals sign for equality. The display filter bar turns green when your filter is valid and red when it is not, and an expression builder beside the bar can construct one for you. Run a capture for about thirty seconds while you browse, and also use a command line tool to fetch a plain web page, so there is unencrypted traffic to find. Then apply the filters on the sheet and capture the D N S view.

### Key Terms
- Capture filter: a rule that limits what is recorded.
- Display filter: a rule that limits what is shown after capture.

### Think About This
1. When would you prefer a capture filter over a display filter?
2. What does a red filter bar tell you?

**Source:** https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html

---

## Slide 5: Cataloging Protocols

**Layout:** concept
**Image:** NEW: lab32-05-filter-lanes.png (see M3-L1_L2_L3_image_prompts.md)

### Card content
- `kicker`: "lab 3.2"
- `title`: "Cataloging Protocols"
- `subhead`: "Know normal to spot abnormal"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Learn what each protocol looks like when it is healthy."
- `lead`: "You cannot recognize an anomaly until you have a baseline."
- (bullets below)

### Bullets
- Six protocols: TCP, UDP, HTTP, TLS, DNS and ICMP.
- For each, note its purpose, its ports and a security assessment.
- Generate the traffic yourself, then filter for it.
- This becomes the core of your tool documentation.

### Video Script
Checkpoint three builds your baseline. Security analysts have to recognize normal protocol behavior to spot anything abnormal, and you will reference this knowledge during investigations and threat hunting. You catalog six protocols: T C P, U D P, H T T P, T L S, D N S and I C M P. For each one you document its purpose, its ports and a security assessment, and you capture the filtered traffic. The picture shows the idea: one stream of mixed traffic sorted into lanes by protocol. You generate the traffic yourself. A command line fetch shows the T C P handshake. A name lookup produces U D P and D N S. Browsing shows T L S. And I C M P will not appear from normal browsing, so you have to generate it with a ping while the capture runs. The result becomes the core of the tool documentation in your engagement packet.

### Key Terms
- Baseline: what normal looks like, to compare against.
- Port: a number that identifies a service on a host.

### Think About This
1. Why do you need a baseline before you can find an anomaly?
2. Which of the six protocols is easiest to generate on demand?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 6: TCP and UDP

**Layout:** concept
**Image:** REAL SCREENSHOTS: fig-03-tcp-filter.png, fig-04-udp-filter.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "TCP and UDP"
- `subhead`: "Reliable and fast"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Two ways to move data, two looks in Wireshark."
- `lead`: "TCP sets up a connection first. UDP just sends."
- (bullets below)

### Bullets
- TCP opens with a three-way handshake.
- UDP has no handshake and no delivery guarantee.
- Apply each filter and capture the result.
- Record purpose, ports and a security assessment.

### Video Script
Start with the two transport protocols. T C P sets up a connection before it sends data, with a three-way handshake you can watch in the capture, and it guarantees delivery. U D P skips the handshake and just sends, which makes it faster but offers no delivery guarantee. Many lookups and streaming services use it. Generate T C P by fetching a plain web page with the command line tool, and U D P with a name lookup. Apply each filter, capture the filtered traffic, and write down the purpose, the ports and your security assessment for each. Watch how different the two look on screen.

### Key Terms
- Three-way handshake: the exchange that opens a T C P connection.
- Transport protocol: a protocol that moves data between two hosts.

### Think About This
1. Why would a service choose U D P despite no guarantee?
2. What does a missing handshake tell you?

**Source:** https://www.rfc-editor.org/rfc/rfc9293

---

## Slide 7: HTTP and TLS

**Layout:** concept
**Image:** REAL SCREENSHOTS: fig-05-http-filter.png, fig-06-tls-filter.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "HTTP and TLS"
- `subhead`: "Readable and sealed"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "The same web, in the open and encrypted."
- `lead`: "Plain HTTP can be read by anyone on the path. TLS cannot."
- (bullets below)

### Bullets
- HTTP traffic is cleartext, so its content is visible.
- TLS traffic is encrypted, so you see the exchange but not the content.
- Almost every site now uses TLS.
- Capture each filtered view for your catalog.

### Video Script
Next, the web in two forms. H T T P travels in cleartext, so anyone who can see the traffic can read it. T L S wraps the same traffic in encryption, so you can see that an exchange happened but not what was said. Almost every website now uses T L S, which is why you fetched a plain page deliberately, so the H T T P filter has something to find. Apply each filter and capture the result. In your assessment, compare what an observer learns from each. That contrast is the whole argument for encrypting data in transit.

### Key Terms
- Cleartext: data sent without encryption.
- Encryption in transit: protecting data while it moves across a network.

### Think About This
1. What can an observer still learn from T L S traffic?
2. Why does the lab have you fetch a plain page on purpose?

**Source:** https://top10.owasp.org/2021/A02_2021-Cryptographic_Failures/

---

## Slide 8: DNS and ICMP

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-07-icmp-filter.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "DNS and ICMP"
- `subhead`: "Names, and pings you must create"
- `section_kicker`: "CHECKPOINT 3"
- `card_heading`: "Some traffic appears on its own. Some you have to cause."
- `lead`: "Name lookups show up all the time. ICMP will not appear until you ping."
- (bullets below)

### Bullets
- DNS is the lookup that turns names into addresses.
- Your DNS capture from the last checkpoint counts here too.
- ICMP carries error and test messages such as ping.
- Start the capture first, then run the ping.

### Video Script
Two more protocols. D N S turns names into addresses, and you already captured it in checkpoint two, so that same view counts for the catalog and there is no new capture to take. I C M P carries error and test messages, and the most familiar example is ping. I C M P will not show up in normal browsing, so you have to generate it. Start the capture first, then run a ping while it records, then stop and apply the I C M P filter. The pitfall is simple: if you see nothing, you probably pinged before the capture was running. Save the capture, and write the purpose, ports and security assessment for both.

### Key Terms
- D N S: the system that translates names into addresses.
- I C M P: a protocol for network error messages and tests such as ping.

### Think About This
1. Why might an attacker care about D N S traffic?
2. Why does I C M P need a deliberate ping to appear?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 9: Follow TCP Stream

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-08-tcp-stream.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "Follow TCP Stream"
- `subhead`: "Read the whole conversation"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Rebuild a conversation from its packets."
- `lead`: "Basic filtering shows packets. Advanced views show patterns and behavior."
- (bullets below)

### Bullets
- Pick an unencrypted packet and follow its stream.
- Client requests show in red, server responses in blue.
- Analysts use this to read cleartext credentials.
- A stream of encrypted traffic shows gibberish, which is encryption working.

### Video Script
Checkpoint four is four advanced techniques, and the first is following a stream. Choose an unencrypted packet, and Wireshark reassembles the whole conversation between the two endpoints. Client requests appear in red and server responses in blue. This is how analysts read cleartext credentials in unencrypted traffic. Try it on an encrypted stream and you get gibberish, which is not a mistake, it is encryption doing its job, so choose plain H T T P for readable content. Capture the stream window showing the color coding.

### Key Terms
- Stream reassembly: rebuilding a conversation from its individual packets.
- Endpoint: one end of a network conversation.

### Think About This
1. Why does the same technique fail on encrypted traffic?
2. What would you look for in a readable stream?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 10: Endpoints and IO Graphs

**Layout:** concept
**Image:** REAL SCREENSHOTS: fig-09-endpoints.png, fig-10-io-graph.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "Endpoints and IO Graphs"
- `subhead`: "Who is loud, and when"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "Statistics turn packets into patterns."
- `lead`: "These views show who talks the most and how traffic changes over time."
- (bullets below)

### Bullets
- Endpoint statistics, sorted, reveal the top talkers.
- Top talkers help you spot a suspicious high-volume host.
- An IO graph shows spikes, beaconing and exfiltration patterns.
- Add a second line with a custom filter.

### Video Script
Two statistics views. The endpoint view lists every host in the capture, and sorting by packets or bytes shows your top talkers, which is how you identify a suspicious high-volume host during incident response. The I O graph plots traffic over time. It shows spikes, regular beaconing patterns and possible data exfiltration. Start with the default all-packets line, then add a second line with your own D N S filter in a different color, so you can see one protocol against the whole. Make sure you have enough data first, because a ten second capture will not show meaningful patterns.

### Key Terms
- Top talker: a host that sends or receives the most traffic.
- Beaconing: regular, repeated traffic often tied to malware checking in.

### Think About This
1. What would a sudden spike on the graph suggest?
2. Why does a short capture make a poor graph?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 11: Flow Graphs

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-11-flow-graph.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "Flow Graphs"
- `subhead`: "See the sequence"
- `section_kicker`: "CHECKPOINT 4"
- `card_heading`: "A flow graph shows who said what, in order."
- `lead`: "Use it to understand handshakes, retransmissions and connection sequences."
- (bullets below)

### Bullets
- Choose the T C P flow type.
- Limit it to your current display filter.
- Filter first, or the graph is overwhelming.
- Capture the sequence between hosts.

### Video Script
The last advanced view is the flow graph. It draws the packets between hosts as a sequence, which helps you understand handshakes, retransmissions and the order of a connection. Choose the T C P flow type, and turn on the option that limits the graph to your current display filter. Apply a filter first, because an unfiltered capture produces an overwhelming graph that no one can read. Capture the sequence between hosts. This is where the three-way handshake you read about becomes something you can see.

### Key Terms
- Flow graph: a diagram of packets exchanged between hosts, in order.
- Retransmission: a packet sent again because the first was lost.

### Think About This
1. How does a handshake appear in a flow graph?
2. When would a retransmission matter to an analyst?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 12: Training Capture Analysis

**Layout:** concept
**Image:** REAL SCREENSHOT: fig-12-credential-finding.png

### Card content
- `kicker`: "lab 3.2"
- `title`: "Training Capture Analysis"
- `subhead`: "Find the issue"
- `section_kicker`: "CHECKPOINT 5"
- `card_heading`: "Practice on a controlled capture before the real one."
- `lead`: "In the engagement you will analyze live traffic. This exercise prepares you to find a real issue."
- (bullets below)

### Bullets
- Download the training capture to your host and open it.
- Isolate the traffic, then follow its stream.
- Find the security issue in the login exchange.
- Document what it is, why it is a problem and your fix.

### Video Script
Checkpoint five is your practice case. You download a training capture to your host, open it, and apply the protocol filter named on the sheet to isolate the control traffic. Follow the stream, and look at the login exchange. There is a security issue in it. Do not just find it. Document what you found, why it is a problem, and what remediation you would recommend. Plain data crossing a network is a recognized weakness, and security guidance says to encrypt data in transit and to avoid legacy protocols for sensitive data. Take your last screenshot of the lab showing the finding, and keep your notes, because they feed the tool documentation in your engagement packet.

### Key Terms
- Remediation: the fix for a security issue.
- Legacy protocol: an older protocol that lacks modern protections.

### Think About This
1. Why is it not enough to simply find the issue?
2. What remediation would you recommend, and why?

**Source:** https://top10.owasp.org/2021/A02_2021-Cryptographic_Failures/

---

## Slide 13: Required Screenshots

**Layout:** table (styled like the Time Guide table; no total row)
**Image:** none

### Card content
- `kicker`: "lab 3.2"
- `title`: "Required Screenshots"
- `subhead`: "Numbering continues from Lab 3.1"
- `columns`: "File | What it shows"

### Rows
1. `07-wireshark-interfaces.png` | the interface list, active one marked
2. `08-dns-filter.png` | the filtered D N S view
3. `09-tcp.png` | the T C P filter applied
4. `10-udp.png` | the U D P filter applied
5. `11-http.png` | the H T T P filter applied
6. `12-tls.png` | the T L S filter applied
7. `13-dns.png` | same view as 08, no new capture
8. `14-icmp.png` | the I C M P view from your ping
9. `15-tcp-stream.png` | the followed stream, color coded
10. `16-endpoints.png` | endpoints, top talkers sorted
11. `17-io-graph.png` | two lines, all packets and D N S
12. `18-flow-graph.png` | the T C P flow sequence
13. `19-credential-finding.png` | the issue in the training capture

### Video Script
Here is the evidence list for Lab 3.2. Numbering continues from Lab 3.1, so these start at seven. Entry thirteen is the same view as entry eight, so it needs no new capture, but it stays on the list so your numbering has no gap. Save everything to your Module three screenshots folder as you go, because the Wireshark captures form the tool documentation section of your engagement packet.

### Key Terms
- None.

### Think About This
1. Which capture are you most likely to have to retake?
2. Where will you save them?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 14: Submitting Lab 3.2

**Layout:** guide
**Image:** none

### Card content
- `kicker`: "lab 3.2"
- `title`: "Submitting Lab 3.2"
- `subhead`: "Check the captures, then take the quiz"

### Callouts
1. `CAPTURES` | Check every capture | Each shows the filter applied and the result visible. These come from your host, so no VM name is needed.
2. `NOTES` | Keep your analysis notes | Your protocol catalog and the finding from the training capture go into your tool documentation.
3. `QUIZ` | Take the quiz | Take the Lab 3.2 Quiz in Canvas.

### Video Script
Three things to confirm. First, each capture shows its filter applied and the result clearly. Because these come from Wireshark on your host, they do not need your V M name. Second, keep your protocol catalog and your finding notes, because they feed the tool documentation in your engagement packet. Third, take the Lab 3.2 quiz in Canvas.

### Key Terms
- None.

### Think About This
1. Which capture would you re-check first?
2. What belongs in your notes besides the screenshot?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html

---

## Slide 15: What's Next

**Layout:** support
**Image:** none

### Card content
- `kicker`: "lab 3.2"
- `title`: "What's Next"
- `subhead`: "EP 3 applies every technique"
- `philo_kicker`: "BUILD ON IT"
- `philo_heading`: "Next you analyze live traffic."
- `philo_body`: "EP 3 combines Labs 3.1 and 3.2 with live analysis into a complete engagement packet."

### Channels (label, value; four distinct labels, in this order)
- `DISCORD` | Post in #module-3-help
- `EMAIL` | john.newsom@utsa.edu, private matters only
- `ONE-ON-ONE` | Calendly, online or in person
- `DROP-IN` | Tuesdays 6:00 p.m. CT on Zoom

### Video Script
Next is Engagement Packet three, where you capture live traffic from a cloud environment and apply every technique from this lab, then compile Labs 3.1 and 3.2 and the live analysis into a complete packet. Wireshark is the great equalizer: attackers and defenders use identical analysis techniques, so when you found the exposed login in the training capture, you saw both sides at once. That dual view is the heart of purple team work. The module three help channel on Discord is the main place to ask for help. Email is for private matters only. You can book a one-on-one on Calendly, online or in person. And every Tuesday at six p.m. Central there is an open drop-in on Zoom.

### Key Terms
- None.

### Think About This
1. Which technique will you rely on most in the engagement?
2. Which help channel will you try first?

**Source:** https://jfnewsom.github.io/is3513-assets/pages/labs/Lab3_2_Protocol_Analysis_Tools.html
