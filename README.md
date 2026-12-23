# Adrian Marshall Ravenscroft

<img src="profile/observatory.jpg" alt="Radio telescope on a mountain ridge at dusk" width="960">

<p align="center">
<a href="https://github.com/ravenscroftzero"><img src="profile/github.svg" alt="GitHub" width="112" height="38"></a> &nbsp; <a href="https://gitlab.com/ravenscroftzero"><img src="profile/gitlab.svg" alt="GitLab" width="112" height="38"></a> &nbsp; <a href="mailto:adrianmarshallravenscroft@gmail.com"><img src="profile/email.svg" alt="Email" width="102" height="38"></a>
</p>

Adrian Marshall Ravenscroft is an independent researcher in **cyber threat intelligence, digital forensics and systems engineering**. He reconstructs security incidents and studies how people and automated systems act on incomplete evidence.

Three intelligence reports can trace back to a single observation. Two instruments in a cockpit can share one faulty sensor. A central question in his research is how to detect that dependence while there is still time to change a decision.

## Incident reconstruction

**14:06** An administrator disables an account.  
**14:11** A monitoring console reports a successful request under the same identity.

In this example, five minutes separate the intervention from the alert. The decisive timestamp belongs to the application that accepted the request.

Ravenscroft compares the application record with the identity provider’s log and checks for clock drift. A request accepted at 14:04 points to a delay in reporting. For a request accepted at 14:09, the next step is to establish which session the application honored and when the restriction reached that service.

The reconstruction identifies the last confirmed activity, the scope of the intervention and the point at which the available evidence runs out.

## Investigative practice

<details>
<summary><strong>Threat intelligence and source assessment</strong></summary>

**Origin of a claim.** A report may pass through a broker, a closed forum and several public channels under different names. Ravenscroft traces the earliest version available for review and compares publication dates, edits and details that survived republication. An unusual omission repeated across several accounts can reveal a common source.

**Identity and continuity.** An established alias can change hands. A new account can inherit the language and reputation of an earlier one. The assessment distinguishes continuity of the account, control of the material and responsibility for the underlying event. Each conclusion carries its own degree of confidence.

**Exposure assessment.** The age of a sample, the date of its first appearance and the last verified access to the affected system answer different questions. The owner can often confirm a record format or a retired field without disclosing personal records. That comparison helps distinguish a recycled collection from evidence of a recent exposure.

**Warning and disclosure.** When the potential impact warrants early notice, Ravenscroft can alert the affected party with enough detail to check the claim. The notice identifies what remains uncertain and when the assessment should be revisited. Wider circulation excludes identifying source details.

</details>

<details>
<summary><strong>Digital forensics, incident response and recovery</strong></summary>

**Evidence handling.** The working record preserves where each item came from, when it was obtained, who handled it and which transformations preceded analysis. Original material remains separate from the copies used to align timestamps and compare events.

**Scope and intervention.** Ravenscroft correlates endpoint activity, network events and identity records to identify affected accounts and services. Within an agreed scope, he can restrict an account, revoke sessions and coordinate credential replacement with the system owner. The record includes the effective time of each change and any interruption to legitimate users.

**External exposure.** Where a service provider controls an exposed file or an impersonation page, the response can include a redacted abuse report and follow-up on removal. The provider’s response establishes what happened to the publication. The affected organization’s records establish whether unauthorized activity continued.

**Recovery.** Verification covers the previously active session, normal access for legitimate users and subsequent activity on dependent services. Gaps in coverage remain explicit, including the earliest time at which a recurrence could have been observed.

</details>

<details>
<summary><strong>Security engineering and software behavior</strong></summary>

**Detection engineering.** A controlled exercise provides a known sequence of events. Comparing it with what reached the analyst separates collection gaps, processing delays and decisions made by a detection rule. Repeating the exercise alongside ordinary workloads tests the correction and its cost in false alarms.

**Reverse engineering and malware analysis.** File structure, imported functions and embedded configuration suggest possible behavior. Observations in an isolated environment establish which processes started, which resources changed and which conditions were present during the run.

**Operating systems and service boundaries.** Process isolation, memory protection and delegated privileges shape how far a fault can propagate. The analysis follows an operation across service boundaries and records where a change in authority should take effect.

</details>

## Engineering research

Ravenscroft’s longer-term research follows a correction from its source to the last decision it affects. The aim is to measure how long a withdrawn report, a stale sensor reading or a numerical error can continue to influence a system.

<details>
<summary><strong>Artificial intelligence, machine learning and autonomous agents</strong></summary>

**Evidence across agents.** One agent retrieves a document, a second summarizes it and a third cites both versions. An evaluation can withdraw the original document and follow its influence through cached results, summaries and later recommendations. The most revealing output is the first decision that should have changed but remained in force.

**Model evaluation.** Research interests include calibration, performance under changing input conditions and comparisons with simpler statistical baselines. An aggregate score can conceal a recurring error in a small set of consequential cases. Examining those cases separately helps establish when a model should defer to an analyst.

**Tool use and human review.** A tool can return a valid result for the wrong time period. Testing follows whether the agent notices the mismatch, explains its effect and pauses before an irreversible action. For a human reviewer, the key measures are the information available at handover and the time left to intervene.

**Formal verification.** A useful property for an autonomous system is that an expired observation cannot authorize a new action. The research question extends to how the implementation represents time, resets a clock and handles a missing timestamp.

</details>

<details>
<summary><strong>Microelectronics, computer architecture and embedded systems</strong></summary>

**Measurement chains.** A signal passes through a sensor, an analog front end, a converter and digital filters before it reaches a display. Calibration, sampling error, amplifier drift and processing delay each affect what the displayed value means.

**Digital design.** Research on RTL, FPGA and ASIC architectures examines how samples stay associated with their timestamps across clock domains, resets and interrupted transfers. At the processor level, memory contention and scheduling affect the delay between acquisition and use.

**Firmware and hardware security.** An interrupted update can leave software, configuration and stored state at different revisions. Recovery analysis examines which version starts, which settings survive and what evidence remains available to an operator.

**Semiconductors and materials.** Device variation, packaging, heat and mechanical stress can alter a measurement over the life of an instrument. Repeat measurements under controlled conditions help separate material changes from calibration error.

**Radio frequency and imaging.** A short pulse may span only a few samples. Comparing the original signal with a filtered trace or a compressed image sequence reveals how much timing information survives processing.

</details>

<details>
<summary><strong>Aerospace, defense systems and human performance</strong></summary>

**Avionics and space systems.** A ground station can receive a fresh transmission containing an old measurement. Comparing acquisition time, transmission time and display time helps distinguish a sensor fault from a communications delay.

**Command and decision support.** In C4ISR systems, a single observation may arrive through several reporting paths. Research focuses on retaining source identity, uncertainty and age as reports are combined into a common operational picture.

**Robotics and autonomy.** A handover can arrive too late even when a system correctly detects conflicting sensor inputs. Evaluation follows the interval between the first discrepancy, the warning and the point at which an operator can take effective control.

**Wearable systems and biosignals.** Motion, contact pressure and temperature can change a signal during physical activity. A useful warning tells the wearer when a reading has become unreliable while limiting the personal information kept on the device.

**Critical infrastructure.** Two redundant services may depend on the same clock, power supply or communications link. Mapping those dependencies makes it possible to test whether a backup remains available under the conditions that disabled the primary service.

</details>

<details>
<summary><strong>Scientific computing, mathematics and physical measurement</strong></summary>

**Numerical methods.** Equivalent mathematical expressions can behave differently at finite precision. Comparing independent calculations against a higher-precision reference helps locate where rounding, cancellation or evaluation order begins to affect a conclusion.

**Statistics and experimental physics.** A measurement carries uncertainty from the instrument, the environment and the model used to interpret it. Sensitivity analysis identifies which assumptions can change the result and which additional measurement would be most informative.

**Distributed systems and applied cryptography.** Research covers interoperability, transaction validation and agreement on state across independent implementations of blockchain protocols. Published test cases provide a common basis for comparing results.

**Quantum computing and instrumentation.** Repeated runs under varying noise conditions provide a way to study how device behavior, preparation and readout affect the interpretation of a computational result.

</details>

<details>
<summary><strong>Selected technical references</strong></summary>

- [Source evaluation and information reliability](https://www.first.org/global/sigs/cti/curriculum/source-evaluation) · FIRST
- [Common Analytical Standards](https://www.gov.uk/government/publications/phia-common-analytical-standards/phia-common-analytical-standards) · UK PHIA
- [Incident Response Recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · NIST SP 800-61 Rev. 3
- [CSIRT Services Framework](https://www.first.org/standards/frameworks/csirts/csirt_services_framework_v2-1) · FIRST
- [Engineering Trustworthy Secure Systems](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final) · NIST SP 800-160 Vol. 1 Rev. 1
- [Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) · NASA

</details>

## Contact

Technical correspondence, feedback and support  
[adrianmarshallravenscroft@gmail.com](mailto:adrianmarshallravenscroft@gmail.com)

For sensitive reports, follow the [security policy](SECURITY.md). Please keep credentials, private records and source identities out of email.
