# Adrian Marshall Ravenscroft

<img src="profile/research.svg" alt="Independent research in cyber threat intelligence and systems assurance" width="960">

<p align="center">
<a href="https://github.com/ravenscroftzero"><img src="profile/github.svg" alt="GitHub" width="112" height="38"></a> &nbsp; <a href="https://gitlab.com/ravenscroftzero"><img src="profile/gitlab.svg" alt="GitLab" width="112" height="38"></a> &nbsp; <a href="mailto:adrianmarshallravenscroft@gmail.com"><img src="profile/email.svg" alt="Email" width="102" height="38"></a>
</p>

I specialize in **dark web intelligence, digital forensics and the reliability of AI systems**. I trace claims back to their sources, reconstruct incident timelines and assess which conclusions still hold when the strongest evidence falls away.

For feedback, technical support and research collaboration, reach me at [adrianmarshallravenscroft@gmail.com](mailto:adrianmarshallravenscroft@gmail.com).

## Intelligence assessment

A disclosure can be genuine, years old and attributed to the wrong person. I treat **authenticity, recency and attribution** as separate judgments. Each calls for different evidence.

In pseudonymous communities, I trace the history of a claim across aliases and publications. I distinguish what a source observed firsthand from what it repeated. When the evidence supports a warning but leaves attribution unresolved, I explain both findings without exposing confidential sources.

## Technical capabilities

**Incident reconstruction**  
I align endpoint, network and application records on a common timeline. I separate when an event occurred, when a system recorded it and when an analyst could see it. That distinction helps locate gaps in collection, detection and response.

**Security engineering**  
I evaluate controls in authorized environments, compare observed behavior with expected behavior and repeat the test after a change. I also check ordinary activity to see how often a control raises a false alarm.

**AI agents and decision support**  
I examine how agents select evidence, use tools and revise conclusions. When a source is withdrawn, I trace which recommendations the system should reopen. I look for missed dependencies and measure how long a correction takes to reach the operator.

**Embedded and aerospace systems**  
I study a measurement’s path from sensor to display. Filtering, clock drift and transmission delays all affect the age of a reading. My focus is whether the operator can recognize stale information while there is still time to act.

## Research direction

I want to bring source verification into the design of intelligent systems. An analyst should be able to trace a judgment to its evidence. An engineer should be able to trace an alert to a measurement. Both should be able to tell when the underlying information has changed.

## Areas of research

<details>
<summary><strong>Intelligence, digital forensics and systems security</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Strategic and cyber threat intelligence** | When several reports cite different aliases, what evidence would establish that their sources are independent? |
| **Dark web intelligence and OSINT** | Which elements of a disclosure can a public source corroborate without identifying the person who supplied it? |
| **Digital forensics** | What sequence of events remains defensible after accounting for clock drift and missing logs? |
| **Security engineering** | How can a messaging system minimize the metadata it retains while preserving enough evidence to investigate abuse? |
| **Detection engineering** | How often does a detection rule flag ordinary activity, and which benign examples explain those false alarms? |
| **Malware analysis and reverse engineering** | Which behaviors can a responder establish from an executable’s structure, and which require observations in an isolated lab? |
| **Operating systems and low-level computing** | How do memory protection and process isolation limit the effects of a software fault? |
| **Critical infrastructure and cyber-physical security** | Can an industrial controller recover safely when a trusted sensor starts returning stale values? |

</details>

<details>
<summary><strong>Defense, aerospace, space and resilient infrastructure</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Defense technology and mission-system assurance** | How can engineers demonstrate that a fault in one subsystem stays contained when several components share resources? |
| **C4ISR and secure information systems** | Can a recipient trace a report back to its source after different systems have translated and combined it? |
| **Wearable field systems** | How do battery life, heat and ergonomics affect the reliability of wearable electronics during prolonged use? |
| **Aerospace and aviation systems** | How should an avionics display communicate the age and reliability of a navigation estimate? |
| **Space systems and satellite engineering** | How can satellite telemetry help an engineer distinguish an onboard fault from a gap in the communications link? |
| **Robotics and autonomous systems** | When sensors disagree, how should an autonomous platform indicate uncertainty and return control to a human operator? |
| **Sensing, optics and field electronics** | How do temperature and stray light affect the calibration of a field instrument? |
| **National security and critical-system resilience** | Which shared dependencies could cause two apparently independent infrastructure services to fail together? |

</details>

<details>
<summary><strong>Electronics, semiconductors, embedded systems and AI</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Electrical and electronic engineering** | How much of the variation in a measurement comes from the signal, the analog circuit or the converter? |
| **FPGA, ASIC, VLSI and RTL engineering** | Which timing and reset assumptions can be checked in RTL simulation, and which require measurements on hardware? |
| **Semiconductor science and manufacturing** | How do process variation, packaging and temperature affect the reliability of a chip? |
| **Computer architecture and advanced computing** | When does moving data between memory and a processor cost more energy than performing the calculation? |
| **Embedded systems and firmware engineering** | Can a device recover to a known working state after a power failure interrupts a firmware update? |
| **Hardware security and trusted computing** | What can a measured boot record establish about the software that started a device, and where does that evidence end? |
| **RF, communications and signal processing** | How do sampling, filtering and interference affect what can be inferred from a radio signal or an image? |
| **Machine learning and high-performance computing** | When a sensor degrades, does an AI model still outperform a simpler baseline, and is its confidence justified? |
| **AI agents and tool use** | Can an agent detect a plausible but incorrect result and explain why it needs human review? |

</details>

<details>
<summary><strong>Bitcoin, blockchain, cryptography and computational methods</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Bitcoin and protocol verification** | Do independent Bitcoin implementations reach the same validation decision on a fixed set of local test cases? |
| **Blockchain and cryptographic engineering** | Can a reviewer reproduce a blockchain state transition from the same inputs and verify the result against published test vectors? |
| **Quantitative methods and scientific computing** | How do rounding, evaluation order and measurement uncertainty affect the conclusion drawn from a computation? |
| **Quantum computing and quantum engineering** | How does a quantum circuit compare with a classical baseline when both must meet the same accuracy target? |

</details>

<details>
<summary><strong>Mathematics, physics, quantum hardware and human–machine systems</strong></summary>

| Discipline | Research question |
| --- | --- |
| **Mathematics and theoretical foundations** | Which assumptions does a model rely on, and how sensitive is its conclusion to small changes in the inputs? |
| **Physics and applied science** | Can a physical model predict the drift of an electronic measurement as temperature changes? |
| **Quantum hardware and information science** | How do noise and readout errors affect the repeatability of a quantum measurement? |
| **Materials science and advanced manufacturing** | How do repeated bending and thermal cycles affect conductive materials used in wearable electronics? |
| **Human augmentation and wearable computing** | Which interface cues help a person recognize an unreliable reading without distracting them from the task? |
| **Biomedical engineering and biosignal computing** | How can a wearable distinguish motion artifacts from changes in a physiological signal while minimizing the data it retains? |
| **Scientific instrumentation and metrology** | Can a second laboratory reproduce a measurement using the documented calibration procedure and uncertainty budget? |
| **Formal verification** | Which safety properties can formal verification establish, and which assumptions still require physical testing? |

</details>

<details>
<summary><strong>Selected references</strong></summary>

- [FIRST on source evaluation and information reliability](https://www.first.org/global/sigs/cti/curriculum/source-evaluation)
- [UK Common Analytical Standards](https://www.gov.uk/government/publications/phia-common-analytical-standards/phia-common-analytical-standards)
- [NIST Guide to Cyber Threat Information Sharing](https://csrc.nist.gov/pubs/sp/800/150/final)
- [FIRST Traffic Light Protocol](https://www.first.org/tlp/)
- [NIST Systems Security Engineering](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

</details>

## Responsible research

I limit security testing to systems I own or have permission to assess. I use public or synthetic examples and protect source identities. Please keep sensitive information out of introductory emails. See the [security policy](SECURITY.md) for reporting guidance.
