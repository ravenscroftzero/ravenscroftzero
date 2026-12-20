# Adrian Marshall Ravenscroft

**Intelligence Analysis · Defensive Cybersecurity · Defense Systems Engineering**

I study how analysts assess threats to people and critical systems. One question guides my research. **When two reports agree, do they provide independent evidence?**

[Research and code](#research-and-code) · [Research interests](#research-interests) · [Public sources](#public-sources)

**[Ravenscroft Industries](https://gitlab.com/ravenscroft-industries/public/about)** · Independent research initiative, currently on hold.

## Two alerts, one source

*Fictional exercise in protective intelligence and cyber threat analysis*

A message in an executive’s name asks staff to bypass the usual approval process and send a private guest list. Two dashboards flag the request.

| Finding | Assessment |
| --- | --- |
| Both alerts point to message `M-17` in the same mail log. | One message generated two alerts. Neither alert independently verifies who sent it. |
| The sender’s name matches the executive’s. | A genuine request, an impersonation attempt and misuse of a real account all remain plausible. |

**Decision** — Withhold the list and contact the executive using a previously verified number. A denial warrants incident review. A confirmation still leaves one question open. Is the recipient authorized to receive the list?

## Research and code

- **[Repository checks](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/scripts/check_repo_policy.py)** · A Python check for missing documents, unsafe filenames and text errors. The [tests](https://github.com/ravenscroftzero/ravenscroftzero/tree/main/tests) show which failures the check can detect. A [separate workflow job](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/.github/workflows/repository-baseline.yml) scans Git history for secrets.
- **[AUREX](https://github.com/ravenscroftzero/AUREX)** · Research plan for reliable computation and verifiable AI. The first proposed experiment asks which test cases catch a sign error in a two-term dot product.

## Research interests

My priorities are **strategic and protective intelligence**, **cyber threat intelligence** and **the security of defense and aerospace systems**. I study how analysts evaluate open sources, how defenders preserve reliable logs and how engineers test systems that people depend on.

The sections below describe my learning goals and longer-term research interests.

<details>
<summary><strong>Intelligence, cybersecurity and low-level systems</strong></summary>

| Domain | Research interests |
| --- | --- |
| **Strategic Intelligence & Cyber Threat Intelligence** | CTI, OSINT, intelligence requirements, source evaluation, structured analytical methods, knowledge representation, entity resolution, graph analytics, multi-source correlation, uncertainty and information provenance |
| **Cybersecurity & Security Engineering** | Secure systems architecture, authorized vulnerability research, application and API security, network and protocol security, cryptographic implementation assurance, threat modeling, incident response and cyber resilience |
| **Defensive Research & Security Tooling** | Detection engineering, threat hunting, YARA, Sigma, forensic utilities, binary parsers, telemetry analysis, benign adversary simulation, isolated test environments and reproducible security evaluation |
| **Malware Analysis & Reverse Engineering** | PE and ELF formats, assembly, binary analysis, Windows and Linux internals, memory forensics, static and dynamic analysis, behavioral characterization and sandbox engineering |
| **Operating Systems & Low-Level Computing** | Kernel architecture, processes, memory management, scheduling, concurrency, executable loading, system interfaces, isolation and memory safety |
| **Critical Infrastructure & Cyber-Physical Security** | Industrial control security, OT resilience, device trust, secure supply chains, fault containment, recovery-oriented engineering and dependable infrastructure |

</details>

<details>
<summary><strong>Defense, aerospace, space and resilient infrastructure</strong></summary>

| Domain | Research interests |
| --- | --- |
| **Defense Technology & Mission-System Assurance** | Defense electronics, systems architecture, secure interoperability, requirements engineering, safety-critical subsystem isolation, reliability, independent safeguards and verification and validation |
| **C4ISR & Secure Information Systems** | Command, control, communications, computers, intelligence, surveillance and reconnaissance architecture studies, information integrity, secure interfaces, resilient communications and human oversight |
| **Soldier Modernization & Dismounted Soldier Systems** | Wearable computing, human factors, physiological monitoring, protective textiles, ergonomics, secure device integration, power management and field-system reliability |
| **Aerospace & Aviation Systems** | Avionics assurance, flight-computing fundamentals, aerospace electronics, propulsion science fundamentals, navigation integrity, simulation and safety-critical engineering |
| **Space Systems & Satellite Engineering** | Spacecraft computing, satellite communications, telemetry, ground-segment security, radiation effects, dependable onboard computing, fault detection and recovery |
| **Robotics & Autonomous Systems** | Non-weaponized aerial, terrestrial and maritime platforms, sensor fusion, autonomy safety, simulation, secure telemetry, navigation integrity and hardware-in-the-loop verification |
| **Sensing, Optics & Field Electronics** | Electro-optical and infrared sensing fundamentals, imaging, precision instrumentation, environmental monitoring, edge computing and ruggedized electronics |
| **National Security & Critical-System Resilience** | Strategic technology analysis, infrastructure protection, information assurance, supply-chain security, systems resilience and technology risk assessment |

</details>

<details>
<summary><strong>Electronics, semiconductors, embedded systems and AI</strong></summary>

| Domain | Research interests |
| --- | --- |
| **Electrical & Electronic Engineering** | Circuit theory, analog and digital electronics, semiconductor devices, power electronics, mixed-signal systems, instrumentation and measurement |
| **FPGA, ASIC, VLSI & RTL Engineering** | Verilog, SystemVerilog, VHDL, digital logic, RTL architecture, functional and formal verification, synthesis, timing analysis, physical design fundamentals and design-for-test |
| **Semiconductor Science & Manufacturing** | Device physics, CMOS, process technology, lithography and fabrication fundamentals, packaging, chiplets, yield and reliability engineering |
| **Computer Architecture & Advanced Computing** | RISC-V, heterogeneous SoCs, memory hierarchies, reconfigurable computing, hardware/software co-design, parallel architectures, photonic and neuromorphic computing |
| **Embedded Systems & Firmware Engineering** | Microcontrollers, RTOS, embedded Linux, device drivers, real-time constraints, hardware interfaces, resource-constrained systems and dependable firmware |
| **Hardware Security & Trusted Computing** | Secure boot, firmware integrity, hardware roots of trust, attestation, physically unclonable functions, side-channel resilience and fault tolerance |
| **RF, Communications & Signal Processing** | Software-defined radio, RF and microwave fundamentals, modulation, spectrum analysis, DSP, image processing, electromagnetic compatibility, sensing and communication resilience |
| **AI, Machine Learning & High-Performance Computing** | Scientific machine learning, trustworthy AI, model evaluation, data engineering, uncertainty quantification, edge intelligence, graph computing, numerical verification and parallel processing |

</details>

<details>
<summary><strong>Bitcoin, blockchain, cryptography and computational methods</strong></summary>

| Domain | Research interests |
| --- | --- |
| **Bitcoin & Protocol Verification** | Full-node validation, block structure, transaction rules, UTXO consistency, peer-to-peer networking and reproducible tests on local networks |
| **Blockchain & Cryptographic Engineering** | Distributed systems, consensus, transaction semantics, ledger invariants, smart-contract assurance, cryptographic primitives, zero-knowledge proofs, digital identity, privacy and post-quantum migration |
| **Quantitative Methods & Scientific Computing** | Probability, statistics, stochastic processes, signal and time-series analysis, numerical methods, optimization, Monte Carlo simulation, model validation and high-performance computing |
| **Quantum Computing & Quantum Engineering** | Quantum information theory, quantum algorithms, circuit simulation, quantum device physics, control and readout, error correction, fault tolerance, quantum-classical integration and resource estimation |

</details>

<details>
<summary><strong>Mathematics, physics, quantum hardware and human–machine systems</strong></summary>

| Domain | Research interests |
| --- | --- |
| **Mathematics & Theoretical Foundations** | Linear algebra, calculus, differential equations, discrete mathematics, probability, optimization, information theory and computational complexity |
| **Physics & Applied Science** | Classical and quantum mechanics, electromagnetism, thermodynamics, solid-state physics, optics, statistical physics and measurement science |
| **Quantum Hardware & Information Science** | Superconducting qubits, trapped ions, neutral atoms, photonic and spin-based architectures, coherence, noise, quantum control, readout, metrology and error-correction simulation |
| **Materials Science & Advanced Manufacturing** | Semiconductor materials, integrated photonics, nanomaterials, smart textiles, functional composites, chemistry fundamentals and material characterization |
| **Human Augmentation & Wearable Computing** | Human-machine interfaces, assistive exoskeletons, augmented reality, non-invasive neurotechnology, wearable sensors and human-centered engineering |
| **Biomedical Engineering & Biosignal Computing** | Physiological signals, biosensing, signal processing, sensor calibration, non-invasive monitoring, privacy, human factors and safety |
| **Scientific Instrumentation & Metrology** | Precision measurement, calibration, sensor interfaces, data acquisition, uncertainty analysis, instrumentation electronics and experimental reproducibility |
| **High-Assurance & Frontier Computing** | Formal methods, model checking, deterministic execution, confidential computing, dependable architectures, trustworthy AI and emerging computing paradigms |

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
