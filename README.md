# Adrian Marshall Ravenscroft

**Intelligence Analysis · Defensive Cybersecurity · Defense Systems Engineering**

**When do two warnings count as independent evidence?** Two reports can agree because they share a source. Two sensors can agree because they share a fault. I study how intelligence analysts and security engineers can spot a common cause before they act on a warning.

[Vision](#ravenscroft-industries) · [Research and code](#research-and-code) · [Research interests](#research-interests) · [Public sources](#public-sources)

## Ravenscroft Industries

**Ravenscroft Industries** is an independent research and engineering initiative I pursue in my spare time. My long-term goal is to grow it into a technology company that builds secure software, embedded electronics and sensing systems for defense, aerospace and critical infrastructure.

Imagine a sensor that stops reporting while its display still shows zero. How can an operator distinguish a measured zero from a missing reading? I want to build systems that preserve this distinction at every step, from the sensor and its firmware to the analysis software and the operator’s display.

## Research and code

| Work | What you can inspect |
| --- | --- |
| [Two alerts, one source](#two-alerts-one-source) | A fictional protective intelligence assessment that separates evidence of a request from authority to act on it. |
| [Repository checks](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/scripts/check_repo_policy.py) | A Python check for missing documents, unsafe filenames and text errors, with [five tests](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/tests/test_repo_policy.py). A [separate workflow job](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/.github/workflows/repository-baseline.yml) scans Git history for secrets. |
| [AUREX](https://github.com/ravenscroftzero/AUREX) | A research plan for reliable computation and verifiable AI. The first proposed experiment asks which test cases expose a sign error in a two-term dot product. |

## Two alerts, one source

*Fictional case study in protective intelligence and cyber threat analysis*

A message in an executive’s name asks staff to bypass the usual approval process and share a private guest list. Two security dashboards flag it.

**Evidence** — Both alerts point to message `M-17` in the same mail log. The display name matches the executive’s name. The log alone cannot establish who sent the message.

**Assessment** — The executive may have sent the request. Someone may also have impersonated the executive or used a compromised account. A second alert adds no independent confirmation of the sender’s identity.

**Decision** — Withhold the list and contact the executive through a previously verified number. A denial warrants incident review. If the executive confirms the request, the team still needs to verify the recipient’s authorization.

## Research interests

My main interests are **strategic and protective intelligence**, **cyber threat intelligence (CTI)** and **the security of defense and aerospace systems**. I’m interested in how open-source intelligence (OSINT), digital forensics and quantitative methods can help analysts compare explanations and measure uncertainty.

The questions below describe what I want to investigate. Expand a section to explore the individual disciplines.

<details>
<summary><strong>Intelligence, cybersecurity and low-level systems</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Strategic Intelligence & Cyber Threat Intelligence** | How can an analyst tell whether several open-source reports independently corroborate a cyber threat or repeat the same account? |
| **Cybersecurity & Security Engineering** | Which events should an application log so a defender can review an access decision without collecting unnecessary personal data? |
| **Defensive Research & Security Tooling** | How often does a detection rule flag ordinary activity, and which benign examples explain those false alarms? |
| **Malware Analysis & Reverse Engineering** | Which behaviors can a responder establish from an executable’s structure, and which require observations in an isolated lab? |
| **Operating Systems & Low-Level Computing** | How do memory protection and process isolation limit the effects of a software fault? |
| **Critical Infrastructure & Cyber-Physical Security** | Can an industrial controller recover safely when a trusted sensor starts returning stale values? |

</details>

<details>
<summary><strong>Defense, aerospace, space and resilient infrastructure</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Defense Technology & Mission-System Assurance** | How can engineers demonstrate that a fault in one subsystem stays contained when several components share resources? |
| **C4ISR & Secure Information Systems** | Can a recipient trace a report back to its source after different systems have translated and combined it? |
| **Soldier Modernization & Dismounted Soldier Systems** | How do battery life, heat and ergonomics affect the reliability of wearable electronics during prolonged use? |
| **Aerospace & Aviation Systems** | How should an avionics display communicate the age and reliability of a navigation estimate? |
| **Space Systems & Satellite Engineering** | How can satellite telemetry help an engineer distinguish an onboard fault from a gap in the communications link? |
| **Robotics & Autonomous Systems** | When sensors disagree, how should an autonomous platform indicate uncertainty and return control to a human operator? |
| **Sensing, Optics & Field Electronics** | How do temperature and stray light affect the calibration of a field instrument? |
| **National Security & Critical-System Resilience** | Which shared dependencies could cause two apparently independent infrastructure services to fail together? |

</details>

<details>
<summary><strong>Electronics, semiconductors, embedded systems and AI</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Electrical & Electronic Engineering** | How much of the variation in a measurement comes from the signal, the analog circuit or the converter? |
| **FPGA, ASIC, VLSI & RTL Engineering** | Which timing and reset assumptions can be checked in RTL simulation, and which require measurements on hardware? |
| **Semiconductor Science & Manufacturing** | How do process variation, packaging and temperature affect the reliability of a chip? |
| **Computer Architecture & Advanced Computing** | When does moving data between memory and a processor cost more energy than performing the calculation? |
| **Embedded Systems & Firmware Engineering** | Can a device recover to a known working state after a power failure interrupts a firmware update? |
| **Hardware Security & Trusted Computing** | What can a measured boot record establish about the software that started a device, and where does that evidence end? |
| **RF, Communications & Signal Processing** | How do sampling, filtering and interference affect what can be inferred from a radio signal or an image? |
| **AI, Machine Learning & High-Performance Computing** | When a sensor degrades, does an AI model still outperform a simpler baseline, and is its confidence justified? |

</details>

<details>
<summary><strong>Bitcoin, blockchain, cryptography and computational methods</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Bitcoin & Protocol Verification** | Do independent Bitcoin implementations reach the same validation decision on a fixed set of local test cases? |
| **Blockchain & Cryptographic Engineering** | Can a reviewer reproduce a blockchain state transition from the same inputs and verify the result against published test vectors? |
| **Quantitative Methods & Scientific Computing** | How do rounding, evaluation order and measurement uncertainty affect the conclusion drawn from a computation? |
| **Quantum Computing & Quantum Engineering** | How does a quantum circuit compare with a classical baseline when both must meet the same accuracy target? |

</details>

<details>
<summary><strong>Mathematics, physics, quantum hardware and human–machine systems</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Mathematics & Theoretical Foundations** | Which assumptions does a model rely on, and how sensitive is its conclusion to small changes in the inputs? |
| **Physics & Applied Science** | Can a physical model predict the drift of an electronic measurement as temperature changes? |
| **Quantum Hardware & Information Science** | How do noise and readout errors affect the repeatability of a quantum measurement? |
| **Materials Science & Advanced Manufacturing** | How do repeated bending and thermal cycles affect conductive materials used in wearable electronics? |
| **Human Augmentation & Wearable Computing** | Which interface cues help a person recognize an unreliable reading without distracting them from the task? |
| **Biomedical Engineering & Biosignal Computing** | How can a wearable distinguish motion artifacts from changes in a physiological signal while minimizing the data it retains? |
| **Scientific Instrumentation & Metrology** | Can a second laboratory reproduce a measurement using the documented calibration procedure and uncertainty budget? |
| **High-Assurance & Frontier Computing** | Which safety properties can formal verification establish, and which assumptions still require physical testing? |

</details>

<details>
<summary><strong>Tools and methods under study</strong></summary>

| Layer | Languages, tools & methods |
| --- | --- |
| Security & reverse engineering | Isolated laboratories, packet analysis, debugging, static and dynamic analysis, digital forensics, YARA, Sigma |
| Data & intelligence | SQL, JSON, HTTP APIs, relational and graph modeling, statistical analysis, data provenance |
| Systems programming | C, C++, Rust, Python, Bash, assembly fundamentals |
| Infrastructure & engineering | Linux, Git, virtualization, containers, automated testing, observability and reproducible builds |
| Blockchain & cryptography | Bitcoin and Ethereum protocol study, Solidity, local test networks, cryptographic libraries, test vectors |
| Scientific computing | Python, NumPy, pandas, SciPy, statistical modeling, decimal and fixed-point arithmetic, numerical simulation |
| Digital hardware | Verilog, SystemVerilog, VHDL, RTL simulation, synthesis, timing analysis, formal verification |
| Embedded & electronics | Embedded Linux, RTOS, GDB, SPI, I2C, UART, JTAG, SWD, laboratory instrumentation |
| Quantum computing | Python-based quantum simulation, Qiskit, Cirq, circuit modeling, noise analysis |
| Mathematics & physical modeling | Linear algebra, probability, statistics, numerical analysis, optimization, DSP and uncertainty analysis |

</details>

<details>
<summary><strong>Further technical reading</strong></summary>

- [Bitcoin protocol](https://developer.bitcoin.org/devguide/block_chain.html) · [Ethereum developer documentation](https://ethereum.org/en/developers/docs/)
- [NIST systems security engineering](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final) · [NIST secure software development](https://csrc.nist.gov/pubs/sp/800/218/final)
- [MITRE ATT&CK](https://attack.mitre.org/) · [MITRE EMB3D](https://emb3d.mitre.org/)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) · [DARPA Defense Sciences Office](https://www.darpa.mil/about/offices/dso)
- [MIT OpenCourseWare](https://ocw.mit.edu/) · [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en) · [NIST post-quantum cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)

</details>

## Public sources

| Source | Question it helps me ask |
| --- | --- |
| [CIA · Psychology of Intelligence Analysis, chapter 8](https://www.cia.gov/resources/csi/static/Psychology-of-Intelligence-Analysis.pdf#page=123) | Which observation would distinguish the competing explanations? |
| [FBI · IC3 advisory on impersonation](https://www.ic3.gov/PSA/2025/PSA250515) | How can I verify the sender through an independent channel? |
| [NSA and partners · Event logging and threat detection](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/3880942/nsa-joins-allies-in-releasing-best-practices-for-event-logging/) | Can I trace both alerts to the original record and check its integrity? |

These links identify public sources for independent study. They imply no affiliation, endorsement or security clearance.

## Research conduct

I limit security testing to systems I own or have explicit permission to assess. I use synthetic examples for public case studies and keep personal and operational data private. My work on autonomous systems is limited to non-weaponized research, safety and human oversight.

[GitLab](https://gitlab.com/ravenscroftzero) · [Contribution guide](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/CONTRIBUTING.md) · [Security policy](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/SECURITY.md)
