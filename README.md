<h1 align="center">Adrian Marshall Ravenscroft</h1>

<p align="center">
  <strong>Cyber Threat Intelligence · Dark Web Research · Defense Systems Engineering</strong>
</p>

I study how software can help analysts verify breach claims circulating through pseudonymous communities on the dark web. My engineering focus is **source provenance** — keeping the path from an original observation to an analyst’s conclusion intact as evidence moves between systems.

[Python example](#three-reports-one-source) · [AUREX](https://github.com/ravenscroftzero/AUREX) · [Research questions](#research-questions) · [GitLab](https://gitlab.com/ravenscroftzero)

## Three reports, one source

A forum post appears on Monday. A bulletin quotes it on Tuesday. A second analyst cites the bulletin on Friday. A dashboard counting publications shows three reports and a fresh timestamp. **How many independent observations support the claim?**

Here’s a small Python 3 test using synthetic records. Each entry points to its immediate source. An empty tuple marks a documented origin. A missing entry means the trail is incomplete.

```python
sources = {"post": (), "bulletin": ("post",), "brief": ("bulletin",)}

def origins(report, path=()):
    if report in path:
        raise ValueError("Circular citation")
    parents = sources[report]  # Unknown sources raise KeyError.
    if not parents:
        return {report}
    return set().union(*(origins(p, path + (report,)) for p in parents))

roots = set().union(*(origins(r) for r in sources))
assert roots == {"post"}
print(len(sources), "reports,", len(roots), "documented origin")
```

**Analyst’s assessment** — All three reports lead to one post. The breach remains unverified. Friday dates the brief. The time of any intrusion is still unknown.

The code follows recorded citations. Two distinct origins could still rely on the same undisclosed source. An automated analyst should surface that uncertainty before recommending an alert.

## Engineering work

[**AUREX**](https://github.com/ravenscroftzero/AUREX) explores how to check computations used by software agents. The public project brief defines a first experiment with a two-term dot product, independently calculated reference values, and a deliberately introduced error. Implementation and results are pending.

## Research questions

I use the same question across intelligence analysis, embedded systems and defense engineering. **What evidence would change the decision?**

<details>
<summary><strong>Intelligence, cybersecurity and low-level systems</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Strategic Intelligence & Cyber Threat Intelligence** | When several reports cite different aliases, what evidence would establish that their sources are independent? |
| **Cybersecurity & Security Engineering** | How can a messaging system minimize the metadata it retains while preserving enough evidence to investigate abuse? |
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
<summary><strong>Public sources on intelligence analysis and cybersecurity</strong></summary>

| Source | Question it helps me ask |
| --- | --- |
| [UK PHIA · Common Analytical Standards](https://www.gov.uk/government/publications/phia-common-analytical-standards/phia-common-analytical-standards) | How do source reliability, age and possible deception affect confidence in a judgment? |
| [NIST · Cyber Threat Information Sharing](https://csrc.nist.gov/pubs/sp/800/150/final) | Which details can defenders share while protecting the people behind a report? |
| [CIA · Psychology of Intelligence Analysis, chapter 8](https://www.cia.gov/resources/csi/static/Psychology-of-Intelligence-Analysis.pdf#page=123) | Which observation would distinguish the competing explanations? |
| [FBI · IC3 advisory on impersonation](https://www.ic3.gov/PSA/2025/PSA250515) | How can I verify the sender through an independent channel? |
| [NSA and partners · Event logging and threat detection](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/3880942/nsa-joins-allies-in-releasing-best-practices-for-event-logging/) | Can a defender trace an alert to the original event and verify the integrity of the log? |

These links identify public sources for independent study. They imply no affiliation, endorsement or security clearance.

</details>

<details>
<summary><strong>Further technical reading</strong></summary>

- [Privacy engineering and risk management](https://www.nist.gov/privacy-framework) · [A history of onion routing](https://www.torproject.org/about/history/)
- [Bitcoin protocol](https://developer.bitcoin.org/devguide/block_chain.html) · [Ethereum developer documentation](https://ethereum.org/en/developers/docs/)
- [NIST systems security engineering](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final) · [NIST secure software development](https://csrc.nist.gov/pubs/sp/800/218/final)
- [MITRE ATT&CK](https://attack.mitre.org/) · [MITRE EMB3D](https://emb3d.mitre.org/)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) · [DARPA Defense Sciences Office](https://www.darpa.mil/about/offices/dso)
- [MIT OpenCourseWare](https://ocw.mit.edu/) · [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en) · [NIST post-quantum cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)

</details>

---

I limit security testing to systems I own or have explicit permission to assess. My research on autonomous systems focuses on safety, human oversight and non-weaponized applications.

[GitLab](https://gitlab.com/ravenscroftzero) · [Contribution guide](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/CONTRIBUTING.md) · [Security policy](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/SECURITY.md)
