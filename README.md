# Adrian Marshall Ravenscroft

<img src="profile/research.svg" alt="Independent research in cyber threat intelligence and systems assurance" width="960">

<p align="center">
<a href="https://github.com/ravenscroftzero"><img src="profile/github.svg" alt="GitHub" width="112" height="38"></a> &nbsp; <a href="https://gitlab.com/ravenscroftzero"><img src="profile/gitlab.svg" alt="GitLab" width="112" height="38"></a> &nbsp; <a href="mailto:adrianmarshallravenscroft@gmail.com"><img src="profile/email.svg" alt="Email" width="102" height="38"></a>
</p>

I work on **dark web intelligence, digital forensics and incident response**. When a breach claim surfaces, my first concern is whether someone still has access.

## Dark web investigations

A seller may be offering an old collection, a recent export or access to a live system. Each possibility calls for a different response.

I trace the claim across aliases and earlier disclosures. I compare the age of the records with the likely window of access and the date of the earliest post I can verify. If three posts contain the same unusual typo, I check whether all three copied an earlier account before treating them as independent reports.

If the evidence warrants a warning, I can notify the affected team before I know who was behind the post. I preserve the relevant timestamps and source references, explain what remains uncertain and keep identifying details out of the wider report.

## Incident response

**I record “listing removed” and “access revoked” as separate findings.**

Where a provider can act on an exposed file or an impersonation page, I prepare a redacted abuse report and track the removal request. On systems I’m authorized to manage, I can restrict an affected account, revoke active sessions and coordinate credential resets.

I then check identity and application records for continued access. If the logs end before the change took effect, I leave that finding open and record what evidence would resolve it.

## Systems research

I’m interested in what happens after an error is discovered. When an analyst retracts a source, I want to know which AI recommendations still depend on it. When a sensor fails, I want to know how long its last reading remains on the operator’s display.

The interval I care about starts when the first contradictory evidence arrives and ends when a person has enough information to act.

## Areas of practice and research

<details>
<summary><strong>Threat intelligence and digital forensics</strong></summary>

| Area | Method |
| --- | --- |
| Source evaluation | Trace the earliest available reference, distinguish firsthand reporting from quotation and document common sources. |
| Dark web exposure assessment | Compare the claim with earlier disclosures and records the affected party can lawfully verify. Keep private records out of the assessment. |
| Open-source intelligence | Establish what public records corroborate, when they were available and whether they changed after publication. |
| Attribution | Evaluate a familiar alias, the account using it and the actor behind an incident as separate questions. Record plausible alternatives. |
| Incident reconstruction | Align endpoint, network, identity and application records. Account for time zones, clock drift and delayed ingestion. |
| Protective intelligence | Identify who may be affected, what can be shared safely and which new facts would justify revising a warning. |

</details>

<details>
<summary><strong>Incident response and security engineering</strong></summary>

| Area | Method |
| --- | --- |
| Evidence preservation | Record the source, collection time, handling history and integrity checks for authorized evidence. Work from copies where appropriate. |
| Containment | Establish the affected identities and services with the system owner. Document the scope, timing and expected impact of each intervention. |
| Incident coordination | Prepare a short handoff for the owner or response team with confirmed facts, open questions and the next decision. |
| Recovery | Check that legitimate access works, verify that affected sessions have ended and review subsequent activity for recurrence. |
| Detection engineering | Compare event time with alert delivery, test the same condition after a correction and measure false alarms against routine activity. |
| Malware analysis and reverse engineering | Distinguish what a file’s structure suggests from behavior observed in an isolated lab. |
| Operating systems | Examine how process isolation, memory protection and privilege boundaries limit the impact of a fault. |

</details>

<details>
<summary><strong>AI agents, machine learning and verification</strong></summary>

| Area | Research focus |
| --- | --- |
| Agent evaluation | Define expected outcomes before testing. Score the final result, evidence quality and the decision to ask for human review separately. |
| Multi-agent systems | Trace shared documents and tool outputs across agents to identify dependent conclusions and duplicate evidence. |
| Tool reliability | Test how an agent responds to stale data, missing fields and a plausible result that conflicts with an independent reference. |
| Model evaluation | Compare a model against a simpler baseline, then examine errors by input quality and operating condition. |
| Human oversight | Identify the decisions an operator can reverse, the information needed to do so and the time available. |
| Formal verification | State the property a model must satisfy and make explicit which assumptions still require physical testing. |

</details>

<details>
<summary><strong>Electronics, semiconductors and embedded computing</strong></summary>

| Area | Research focus |
| --- | --- |
| Analog and digital electronics | Separate sensor noise from amplifier drift, converter error and sampling effects. |
| FPGA, ASIC and RTL design | Examine reset behavior, timing assumptions and how data stays paired with its timestamp across clock domains. |
| Semiconductor engineering | Relate device variation, packaging and thermal stress to instrument drift and reliability. |
| Firmware and hardware security | Study recovery after an interrupted update and the limits of what boot measurements establish. |
| Computer architecture | Account for memory traffic, scheduling and latency under load when comparing compute designs. |
| RF, signal and image processing | Measure how sampling, filtering and interference affect the visibility and timing of short events. |

</details>

<details>
<summary><strong>Defense, aerospace and human systems</strong></summary>

| Area | Research focus |
| --- | --- |
| Defense information systems and C4ISR | Preserve source identity, uncertainty and observation time as reports move between systems. |
| Avionics and space systems | Distinguish an onboard fault from a delayed telemetry update or a break in the communications link. |
| Robotics and autonomy | Study how conflicting sensor readings affect navigation confidence and the handover to a human operator. |
| Wearable electronics and biosignals | Separate motion artifacts from physiological changes while limiting the personal data retained. |
| Human factors | Compare how display cues affect recognition of stale information under time pressure. |
| Critical infrastructure | Identify shared dependencies between redundant services and evaluate recovery when a common component fails. |

</details>

<details>
<summary><strong>Scientific computing, mathematics and physical systems</strong></summary>

| Area | Research focus |
| --- | --- |
| Numerical analysis | Compare independent calculations and quantify the effects of rounding, input uncertainty and evaluation order. |
| Mathematics and statistics | Identify model assumptions, test sensitivity and report the range over which a conclusion holds. |
| Physics and instrumentation | Model thermal drift, document calibration and build an uncertainty budget for repeatable measurements. |
| Materials and manufacturing | Study how bending, heat and repeated use change the behavior of sensors and conductive materials. |
| Bitcoin, blockchain and applied cryptography | Check protocol interoperability and transaction validation against published reference cases in isolated environments. |
| Quantum computing and hardware | Compare repeated measurements under changing noise conditions and separate readout error from model assumptions. |

</details>

<details>
<summary><strong>Selected references</strong></summary>

- [NIST Incident Response Recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [FIRST CSIRT Services Framework](https://www.first.org/standards/frameworks/csirts/csirt_services_framework_v2-1)
- [FIRST on source evaluation and information reliability](https://www.first.org/global/sigs/cti/curriculum/source-evaluation)
- [UK Common Analytical Standards](https://www.gov.uk/government/publications/phia-common-analytical-standards/phia-common-analytical-standards)
- [NIST Guide to Cyber Threat Information Sharing](https://csrc.nist.gov/pubs/sp/800/150/final)
- [FIRST Traffic Light Protocol](https://www.first.org/tlp/)
- [NIST Systems Security Engineering](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

</details>

## Contact

Feedback, technical questions and support requests  
[adrianmarshallravenscroft@gmail.com](mailto:adrianmarshallravenscroft@gmail.com)

Please omit credentials, private records and confidential source details from email. See the [security policy](SECURITY.md) for sensitive reports.
