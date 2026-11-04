# IIK3100 Ethical Hacking

Course work for **IIK3100 Ethical Hacking and Penetration Testing** at NTNU during fall 2026.

This repository documents practical exercises completed throughout the course. The work progresses from information gathering and network reconnaissance to web security, binary exploitation, vulnerability assessment, and cryptography. It contains selected scripts, scan results, screenshots, and reports; the consolidated report provides the most complete account of the tasks and findings.

## Contents

### Home tasks and reports

- [`HOMETASKS.txt`](HOMETASKS.txt) - working notes and task results.
- [`Home Task Report.pdf`](Home%20Task%20Report.pdf) - consolidated report for the completed home tasks.
- [`Home Task Report.docx`](Home%20Task%20Report.docx) - editable version of the report.

The report covers the following areas:

1. **OSINT** - open-source information gathering, document metadata, domain history, and route analysis.
2. **Network 1** - service discovery and enumeration of SSH, CUPS, SMB, and IRC targets.
3. **Network 2** - port scanning, vulnerability scanning, service enumeration, and exploitation of a vulnerable virtual machine.
4. **Web Basic** - source inspection, encoded secrets, protocol forensics, and authentication bypass.
5. **Web Client-Side** - session analysis, object traversal, cross-site scripting, and cross-site request forgery.
6. **Web Server-Side** - SQL injection, server-side request forgery, path traversal, and XXE injection.
7. **Binary Exploitation 1 and 2** - memory corruption, offset discovery, module analysis, and shell access.
8. **Vulnerability Assessment** - before-and-after assessment reports.
9. **Cryptography** - classical ciphers, password hashing, RSA, and AES-related exercises.

### Selected lab artifacts

| Directory | Focus | Examples |
| --- | --- | --- |
| [`Lab3_Network1`](Lab3_Network1) | Network reconnaissance | Target lists and discovered open ports |
| [`Lab4_Network2`](Lab4_Network2) | Network exploitation | Scan output, enumeration, vulnerability findings, and exploitation evidence |
| [`Lab8_BinaryExploit1`](Lab8_BinaryExploit1) | Binary exploitation | Metasploit and EIP overwrite evidence |
| [`Lab9_BinaryExploit2`](Lab9_BinaryExploit2) | Binary exploitation | Mona module analysis and shell access evidence |
| [`Lab10_VulnerabilityAssessment`](Lab10_VulnerabilityAssessment) | Vulnerability assessment | Before-and-after assessment reports |
| [`Lab11_Crypto`](Lab11_Crypto) | Cryptography | Python solutions for classical, hash, RSA, and AES exercises |

## Responsible use

All testing and exploitation documented here was performed for authorized course exercises in controlled environments. The techniques and scripts are provided for education and defensive security work only. Do not scan, exploit, or access systems without explicit permission.

Some notes and reports contain exercise-specific answers, target information, or other sensitive details. They are retained for coursework documentation and should not be reused against real systems or people.

## Tools and techniques

The coursework uses a range of common security tools and concepts, including:

- Nmap and NSE for discovery and vulnerability identification
- Metasploit for service enumeration and exploitation in lab environments
- Web request and session analysis for client-side and server-side vulnerabilities
- Debugger and Mona-based analysis for binary exploitation
- Python scripts for cryptographic exercises and automation

This is a record of practical coursework rather than a standalone security tool or framework.
