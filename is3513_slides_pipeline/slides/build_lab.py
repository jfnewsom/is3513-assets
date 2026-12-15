"""build_lab.py - build a lab walkthrough deck from its slide guide.

Usage:  python3 build_lab.py m1_l0 M1-L0 "Lab 1.0 Document Standards"
Reads <dir>/<DECK>_slide_guide.md. Guide text is the single source of truth.
On-slide text collapses spoken acronym spacing (S S H -> SSH); notes keep it.
Title-slide notes are only the opening line. Source lines stay in the guide:
they are not printed on slides and not written to notes.
"""
import os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_lib import DeckBuilder, format_concept_notes, art  # noqa: E402
from shot_frame import frame  # noqa: E402

# slide number -> art id (file <id>.png in the art folder; a slide builds without
# an image until its art exists). Filenames match the *_image_prompts.md files.
# Generated art stays only where there is nothing real to show (the overview and
# quiz/download slides); every walkthrough slide uses a real screenshot (SHOTS).
ART = {
    'M1-L0': {2: 'lab10-02-two-jobs', 9: 'lab10-09-quiz-loop'},
    'M1-L1': {2: 'lab11-02-machine-in-machine', 4: 'lab11-04-official-download'},
    'M1-L2': {2: 'lab12-02-recon-toolbox', 9: 'lab12-09-version-to-exploit'},
    'M1-L3': {2: 'ep1-02-packet-pipeline', 3: 'ep1-03-client-building',
              4: 'ep1-04-two-part-packet', 7: 'ep1-07-target-container'},
    'M2-L1': {2: 'lab21-02-crypto-workbench', 5: 'lab21-05-two-keys-one-lock'},
    'M2-L2': {2: 'lab22-02-key-gate', 4: 'lab22-05-open-vs-locked-key'},
    'M2-L3': {2: 'lab23-02-expired-certificate', 8: 'lab23-05-sign-and-install'},
    'M3-L1': {2: 'lab31-02-address-map', 5: 'lab31-05-subnet-split'},
    'M3-L2': {2: 'lab32-02-packet-microscope', 5: 'lab32-05-filter-lanes'},
    'M3-L3': {2: 'lab33-02-cloud-capture', 9: 'lab33-05-open-vs-sealed'},
    'M4-L1': {2: 'lab41-02-hash-vault', 5: 'lab41-05-dictionary-match'},
    'M4-L2': {2: 'lab42-02-shadow-capsules', 5: 'lab42-05-salt-crystals'},
    'M4-L3': {2: 'lab43-02-risk-ladder', 10: 'lab43-05-weak-vs-strong'},
    'M5-L1': {2: 'lab51-02-scan-sweep', 12: 'lab51-05-risk-matrix'},
    'M5-L2': {2: 'lab52-02-findings-to-report', 13: 'lab52-05-remediation-roadmap'},
}

# slide number -> ([screenshot files], alt text). Files live under SHOTS_DIR
# (override with IS3513_SHOTS_DIR). Several files go side by side in one framed
# image, so the slide still takes a single side_image.
SHOTS_DIR = Path(os.environ.get('IS3513_SHOTS_DIR', '/mnt/user-data/uploads/2027-1-Spring/IS3513/Screenshots'))
L10, L11, L12, L21, L22, L23 = 'Lab 1.0', 'Lab 1.1', 'Lab 1.2', 'Lab 2.1', 'Lab 2.2', 'Lab 2.3'
L31 = 'Lab 3.1'
L32 = 'Lab 3.2'
L33 = 'Lab 3.3'
L41 = 'Lab 4.1'
L42 = 'Lab 4.2'
L51 = 'Lab 5.1'
SHOTS = {
    'M1-L0': {
        3: ([f'{L10}/fig-01-win-taskmgr-performance.png.png'],
            'Windows Task Manager Performance tab showing memory and disk.'),
        4: ([f'{L10}/fig-03-navigation-pane-on.png'],
            'Word with the Navigation Pane open beside the sandbox document.'),
        5: ([f'{L10}/fig-04-pair1-caption-vs-heading.png'],
            'Sandbox pair one: a caption styled as a heading beside a real caption.'),
        6: ([f'{L10}/fig-08-apply-normal-style.png'],
            'Applying the Normal style to a faulty paragraph in Word.'),
        7: ([f'{L10}/fig-14-toc-matches-nav.png'],
            'A table of contents beside the Navigation Pane showing matching headings.'),
        8: ([f'{L10}/fig-15-author-property.png'],
            'The Author property in Word document properties.'),
    },
    'M1-L1': {
        5: ([f'{L11}/fig-03-vm-cpu-memory.png'],
            'Parallels VM settings showing four processors and eight gigabytes of memory.'),
        6: ([f'{L11}/fig-07-installer-hostname.png'],
            'The Kali installer asking for the hostname.'),
        7: ([f'{L11}/fig-10-docker-hello-world.png'],
            'A Kali terminal showing the Hello from Docker message.'),
        8: ([f'{L11}/fig-11-system-verification.png'],
            'A Kali terminal showing the hostname, kernel information and network interfaces.'),
    },
    'M1-L2': {
        4: ([f'{L12}/fig-01-nmap-version.png'],
            'A Kali terminal showing an nmap version scan report with open ports and service versions.'),
        5: ([f'{L12}/fig-03-netcat-banner.png'],
            'A Kali terminal showing a netcat connection and the SSH banner the service returned.'),
        6: ([f'{L12}/fig-04-dirb-results.png'],
            'A Kali terminal showing dirb scanning the training range and listing directories with response codes.'),
        7: ([f'{L12}/fig-05-nikto-results.png'],
            'A Kali terminal showing nikto scan output against the training range.'),
        8: ([f'{L12}/fig-06-enum4linux-help.png'],
            'A Kali terminal showing the enum4linux help output and its enumeration options.'),
    },
    'M2-L1': {
        3: ([f'{L21}/fig-01-sha256-hash.png', f'{L21}/fig-02-hash-comparison.png'],
            'Two Kali terminals: a SHA-256 hash of a file, then the hashes of two files that differ by one character, which come out completely different.'),
        4: ([f'{L21}/fig-03-symmetric-encrypt.png', f'{L21}/fig-04-symmetric-decrypt.png'],
            'Two Kali terminals: a file encrypted with AES-256 and shown as unreadable bytes, then decrypted and matched to the original.'),
        6: ([f'{L21}/fig-05-rsa-keypair.png', f'{L21}/fig-06-rsa-encrypt.png', f'{L21}/fig-07-rsa-decrypt.png'],
            'Three Kali terminals: generating an RSA keypair, encrypting a message with the public key, and decrypting it with the private key.'),
        7: ([f'{L21}/fig-08-signature-create.png', f'{L21}/fig-09-signature-verify.png'],
            'Two Kali terminals: signing a document with a private key, then verifying the signature with the public key.'),
    },
    'M2-L2': {
        3: ([f'{L22}/fig-01-keygen-rsa.png', f'{L22}/fig-02-keygen-ed25519.png'],
            'Two Kali terminals: generating an RSA keypair with its randomart image, then an ED25519 keypair and a comparison of the two public key sizes.'),
        5: ([f'{L22}/fig-03-permission-open.png', f'{L22}/fig-04-permission-fixed.png'],
            'Two Kali terminals: another account reading a world-readable private key, then permission denied after the key is restored to owner-only access.'),
        6: ([f'{L22}/fig-05-authorized-keys.png', f'{L22}/fig-06-ssh-keyauth.png', f'{L22}/fig-07-ssh-config.png'],
            'Three Kali terminals: the authorized keys file, a successful key-based SSH login, and an SSH config alias login.'),
        7: ([f'{L22}/fig-08-mfa-login.png'],
            'A Kali terminal showing an SSH login that asked for the key passphrase and then the account password.'),
    },
    'M2-L3': {
        7: ([f'{L23}/fig-01-initial-error.png', f'{L23}/fig-02-cert-expired.png'],
            'Two captures: the browser certificate viewer showing a validity period in the past, and a Kali terminal listing the expired certificate dates.'),
        9: ([f'{L23}/fig-03-csr-generation.png', f'{L23}/fig-04-cert-signing.png', f'{L23}/fig-05-cert-installation.png'],
            'Three Kali terminals: generating a certificate signing request, signing it with the certificate authority, and installing the new certificate.'),
        10: ([f'{L23}/fig-06-apache-restart.png', f'{L23}/fig-07-cert-valid.png', f'{L23}/fig-08-browser-success.png'],
            'Three captures: restarting the web server and container, the new certificate dates in the terminal, and the new dates in the browser certificate viewer.'),
    },
    'M3-L1': {
        7: ([f'{L31}/fig-02-mxtoolbox.png'],
            'The MX Toolbox subnet calculator showing the network address, broadcast address and usable host range for a CIDR block.'),
        8: ([f'{L31}/fig-01-kali-network-config.png'],
            'A Kali terminal showing the network interface, IP address, routing table, DNS configuration and ARP cache.'),
    },
    'M3-L2': {
        3: ([f'{L32}/fig-01-wireshark-interfaces.png'],
            'The Wireshark welcome screen listing capture interfaces with activity graphs.'),
        4: ([f'{L32}/fig-02-dns-filter.png'],
            'Wireshark with a DNS display filter applied, showing only DNS packets.'),
        6: ([f'{L32}/fig-03-tcp-filter.png', f'{L32}/fig-04-udp-filter.png'],
            'Wireshark with the TCP filter applied, then with the UDP filter applied.'),
        7: ([f'{L32}/fig-05-http-filter.png', f'{L32}/fig-06-tls-filter.png'],
            'Wireshark with the HTTP filter applied, then with the TLS filter applied.'),
        8: ([f'{L32}/fig-07-icmp-filter.png'],
            'Wireshark with the ICMP filter applied, showing ping packets.'),
        9: ([f'{L32}/fig-08-tcp-stream.png'],
            'The Follow TCP Stream window showing a color-coded conversation.'),
        10: ([f'{L32}/fig-09-endpoints.png', f'{L32}/fig-10-io-graph.png'],
            'The Endpoints statistics window sorted by packets, and an IO Graph with two lines.'),
        11: ([f'{L32}/fig-11-flow-graph.png'],
            'A Wireshark flow graph showing TCP packets between hosts.'),
        12: ([f'{L32}/fig-12-credential-finding.png'],
            'A followed TCP stream from the training capture showing the security finding.'),
    },
    'M3-L3': {
        8: ([f'{L33}/fig-01-azure-ssh-connection.png'],
            'A Kali terminal showing a successful SSH login to the cloud server and its welcome banner.'),
        10: ([f'{L33}/fig-02-certificate-warning.png', f'{L33}/fig-03-curl-header-comparison.png'],
            'The browser certificate warning, and a terminal comparing HTTP and HTTPS response headers.'),
        12: ([f'{L33}/fig-05-protocol-hierarchy.png'],
            'The Wireshark Protocol Hierarchy window showing SSH, HTTP and TLS traffic.'),
        13: ([f'{L33}/fig-06-endpoints.png', f'{L33}/fig-08-io-graph.png'],
            'The Wireshark Endpoints window, and an IO Graph of the live capture.'),
        14: ([f'{L33}/fig-09-flow-graph.png'],
            'A Wireshark flow graph of the live capture.'),
    },
    'M4-L1': {
        3: ([f'{L41}/fig-01-hash-file-contents.png'],
            'A Kali terminal showing the contents of the hash file, eight entries in pwdump format.'),
        4: ([f'{L41}/fig-03-rockyou-wordlist-count.png'],
            'A Kali terminal showing the line count of the rockyou wordlist.'),
        6: ([f'{L41}/fig-04-john-attack.png'],
            'A Kali terminal showing John the Ripper running a wordlist attack against the hash file.'),
        7: ([f'{L41}/fig-05-hashcat-attack.png'],
            'A Kali terminal showing Hashcat extracting hashes and running a dictionary attack with its speed line.'),
    },
    'M4-L2': {
        3: ([f'{L42}/fig-01-alamo-hash-format.png'],
            'A Kali terminal showing the plant hash file, each line in the SHA-512 crypt format with a visible salt.'),
    },
    'M5-L1': {
        3: ([f'{L51}/fig-01-docker-containers.png'],
            'A Kali terminal showing docker ps and the supervisor status with all four services running.'),
        4: ([f'{L51}/fig-02-service-connectivity.png'],
            'A terminal showing a successful request to the WordPress portal.'),
        5: ([f'{L51}/fig-03-host-discovery.png'],
            'A terminal showing Nmap host discovery finding the container on the Docker network.'),
        6: ([f'{L51}/fig-04-combined-scan.png'],
            'A terminal showing the combined Nmap version and script scan output.'),
        7: ([f'{L51}/fig-05-vuln-scripts.png'],
            'A terminal showing Nmap vulnerability script results.'),
        8: ([f'{L51}/fig-06-wpscan-results.png'],
            'A terminal showing the top of the WPScan output.'),
    },
}

CARD_OLD, CARD_NEW = '0A0E17', '061735'  # card fill -> the navy the generated art is drawn on, so art edges vanish

def match_card_to_art(pptx_path):
    """Recolor the content-card fill to the art's navy in every slide, in place."""
    import zipfile, shutil
    tmp = str(pptx_path) + '.tmp'
    with zipfile.ZipFile(pptx_path) as zi, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zo:
        for item in zi.infolist():
            data = zi.read(item.filename)
            if item.filename.startswith('ppt/slides/slide') and item.filename.endswith('.xml'):
                data = data.replace(CARD_OLD.encode(), CARD_NEW.encode())
            zo.writestr(item, data)
    shutil.move(tmp, pptx_path)

ACR = re.compile(r'\b(?:[A-Z] )+[A-Z]\b')
def collapse(s):
    return ACR.sub(lambda m: m.group(0).replace(' ', ''), s)

def parse(guide):
    slides = {}
    parts = re.split(r'\n## Slide (\d+): ', '\n' + guide.read_text())
    for i in range(1, len(parts), 2):
        n, body = int(parts[i]), parts[i + 1]
        d = {'num': n, 'layout': re.search(r'\*\*Layout:\*\* (\S+)', body).group(1)}
        card = re.search(r'### Card content\n(.*?)(?=\n### |\n---)', body, re.S)
        d['f'] = {m.group(1): collapse(m.group(2)) for m in re.finditer(r'^- `(\w+)`: "(.*)"\s*$', card.group(1), re.M)}
        def section(name):
            m = re.search(r'### ' + name + r'[^\n]*\n(.*?)(?=\n### |\n\*\*Source|\n---|\Z)', body, re.S)
            return m.group(1).strip() if m else ''
        d['bullets'] = [collapse(l[2:].strip()) for l in section('Bullets').splitlines() if l.startswith('- ')]
        def trip(sec):
            return [tuple(collapse(x.strip().strip('`')) for x in l.split('. ', 1)[1].split('|'))
                    for l in section(sec).splitlines() if re.match(r'\d+\. ', l)]
        d['callouts'] = trip('Callouts')
        d['rows'] = trip('Rows')
        d['channels'] = [tuple(collapse(x.strip().strip('`')) for x in l[2:].split('|'))
                         for l in section('Channels').splitlines() if l.startswith('- ')]
        d['script'] = section('Video Script')
        d['terms'] = [tuple(l[2:].split(': ', 1)) for l in section('Key Terms').splitlines() if l.startswith('- ') and ': ' in l]
        d['think'] = [re.sub(r'^\d+\.\s*', '', l) for l in section('Think About This').splitlines() if re.match(r'\d+\.', l)]
        slides[n] = d
    return slides

def main(dirname, deck_id, label):
    here = Path(__file__).resolve().parent
    slides = parse(here / dirname / f'{deck_id}_slide_guide.md')
    out = os.environ.get('OUT', f'/home/claude/{deck_id}.pptx')
    deck = DeckBuilder(png_out=f'/home/claude/{deck_id}_pngs', work=f'/tmp/build_{deck_id}')
    for n in sorted(slides):
        s, f = slides[n], slides[n]['f']
        notes = format_concept_notes(s['script'], s['terms'] or None, s['think'] or None, None)
        lay = s['layout']
        if lay == 'title':
            deck.add_title_slide(course_id=f['course_id'], course_name=f['course_name'],
                                 subtitle=f['subtitle'], notes=s['script'].strip())
        elif lay == 'concept':
            image, alt = None, f['title']
            if n in SHOTS.get(deck_id, {}):
                files, alt = SHOTS[deck_id][n]
                image = frame([SHOTS_DIR / x for x in files], f'/tmp/build_{deck_id}_shots/s{n:02d}.png')
            elif n in ART.get(deck_id, {}):
                image = art(ART[deck_id][n])
            deck.add_concept_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                   section_kicker=f['section_kicker'], card_heading=f['card_heading'],
                                   lead=f['lead'], bullets=s['bullets'], notes=notes,
                                   side_image=image, side_alt=alt)
        elif lay == 'warning':
            deck.add_warning_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                   banner=f['banner'], banner_line=f['banner_line'],
                                   rule_kicker=f['rule_kicker'], rule_oneliner=f['rule_oneliner'],
                                   rule_body=f['rule_body'], bullets=s['bullets'], notes=notes)
        elif lay == 'table':
            cols = tuple(c.strip() for c in f['columns'].split('|'))
            deck.add_table_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                 columns=cols, rows=s['rows'], notes=notes)
        elif lay == 'guide':
            deck.add_guide_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                 callouts=s['callouts'], notes=notes)
        elif lay == 'support':
            deck.add_support_slide(kicker=f['kicker'], title=f['title'], subhead=f['subhead'],
                                   philo_kicker=f['philo_kicker'], philo_heading=f['philo_heading'],
                                   philo_body=f['philo_body'], channels=s['channels'], notes=notes)
        else:
            raise ValueError(f'slide {n}: unknown layout {lay}')
    deck.save(out)
    match_card_to_art(out)

if __name__ == '__main__':
    main(*sys.argv[1:4])
