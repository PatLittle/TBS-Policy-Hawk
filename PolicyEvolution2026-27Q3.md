<!-- policy-hawk:banner -->
![banner](assets/PolicyHawkBanner.png)

![personal](https://img.shields.io/badge/%E2%9A%A0%EF%B8%8FPersonal%20Project%20/%20Not%20Official%20Government%20of%20Canada%20Guidance%20-FF0000)
# Policy Evolution 2026-27 Q3

**Period covered:** 2026-10-01 to 2026-12-31<br>
**Source:** Auto-analysis comments added to TBS-Policy-Hawk issues.

This file compiles policy-change analysis comments for updates detected during the quarter. Entries are organized chronologically by the supported change or publication date. New collection baselines are not quarterly policy events.

🚨 Issue Summaries and PolicyEvolution Reports are not official guidance, these analysis products use a mix of deterministic and generative techniques to indicate areas of change - ***A Place to Start Not The End of Understanding Policy Evolution***

<!-- policy-hawk:latest-heatmap -->
![TBS Policy Hawk activity heatmap for 2026-10-01 to 2026-12-31](https://raw.githubusercontent.com/PatLittle/TBS-Policy-Hawk/refs/heads/main/screenshots/tbs_policy_hawk_heatmap_2026-10-01_to_2026-12-31.png)

<!-- policy-hawk:currency-profile:start -->
## Policy suite currency profile

This quarter-level view tracks the **currency and change profile of the policy suite as a whole**. It is intentionally kept separate from the instrument-by-instrument analyses below.

![Policy suite currency profile](screenshots/tbs_policy_hawk_currency_profile_2026-10-01_to_2026-12-31.svg)

<!-- policy-hawk:currency-profile-synopsis:start -->
### Currency profile synopsis

> **Scope note:** The Policy Suite currency profile includes only true policy instruments in the listed policy hierarchy. It excludes PINs, glossary changes, and anything outside that hierarchy.

The profile contains **188 current policy instruments** across the ten reporting topics. **Financial management** is the largest area with 59 instruments (31.4% of the suite), followed by **People management** with 41 (21.8%) and **Service and digital** with 25 (13.3%). Together, those three areas account for **66.5%** of current instruments. At the other end of the distribution, **Communications & Federal Identity** contains 4 instruments (2.1%).

The age profile differs sharply across topics. **People management** has the oldest current-version population, averaging **14.3 years**; 68.3% of its instruments are at least five years since their current version, including 48.8% at 10+ years. **Government security** also has a comparatively older profile at **8.5 years** on average, with 75.0% at five years or more. By contrast, **Communications & Federal Identity** averages just **0.9 years**, with 100.0% of instruments revised within the last three years; **Investment Management** is also relatively recent at **2.7 years** on average. These are differences in recency of the current versions, not assessments of policy quality or effectiveness.

In 2026-27Q3, the profile records one instrument modified in **Investment Management**.
<!-- policy-hawk:currency-profile-synopsis:end -->

- **Muted upper rows** show the start-of-quarter baseline (2026-10-01).
- **Saturated lower rows** show the current snapshot (2026-12-27).
- Quarter-to-date changes are shown as **added** (green), **modified** (yellow), and **deleted** (red) instruments.
- The lollipop chart compares average current-version age at the baseline and current snapshot.
- The distribution strips group current-version ages into `<12 months`, `1–3 years`, `3–5 years`, `5–10 years`, and `10+ years`.
- Vertical reference lines provide historical context only; they do **not** imply causation.

<!-- policy-hawk:currency-profile:end -->

<!-- policy-hawk:category-history:start -->
## Policy suite instrument composition

This view counts each **unique active policy instrument in force once**, using document ID as the identity key and the instrument's `category` at each reconstructed snapshot. It uses the same canonical Policy Hawk policy-instrument universe as the currency profile and excludes PINs, glossary changes, and non-instrument hierarchy nodes.

![Policy suite instrument composition](screenshots/tbs_policy_hawk_category_history_2026-27Q3.svg)

As of **2026-12-27**, the suite contains **188 instruments**: **Guidelines 58**, **Directive 47**, **Standard 37**, **Policy 27**, **Guide 15**, **Policy framework 4**.

### Instrument purpose, alignment and audience

Of the **188** instruments, **111 (59.0%) are mandatory** Policies, Directives or Standards; **73 (38.8%) are voluntary** Guidelines or Guides; and **4 (2.1%) are architectural Policy Frameworks**. By usual audience, **31 (16.5%)** are primarily executive/accountability-facing for Ministers and Deputy Heads, while **157 (83.5%)** are primarily implementation-facing for managers and functional specialists.

**Structural shift since 2026-27Q2:** none so far. The mandatory/voluntary balance and usual-audience mix are unchanged from the prior quarter-end snapshot.

> **Interpretation:** Policy Frameworks provide the strategic architecture and explain **why** Treasury Board sets policy in an area; Policies define **what** is expected and are mandatory; Directives and Standards provide mandatory **how** / operational requirements; Guidelines, Guides and Tools provide voluntary implementation guidance. Audience classifications describe the **usual primary audience**, not an exclusive readership.

The stacked bars show the category composition at each quarter-end snapshot available in Policy Hawk; the current quarter uses the latest available snapshot.

## Policy implementation notices by family

Policy Hawk tracks **515 notices** as of **2026-12-27**. These counts describe listings in each source collection and are excluded from the Policy Suite totals.

![PIN distribution and quarterly history](screenshots/tbs_policy_hawk_category_history_2026-27Q3_PIN.svg)

| Notice family | 2026-27Q1 | 2026-27Q2 | 2026-27Q3 |
|---|---:|---:|---:|
| Human Resources Information Notices (HRIN) | 412 | 412 | 410 |
| Contracting policy notices (CPN) | 46 | 47 | 48 |
| Access to Information and Privacy Notices (ATIPN) | 26 | 24 | 25 |
| Policy on Service and Digital Announcements (PSDA) | 18 | 18 | 18 |
| Real Property Policy Notices (RPPN) | 3 | 5 | 7 |
| Security Policy Implementation Notice (SPIN) | 5 | 5 | 6 |
| Project Management Policy Notices (PMPN) | — | — | 1 |
| **Total** | **510** | **511** | **515** |

Manifest capture dates (UTC) for the reporting periods shown above are [2026-27Q1 (2026-07-08)](https://github.com/PatLittle/TBS-Policy-Hawk/blob/1d21738ffaa18a4dc6c7693936bb328b6c7d8404/data/PINs/pin_sources_manifest.json), [2026-27Q2 (2026-09-25)](https://github.com/PatLittle/TBS-Policy-Hawk/blob/f0fca821e4224a62c304104b00c8d957d6be941b/data/PINs/pin_sources_manifest.json), [2026-27Q3 (2026-12-24)](https://github.com/PatLittle/TBS-Policy-Hawk/blob/4d13225a1a5ca4d87cb493d7c2d8db02129c984b/data/PINs/pin_sources_manifest.json).
A dash indicates that the manifest did not track that family.

<!-- policy-hawk:category-history:end -->

---

## 2026-10-01 — Direction on Government of Canada Cyber Security Readiness in the Frontier Artificial Intelligence Era: Security Policy Implementation Notice

**Issue:** [#521](https://github.com/PatLittle/TBS-Policy-Hawk/issues/521)<br>
**Notice identifier:** SPIN 2026-01<br>
**Category:** PIN / SPIN<br>
**GUID:** `pin_spin_ba14ee010f22_added_c118382e9adc_2026-10-01`<br>
**Change type:** pin added

### Policy change analysis

**Evidence:** The new repository capture is `data/PINs/changes/pin_spin_ba14ee010f22_added_c118382e9adc_2026-10-01/current.md`; `data/PINs/changes/pin_spin_ba14ee010f22_added_c118382e9adc_2026-10-01/previous.md` records no prior capture. The [direct Canada.ca notice](https://www.canada.ca/en/government/system/digital-government/policies-standards/spin/direction-government-canada-cyber-security-readiness-frontier-artificial-intelligence-era.html) returned HTTP 200 on 2026-10-02, with the same title, effective date, action codes and EPM deadline. This is an analysis of a newly captured notice, not a before/after amendment to an older local version.

#### Summary

SPIN 2026-01 took effect October 1, 2026. It reinforces existing Government Security and Service and Digital policy requirements with a phased set of cyber security actions focused first on critical services and resilience against AI-enabled threats. It applies to organizations covered by section 6 of the Policy on Government Security and spans federal networked assets, including on-premises and GC-managed cloud environments.

#### Operational direction

| Area | New direction | Practical effect |
|---|---|---|
| **Prioritization and deadline (IDT-1; 7.1–7.2)** | Rank critical services and their supporting systems; submit the prioritized list in TBS's EPM tool by **November 30, 2026**. Start with no more than three highest-priority services where capacity is limited, then extend the approach to remaining services. | Departments need an agreed critical-service scope and submission plan now; the three-service starting point is a recommended phasing method, not a permanent limit. |
| **Asset and exposure visibility (IDT-2–6)** | Maintain application inventories in APM, architecture diagrams, Internet-connection lists for NCTNS, and SBOMs for department-developed software supporting critical services; onboard endpoints to SSC EVA, prioritizing critical services. | Link service owners, assets, dependencies and external exposure so the most consequential gaps can be found and tracked. |
| **Vulnerabilities and identity (ACC-1–3; HRD-1–8)** | Triage alerts, accelerate risk-based patching for high-risk systems, use defensive AI safely, enforce MFA and least privilege, protect privileged and non-person identities, and update awareness exercises for AI-enabled impersonation. | Security and identity teams need shorter response cycles and explicit ownership for service accounts and AI agents. |
| **Containment and detection (FTY-1–5; MTR-1–3)** | Harden edge and remote access, control vendor access, segment critical systems, default-deny outbound Internet traffic in critical-service environments, protect administrator pathways, centralize tamper-resistant logs, and deploy EDR/XDR. | The notice turns the “assume breach” approach into layered controls that restrict lateral movement and support detection. |
| **Response and recovery (PRP-1–5)** | Align cyber event and business-continuity plans, exercise them, maintain response playbooks, test restores against known-good data, and separate/protect critical-service backups. | Departments should demonstrate that critical services can be contained and recovered, rather than relying on untested plans or backups. |
| **Third parties and oversight (7.3; 8; Appendix A)** | Carry relevant security requirements into contracts and ongoing management. TBS will verify exposed perimeter systems, monitor progress and engage senior officials where direction is unmet; Appendix A provides **notional** indicators. | Outsourcing does not remove departmental responsibility. The indicators guide monitoring and should not be read as additional fixed deadlines. |

#### Interpretation and watch item

The SPIN provides concrete implementation priorities and one explicit EPM submission deadline while leaving underlying policy obligations in force. Apart from November 30, several actions use terms such as “regularly,” “up-to-date,” or “where possible,” so the notice itself does not set a uniform completion date for every control. The detailed control and KPI lists in the captured notice remain the source for implementation planning; this summary does not replace them.

---

<!-- policy-hawk:issue-524:start -->
## 2026-10-05 — Amendments to the Directive on the Management of Real Property – Collection of Public Purpose Interests

**Issue:** [#524](https://github.com/PatLittle/TBS-Policy-Hawk/issues/524)<br>
**Notice identifier:** RPPN 2026-3<br>
**Affected document ID:** 32691<br>
**Category:** PIN / RPPN<br>
**GUID:** `pin_rppn_b907dc7ddc07_added_0467ac78b48f_2026-10-05`<br>
**Change type:** pin added

### Policy change analysis

#### Evidence and dates

- **Notice:** [RPPN 2026-3 — Collection of Public Purpose Interests](https://www.canada.ca/en/treasury-board-secretariat/services/federal-real-property-management/real-property-policy-notices/2026-3.html).
- **Current capture:** `data/PINs/changes/pin_rppn_b907dc7ddc07_added_0467ac78b48f_2026-10-05/current.md`.
- **Previous notice evidence:** `data/PINs/changes/pin_rppn_b907dc7ddc07_added_0467ac78b48f_2026-10-05/previous.md` records “No previous capture.” This establishes a newly captured notice, not a proven first publication date.
- **Affected instrument:** Directive on the Management of Real Property (32691), Appendix F. Closest pre-amendment capture: `data/Directive/32691_2026-07-24/20260725T014912Z.md`. The post-amendment text is preserved in [issue #520’s current-version comment](https://github.com/PatLittle/TBS-Policy-Hawk/issues/520#issuecomment-5898127044); the September 29 XML file contains a request-rejection page and is unsuitable for substantive comparison.
- **Notice date and amendment effective date:** September 21, 2026. **Detection/GUID and page-modified date:** October 5, 2026.
- **Live-source check, October 5, 2026:** the direct notice returned HTTP 200 with substantive text matching the capture. The separate directive fetch returned “Request Rejected”; independent live verification of that instrument remains indeterminate.

#### Summary

RPPN 2026-3 explains the September 21 amendment already analyzed in [#520](https://github.com/PatLittle/TBS-Policy-Hawk/issues/520). Departments may collect public-purpose interests sequentially or simultaneously. The notice makes departmental accountability, adherence to the existing priority order for sequential collection, and documentation of the chosen method explicit.

This is implementation direction for a **mandatory Directive**, primarily relevant to real-property practitioners and managers. It does not create a new policy instrument or demonstrate a second amendment in October.

#### Substantive changes and implementation direction

| Area | Evidence before / previous state | Evidence now | Interpretation |
|---|---|---|---|
| **F.2.2 — Collection method** | July 24 capture required simultaneous collection from federal departments, agent Crown corporations, provinces, municipalities and Indigenous groups. | September directive capture allows simultaneous or sequential collection; the notice confirms that choice. | Departments can adapt collection to the transaction. Faster disposal is an intended or possible effect, not a measured outcome. |
| **Sequential collection and F.2.3** | F.2.3 already established acquisition priorities; the amended F.2.2 permits omission of lower-priority interests when disposing for public purpose to a higher-priority group. | The notice expressly requires sequential collection to follow F.2.3’s order of precedence. | The method is discretionary, but priority compliance is not. For other public purposes, the captured order is federal departments, agent Crown corporations, provinces, then municipalities and Indigenous groups at the same tier. F.2.3 separately retains housing-development priority in any order. |
| **Departmental accountability** | No prior local notice exists; the amended F.2.2 itself does not specify how to justify the method selected. | The notice assigns the choice to the department and requires it to reflect the transaction’s circumstances and characteristics. | The department must exercise and support its judgment; the notice does not establish a new TBS approval step. |
| **Rationale and due diligence** | #520 recommended retaining a clear implementation record; that analysis did not identify a new documentation clause in F.2.2. | The notice explicitly directs departments to maintain adequate documentation of why collection is sequential or simultaneous and to complete required due diligence. | Documentation is now explicit in the notice’s operational direction, including for simultaneous collection. The wording presents these responsibilities as continuing; no prior notice supports claiming that the underlying obligation originated here. |

#### Practical effect

1. **Record the choice:** Explain the selected collection method against the characteristics of each transaction. For sequential collection, retain evidence of the priority followed and, where applicable, the condition permitting collection from lower-priority groups to stop.
2. **Use the correct disposal route:** Appendix F concerns disposals not intended to support housing development. The notice does not replace Appendix E’s housing procedures; E.2.2.6 can route housing-suitable property to Appendix F when the intended disposal is not to support housing.
3. **Retain safeguards:** A collection exception is not a general exemption from due diligence or separate Indigenous and official-language consultation obligations. The notice adds no new numerical threshold, reporting deadline or implementation grace period.
4. **Avoid double counting:** Include this newly captured PIN in the Q3 report by its October 5 GUID date, with the September 21 effective date stated. The underlying directive amendment remains the Q2 event analyzed in #520; the PIN is excluded from the instrument composition and currency-profile population.

#### Watch item

Update disposal procedures and decision-record templates to reflect the notice’s explicit rationale-documentation direction. Keep collection of public-purpose interests distinct from any separate duty to consult. The notice does not state that it supersedes another notice, and the absence of a previous capture cannot establish the first publication date.

#### Classification

`pin-update`; `scope-change` — confirms the F.2.2 collection flexibility and conditional lower-priority exception already analyzed in #520, with explicit implementation accountability and documentation direction.

<!-- policy-hawk:issue-524:end -->

---

<!-- policy-hawk:issue-525:start -->
## 2026-10-14 — Leave without pay (LWOP) for compassionate caregiving – Temporary changes to approval process

**Issue:** [#525](https://github.com/PatLittle/TBS-Policy-Hawk/issues/525)<br>
**Category:** PIN / HRIN<br>
**GUID:** `pin_hrin_67aec9a3b5fc_changed_c97215a58d52_2026-10-14`<br>
**Change type:** pin changed

### Policy change analysis

Compared the October 14 HRIN capture with the closest prior repository copy (captured August 26):

- Current: `data/PINs/changes/pin_hrin_67aec9a3b5fc_changed_c97215a58d52_2026-10-14/current.md`
- Previous: `data/PINs/changes/pin_hrin_67aec9a3b5fc_changed_c97215a58d52_2026-10-14/previous.md`
- [Live Canada.ca notice](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice/leave-without-pay-compassionate-caregiving-temporary-changes-approval-process.html) checked October 15, 2026; its Pay Centre links match the current capture.

#### Summary

The notice's two Pay Centre links now point to the current Canada.ca contact page. The 2021 compassionate-caregiving leave direction and the steps for managers and compensation advisors are unchanged. The notice's page-modified metadata moved from July 17, 2024 to October 14, 2026; that date change alone does not create a new policy requirement.

| Area | Previous capture | Current capture | Interpretation |
|---|---|---|---|
| **Manager step 2 and Additional information** | Pay Centre links used the older PSPC contact URL. | Both links use the Canada.ca Pay Centre contact URL. | Contact/navigation update only; managers still submit GC-178 to the Pay Centre or departmental compensation advisor through the regular process. |
| **Approval and pension process** | Manager records the applicable collective-agreement reference on GC-178; compensation advisor sends the form to the Pension Centre. | Same wording and responsibilities. | No change to eligibility, contributions, approval route, deadline, or form handling. |

**Practical effect:** Update any local bookmarks to the Pay Centre contact page. Continue to follow the notice's existing GC-178 process. **Classification:** `reference-update`, `administrative-cleanup`; no substantive policy impact found.

<!-- policy-hawk:issue-525:end -->

---

<!-- policy-hawk:issue-526:start -->
## 2026-10-14 — Temporary change in process: Group insurance benefit plans administration

**Issue:** [#526](https://github.com/PatLittle/TBS-Policy-Hawk/issues/526)<br>
**Category:** PIN / HRIN<br>
**GUID:** `pin_hrin_4010e898044e_changed_30fa303847d0_2026-10-14`<br>
**Change type:** pin changed

### Policy change analysis

Compared the October 14 HRIN capture with the closest prior repository copy (captured August 26):

- Current: `data/PINs/changes/pin_hrin_4010e898044e_changed_30fa303847d0_2026-10-14/current.md`
- Previous: `data/PINs/changes/pin_hrin_4010e898044e_changed_30fa303847d0_2026-10-14/previous.md`
- [Live Canada.ca notice](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice/group-insurance-benefit-plans-administration-public-service-pay-centre-2016.html) checked October 15, 2026; it contains the same changed sentence as the current capture.

#### Summary

The Public Service Health Care Plan application instruction has been shortened from “use Phoenix self service first; if unavailable, contact the Pay Centre by feedback form or phone” to “use the phone.” The page still says, immediately above, that a completed Phoenix self-service application or employee form can establish coverage timing. The conflict makes the new sentence a **possible publication regression**, not reliable evidence that Phoenix self service has been withdrawn. Other temporary group-insurance measures are unchanged.

| Area | Previous capture | Current capture | Interpretation |
|---|---|---|---|
| **PSHCP, application route (item 1.b)** | Apply or change coverage first through Phoenix self service; if unavailable, contact the Pay Centre using its Phoenix feedback form or phone. | “Applicants should first apply to the PSHCP or make changes to their coverage using the phone.” The phone link now points to the Canada.ca Pay Centre contact page. | Removes the explicit first-choice self-service instruction and feedback-form option from this sentence. “Using the phone” is awkward and conflicts with item 1.a; seek source-owner clarification before changing procedures. |
| **PSHCP, coverage timing (item 1.a)** | Completed Phoenix self-service application or TBS-006491 form determines the effective date, subject to the retroactivity rule. | Same wording. | The notice still recognizes Phoenix self-service applications; no supported change to the effective-date rule. |
| **Other plan measures** | PSHCP waiting-period and retroactivity provisions, LWOP coverage, dental reinstatement and basic-life insurance provisions. | Same wording. | No detected change to eligibility, contribution recovery, thresholds, or deadlines. |

**Practical effect:** Flag item 1.b to the notice owner for correction or clarification. Until clarified, do not infer from this one inconsistent sentence that Phoenix self service is unavailable or that phone contact alone constitutes a completed application. **Classification:** `pin-update`, `possible-regression`, `reference-update`. The page-modified date changed from September 9, 2020 to October 14, 2026; that metadata change has no separate policy effect.

<!-- policy-hawk:issue-526:end -->

---

<!-- policy-hawk:issue-527:start -->
## 2026-10-21 — Cabinet Directive on Regulatory Competitiveness and Red Tape Reduction

**Issue:** [#527](https://github.com/PatLittle/TBS-Policy-Hawk/issues/527)  
**Category:** Cabinet Directive  
**GUID:** `cabdir_5100844d79f6319c_2026-10-22_0528dd23f0c7a711`  
**Change type:** cabinet_replacement

### Cabinet direction synopsis

Published **2026-10-21**; takes effect **2026-12-31**. This is an **announced replacement**: the Cabinet Directive on Regulation remains In Force until the transition.

Cabinet makes competitiveness and avoidable regulatory burden more explicit system-management priorities through dedicated competitiveness assessment, the $2-for-$1 burden-offset direction over three years, specified regulatory review cycles, and qualified preference for recognized standards. The shift is toward managing regulatory outcomes and a portfolio of burdens, rather than simply shortening a procedural document. Public protection, Indigenous obligations and other legal constraints remain part of the framework.

Regulators need to prepare assessment, burden and stock-review arrangements; TBS's definitions and supporting instruments will shape execution. The October 21 announcement says key good-regulatory-practice obligations continue, so omitted procedural detail is not by itself evidence of rescission. The relationship to recent property-disposal flexibility (#520/#524), stronger cost-range evidence (#269), and cyber-readiness direction (#521) is analyzed as thematic alignment or tension, not as proven causation.

**Full agent-authored report:** [What it says, its impacts and strategic signal](data/CabinetDirectives/CD_RegCompRedTape20261021/DeepDive.md), including national, strategic, operational and tactical implications; responsibility/action mapping; Q2/Q3 context; evidence and watch items. No raw textual diff is the analytical deliverable.

<!-- policy-hawk:issue-527:end -->

---

<!-- policy-hawk:issue-544:start -->
## 2026-11-19 — Directive on the Management of Projects and Programmes

**Issue:** [#544](https://github.com/PatLittle/TBS-Policy-Hawk/issues/544)<br>
**Document ID:** 32594<br>
**Category:** Directive<br>
**GUID:** `32594_2026-11-19`<br>
**Change type:** policy_update

### Policy change analysis

Compared the September 3 and November 19 repository captures for document 32594 and checked both against their archived HTML. The November 20 recapture reproduces the November 19 Markdown exactly. The live Treasury Board page returned a request rejection when checked on November 20, so the findings below are based on the archived captures. [September 3 capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/dd56ad848552bd433be99074138d9b24a2c3ed9a/data/Directive/32594_2026-09-03/20260903T153038Z.md) · [November 19 capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/20f28af365d383c19398355f38166109b29de862/data/Directive/32594_2026-11-19/20261119T170105Z.md) · [November 20 recapture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/faac7fc070d09057106b7b968a1d9e1740546324/data/Directive/32594_2026-11-19/20261120T033541Z.md) · [Markdown diff and counts](https://github.com/PatLittle/TBS-Policy-Hawk/issues/544#issuecomment-7031791703) · [Treasury Board source](https://www.tbs-sct.canada.ca/pol/doc-eng.aspx?id=32594)

#### Summary

The mandatory Directive on the Management of Projects and Programmes raises the threshold for submitting baseline project information to the Office of the Comptroller General (OCG) from **$25 million to $150 million** and switches to **annual** reporting. It also restructures Appendix E around six core Project Brief topics and adds content specific to the decision sought.

**Classification** · `reporting-change`, `threshold-change`, `approval-change` (submission documentation), `administrative-cleanup` (clause numbering).

#### Substantive changes identified

| Section | September 3 version | November 19 version | Interpretation |
|---|---|---|---|
| **4.1.6 — Project reporting** | For projects costing $25 million or more, senior designated officials collected and submitted baseline scope, schedule, cost and risk information following project approval, expenditure authority, amendments to either, and close-out. | For projects costing $150 million or more, senior designated officials collect and submit the same information to OCG annually. | The band from $25 million up to but below $150 million drops out of this OCG reporting clause. At $150 million and above, the timing changes from five milestones to a yearly cycle. |
| **Appendix E.1.1–E.1.6 — Core Project Brief** | Fourteen topics covered business-case options, life-cycle costs, procurement, project risk and gates, performance measures, governance, and stakeholder consultation. A detailed project cost estimate range was annexed. | Six core topics cover outcomes and benefits, baseline, delivery, risk, governance and controls, and readiness. The brief must avoid duplicating the submission. The baseline calls for a detailed cost-range table and applicable material variations from previous approvals. The brief expressly addresses delivery partners and dependencies, and capacity to operate and sustain the result. | Briefs shift toward decision-ready evidence on delivery and readiness. The former standalone brief item on performance measures, evaluation strategy, and independent evaluation drops out of Appendix E. Sections 4.1.5 and 4.2.21 address departmental monitoring, performance measures and assurance. |
| **Appendix E — Decision-specific content** | Options and comparative assessment were general Project Brief content. | Initial project approval or a significant amendment calls for a summary of the options analysis and the rationale for the selected option. Expenditure authority or an amendment calls for a summary of proposed activities and estimated costs. | Tailor the supplementary brief content to the request. Section D.2.4 also specifies detailed cost and expenditure-authority ranges where applicable. |

#### Practical effect

1. **Project reporting.** Review the portfolio against the $150 million total-cost threshold and plan annual OCG submissions for the projects it covers. Use section 4.1.5 for departmental monitoring and Appendix C for project approval limits.
2. **Treasury Board submissions.** Update the Project Brief around the six core topics, add the content for the authority sought, and coordinate the detailed estimates required under Appendix D. Section D.2 sets out when approval, expenditure authority or an amendment is required.

#### Watch items

- Section 4.1.6 gives an annual cadence. It leaves the first submission date and transition for projects already reporting at milestones unspecified. The archived page metadata shows November 19, 2026 as the page-modified date. Section 1.1 dates the original directive to April 11, 2019. The available evidence establishes the publication change and leaves the amendment-specific commencement date open.
- The captured HTML assigns **E.1.7** to both decision-specific paragraphs. Cite the type of authority sought alongside the clause number when referring to either paragraph.

<!-- policy-hawk:issue-544:end -->

---

<!-- policy-hawk:issue-545:start -->
## 2026-11-24 — Managing Records in Digital Collaboration Environments

**Issue:** [#545](https://github.com/PatLittle/TBS-Policy-Hawk/issues/545)  
**Category:** PIN (ATIPN)  
**Notice identifier:** 2026-01  
**GUID:** `pin_atipn_6c44afc834df_added_89882545712e_2026-11-24`  
**Change type:** pin_added

### Policy change analysis

#### Summary

Access to Information Implementation Notice 2026-01 applies existing recordkeeping, disposition, access and preservation rules to digital collaboration, with Microsoft Teams and Microsoft 365 (M365) as the main examples. It took effect **November 2, 2026**. The archive and notice index record **November 24, 2026** as the page-modified and detection date. The capture was made at 19:15:53 UTC that day. The notice cites paragraphs 70(1)(a) and (c) of the *Access to Information Act*. It refers to existing instruments and identifies no guidance it supersedes. [Treasury Board implementation notice](https://www.canada.ca/en/treasury-board-secretariat/services/access-information-privacy/access-information-privacy-notices/2026-01-managing-records-digital-collaboration-environments.html)

The [current capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/206b448657d410701dd9fe9bb8f6bfc089010387/data/PINs/changes/pin_atipn_6c44afc834df_added_89882545712e_2026-11-24/current.md) is the first archived version. The [previous evidence](https://github.com/PatLittle/TBS-Policy-Hawk/blob/206b448657d410701dd9fe9bb8f6bfc089010387/data/PINs/changes/pin_atipn_6c44afc834df_added_89882545712e_2026-11-24/previous.md) is an absence marker, so the normalized diff already on this issue shows a first capture. The archived notice and index supply the source evidence for this analysis. Classification `pin-update`.

#### Substantive direction

| Area | Direction in the notice | Practical interpretation |
|---|---|---|
| **Business-value records (§§4.1, 5.1–5.2)** | If a collaboration exchange documents a decision, approval, advice or commitment of business value, employees must ensure the record is saved in a designated corporate repository. The original can be treated as transitory once the business-value record is captured and the original has no independent business value, subject to preservation requirements. | The substance and context of the exchange determine its value. Employees need a defined way to carry across the context needed to document the decision or commitment. |
| **Retention and disposition (§§4.2, 5.2–5.3)** | Departments determine and document retention within their governing requirements and disposition authorizations. The notice recommends configuring tools such as Purview and considering shorter defaults for informal messages. It specifies no government-wide chat retention period. | A tenant-wide cleanup has to account for applicable institutional schedules, statutory retention and preservation exceptions. Library and Archives Canada disposition authorization 2016/001 applies within its terms and subject to any contrary institution-specific authorization. |
| **Search scope and control (§§4.4, 5.4)** | Offices of primary interest identify and retrieve responsive records. A reasonable search may extend into M365 compliance or preservation repositories where the request scope and evidence warrant it. Delegated officials decide disputed questions of institutional control. | Document which repositories, custodians, dates and terms were considered and why. Purely personal records fall outside institutional control, while responsive records mixing departmental and personal material go through ATIP processing. A custom audit or metadata report can engage the electronic record-production duty under subsection 4(3), subject to the applicable regulatory limit. |
| **Preservation and holds (§§4.3, 5.5)** | Preserve potentially responsive records when an access request arrives or a legal hold applies, including relevant transitory chats. Target holds by custodian, date and subject where feasible and manage their release following formal notice. | A message can disappear from the user interface while remaining preserved. ATIP, legal, IM and IT need an agreed process for applying, verifying and lifting preservation measures. |
| **Application and training (§§5.6, 6)** | The notice covers institutions under section 3 of the Act, including parent Crown corporations and wholly owned subsidiaries, with an express exception for the Bank of Canada. Institutions outside the scope of the *Directive on Service and Digital* look to their own IM instruments. The notice encourages incorporating collaboration examples into required ATI training. | This is implementation guidance for employees, managers and ATIP, IM, legal and IT specialists. Its recommendations on tools and practices sit alongside the existing binding requirements it cites. |

#### Practical effect

1. Give staff examples of which chat exchanges to save, where to save them and what context to keep. Align routine disposal with approved schedules and preservation triggers.
2. Make the handoff from ATIP or legal to business owners and M365 administrators explicit. Record who can pause disposition, how preservation is verified, and how the search or hold decision is documented.
3. Add collaboration repositories to ATI search procedures where the scope warrants it. A missing item in the visible Teams interface is a reason to assess whether a search of compliance copies is reasonable.

**Authorities** · [Access to Information Act](https://laws-lois.justice.gc.ca/eng/acts/a-1/FullText.html) · [Directive on Access to Information Requests](https://www.tbs-sct.canada.ca/pol/doc-eng.aspx?id=18310) · [Directive on Service and Digital](https://www.tbs-sct.canada.ca/pol/doc-eng.aspx?id=32601) · [LAC disposition authorization 2016/001](https://www.canada.ca/en/library-archives/services/government/information-disposition/records/multi-institution-disposition-authorizations/2016-001-da-transitory-records.html) · [Privacy Regulations](https://laws-lois.justice.gc.ca/eng/regulations/sor-83-508/FullText.html)

<!-- policy-hawk:issue-545:end -->

---

<!-- policy-hawk:issue-548:start -->
## 2026-12-07 — Entry into Force of the Canada–Indonesia Comprehensive Economic Partnership Agreement

**Issue:** [#548](https://github.com/PatLittle/TBS-Policy-Hawk/issues/548)  
**Category:** PIN (CPN)  
**Notice identifier:** 2026-5  
**GUID:** `pin_cpn_6cbcefe62e0c_added_a101d6b9fbe4_2026-12-07`  
**Change type:** pin_added

### Policy change analysis

Compared the PIN evidence for `pin_cpn_6cbcefe62e0c_added_a101d6b9fbe4_2026-12-07`:

- New/current evidence: `data/PINs/changes/pin_cpn_6cbcefe62e0c_added_a101d6b9fbe4_2026-12-07/current.md`
- Prior evidence used for comparison: `data/PINs/changes/pin_cpn_6cbcefe62e0c_added_a101d6b9fbe4_2026-12-07/previous.md`

Treasury Board Secretariat issued **Contracting Policy Notice 2026-5** on December 1, 2026, the day the Canada–Indonesia Comprehensive Economic Partnership Agreement (CEPA) entered into force. Policy Hawk first captured the notice on December 7. The notice explains how the agreement's government procurement chapter applies to federal contracting. [Contracting Policy Notice 2026-5](https://www.canada.ca/en/treasury-board-secretariat/services/policy-notice/2026-5.html)

**Scope of the obligation.** Article 16.3 ties Canadian coverage to procurement covered by the World Trade Organization Agreement on Government Procurement (WTO GPA). TBS explains that this approach uses Canada's existing WTO GPA coverage, thresholds and procurement procedures. [CEPA Chapter 16, Government Procurement](https://www.international.gc.ca/trade-commerce/trade-agreements-accords-commerciaux/agr-acc/indonesia-indonesie/cepa-apeg/text-texte.aspx?lang=eng#a16)

**Operational effect.** Contracting authorities can continue to assess coverage and conduct covered procurements through their existing WTO GPA processes. TBS confirms that those processes satisfy Canada's obligations under the CEPA procurement chapter. The notice directs questions about treaty obligations to Global Affairs Canada. [Contracting Policy Notice 2026-5](https://www.canada.ca/en/treasury-board-secretariat/services/policy-notice/2026-5.html)

<!-- policy-hawk:issue-548:end -->

---
<!-- policy-hawk:issue-547:start -->
## 2026-12-07 — Project Management Policy Notices

**Issue:** [#547](https://github.com/PatLittle/TBS-Policy-Hawk/issues/547)  
**Category:** PIN (PMPN)  
**Notice identifier:** 2026-1  
**GUID:** `pin_pmpn_19559fc30c2c_added_b8ddc21abf80_2026-12-07`  
**Change type:** pin_added

### Policy change analysis

Compared the PIN evidence for `pin_pmpn_19559fc30c2c_added_b8ddc21abf80_2026-12-07`:

- New/current evidence: `data/PINs/changes/pin_pmpn_19559fc30c2c_added_b8ddc21abf80_2026-12-07/current.md`
- Prior evidence used for comparison: `data/PINs/changes/pin_pmpn_19559fc30c2c_added_b8ddc21abf80_2026-12-07/previous.md`

The Office of the Comptroller General began publishing **Project Management Policy Notices (PMPNs)** in 2026 to communicate federal project management updates, interpretation and guidance. Policy Hawk detected the index on December 7, 2026, under the existing Directive on the Management of Projects and Programmes in the policy hierarchy. The index is a new PIN source. This is the first Policy Hawk capture of PMPN 2026-1. [PMPN source index](https://www.canada.ca/en/treasury-board-secretariat/services/information-technology-project-management/project-management/project-management-policy-notices.html)

**PMPN 2026-1** is dated November 19, 2026. It announces that, effective the same day, subsection 4.1.6 of the existing directive raised the threshold for detailed project reporting from **$25 million to $150 million** and moved reporting from **milestone-based to annual**. TBS says the changes are intended to reduce administrative burden and focus detailed reporting on the largest and most material projects. [PMPN 2026-1](https://www.canada.ca/en/treasury-board-secretariat/services/information-technology-project-management/project-management/project-management-policy-notices/amendments-directive-management-projects-programmes-reporting-threshold.html)

Departmental project management teams can use the new threshold and annual cycle to identify which projects are in scope for detailed reporting under subsection 4.1.6. The authority for those requirements is the amended directive. [PMPN 2026-1](https://www.canada.ca/en/treasury-board-secretariat/services/information-technology-project-management/project-management/project-management-policy-notices/amendments-directive-management-projects-programmes-reporting-threshold.html)

<!-- policy-hawk:issue-547:end -->

---

<!-- policy-hawk:issue-549:start -->
## 2026-12-11 — Next Phase of the Fixed Asset Review Implementation

**Issue:** [#549](https://github.com/PatLittle/TBS-Policy-Hawk/issues/549)<br>
**Category:** PIN (RPPN)<br>
**Notice identifier:** 2026-4<br>
**GUID:** `pin_rppn_8e1e78be58c6_added_d9fb636b63d5_2026-12-11`<br>
**Change type:** pin_added

### Policy change analysis

#### Evidence and dates

- **Notice:** [RPPN 2026-4 — Next Phase of the Fixed Asset Review Implementation](https://www.canada.ca/en/treasury-board-secretariat/services/federal-real-property-management/real-property-policy-notices/2026-4.html).
- **Current capture:** [current.md](https://github.com/PatLittle/TBS-Policy-Hawk/blob/96a495bbef59ae92b2e81fbd68ff010beedcbba1/data/PINs/changes/pin_rppn_8e1e78be58c6_added_d9fb636b63d5_2026-12-11/current.md).
- **Previous evidence:** [previous.md](https://github.com/PatLittle/TBS-Policy-Hawk/blob/96a495bbef59ae92b2e81fbd68ff010beedcbba1/data/PINs/changes/pin_rppn_8e1e78be58c6_added_d9fb636b63d5_2026-12-11/previous.md) contains only an absence marker. No comparable earlier notice was found locally. The existing normalized diff shows a first capture, not an amendment to a prior notice; a before/after policy comparison and capture-count comparison would be misleading.
- **Notice date:** November 5, 2026. **Page modified:** December 10, 2026. **Detected:** December 11, 2026; **captured:** 07:54:43 UTC that day. The notice gives no separate commencement date. Detection does not establish first publication.
- The direct Canada.ca source was readable on December 11, 2026 (Ottawa date) and matched the archived substantive text.

#### Summary

TBS sets four priorities for the next phase of Fixed Asset Review (FAR) implementation and commits to aligning its activities and providing progress reports to custodian organizations' senior designated officials for real property. The notice says TBS and custodians consolidated and streamlined the original 119 recommendations from the 2017–2020 horizontal review while retaining their underlying intent.

This is implementation direction for real-property custodians, their senior designated officials and functional teams. It is a PIN, not a new Policy Suite instrument. It identifies no amended policy clause, delegated authority or approval limit.

#### Substantive direction

| Area | Evidence in the newly captured notice | Interpretation |
|---|---|---|
| **Portfolio** | Prioritize portfolios aligned with program needs, value to the Crown and life-cycle management. | Custodians have a stated basis for prioritizing portfolio decisions. No disposal quota, space-reduction target or transaction deadline is specified. |
| **Workforce** | Strengthen real-property knowledge, competencies and professional development. | Workforce capability is an explicit implementation priority; the notice sets no certification requirement or staffing level. |
| **Governance** | Strengthen coordination, horizontal collaboration and decision-making across custodians. | Cross-custodian governance is part of the implementation approach. No new committee, approval gate or transfer of accountability is established in the text. |
| **Data and decisions** | Improve real-property data quality, availability and use for planning, performance measurement and reporting. | Better evidence is a stated priority. The notice does not prescribe a dataset, schema, platform, quality threshold or submission schedule. |
| **Progress reporting** | TBS will align its activities and prepare and provide reports to each custodian's senior designated official for real property. | The express reporting commitment belongs to TBS. The text does not establish a new periodic departmental return, reporting template or due date. |

#### Practical effect and watch items

1. **Align implementation plans:** Custodians can map their FAR work, capability needs, governance arrangements and data improvements to the four priorities. This is a practical inference from the priorities, not a specified new deliverable.
2. **Clarify implementation details with TBS:** Confirm how the original recommendations map to the streamlined approach and how progress reports will be prepared, supplied and used. The notice provides neither a recommendation-by-recommendation crosswalk nor a reporting cadence.
3. **Keep policy and implementation changes distinct:** The notice does not state that it supersedes another notice or rescinds the original recommendations. It references the Auditor General's 2025 office-space report as context, but establishes no specific audit-response milestones. It names no linked or amended Policy Suite instrument; an amendment to the Directive on the Management of Real Property cannot be inferred from this notice alone.

**Classification:** `pin-update`; `reporting-change` (TBS progress-reporting commitment). The notice is excluded from policy-instrument composition and currency-profile counts. Its Q3 entry uses the December 11 detection/GUID date while retaining the November 5 notice date.

<!-- policy-hawk:issue-549:end -->

---

<!-- policy-hawk:issue-551:start -->
## 2026-12-21 - Changes to membership dues for eight (8) Components within the Public Service Alliance of Canada (PSAC)

**Issue:** [#551](https://github.com/PatLittle/TBS-Policy-Hawk/issues/551)<br>
**Category:** PIN (HRIN)<br>
**GUID:** `pin_hrin_130feb66caf7_added_56da69bf367e_2026-12-21`<br>
**Change type:** pin_added

### Policy change analysis

[HRIN notice](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice/changes-membership-dues-eight-components-within-public-service-alliance-canada.html) · [First-capture marker](https://github.com/PatLittle/TBS-Policy-Hawk/blob/37eca743548bb2cabc9aab76519a9f8ed493f0cc/data/PINs/changes/pin_hrin_130feb66caf7_added_56da69bf367e_2026-12-21/previous.md) · [Current capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/37eca743548bb2cabc9aab76519a9f8ed493f0cc/data/PINs/changes/pin_hrin_130feb66caf7_added_56da69bf367e_2026-12-21/current.md)

#### Summary

The November 13, 2026 bulletin announces automatic changes to monthly PSAC component dues effective **January 1, 2027**. TBS listed and modified the notice on December 21. Policy Hawk captured it on December 22 UTC. The archive contains a first-capture placeholder, so the comparisons below use rates stated in the bulletin.

| PSAC component | Previous | From January 1 |
|---|---:|---:|
| Transportation (UCTE) | 0.7368% | 0.7499% |
| Safety and Justice (USJE) | 0.7179% | 0.7373%, plus the unchanged $5 monthly strike rate |
| National Employees (UNE) | 0.6242% | 0.6254% |
| Taxation (UTE) | $22.70 | $26.36 |
| Agriculture (AGR) | 0.7067% | **0.7051%** |
| Health and Environment (UHEW) | 0.4907% | 0.5929% |
| Veterans’ Affairs (UVAE) | 0.6993% | 0.6993% plus $2.63 per month |
| Customs and Immigration (CIU) | 0.44967% plus $3.11 | 0.44967% plus $6.55 |

#### Practical effect

The opening says all members face increases, but the Agriculture entry specifies a decrease. Compensation teams should use the component details when explaining deductions. The notice requires no manual action and directs employee questions to the relevant [PSAC component](https://psacunion.ca/components). It identifies no change to salary rates or Treasury Board policy.

**Classification** `pin-update`

<!-- policy-hawk:issue-551:end -->

---

<!-- policy-hawk:issue-552:start -->
## 2026-12-22 - Inclusive Language in Job Descriptions and Job Titles

**Issue:** [#552](https://github.com/PatLittle/TBS-Policy-Hawk/issues/552)<br>
**Category:** PIN (HRIN)<br>
**GUID:** `pin_hrin_77198fb2b8fe_changed_a99aa69ac309_2026-12-22`<br>
**Change type:** pin_changed

### Policy change analysis

[HRIN notice](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice/inclusive-language-job-descriptions-job-titles.html) · [Previous capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/bb64f38f9d6fe6646206c6eed1b394aa413e5697/data/PINs/changes/pin_hrin_77198fb2b8fe_changed_a99aa69ac309_2026-12-22/previous.md) · [Current capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/bb64f38f9d6fe6646206c6eed1b394aa413e5697/data/PINs/changes/pin_hrin_77198fb2b8fe_changed_a99aa69ac309_2026-12-22/current.md)

#### Summary

The December 22, 2026 revision corrects one legislative reference in the September 12, 2023 HR bulletin. The August 26 and December 22 captures otherwise differ only in page and capture dates.

| Area | Previous | Current | Interpretation |
|---|---|---|---|
| Background | Canada Labour Cod | Canada Labour Code | Restores the final letter of an existing reference. |
| Application | New and updated job descriptions and titles in the core public administration | Unchanged | No new review cycle or implementation date. |

#### Practical effect

HR and classification teams can continue using the same inclusive writing guidance, including OCHRO’s advice on gender-inclusive French when neutral wording is impractical. The edit creates no requirement to reopen completed classifications.

**Classification** `pin-update`, `reference-update`, `administrative-cleanup`

<!-- policy-hawk:issue-552:end -->

---

<!-- policy-hawk:issue-553:start -->
## 2026-12-23 - Cabinet Directive on Regulation (CDR)

**Issue:** [#553](https://github.com/PatLittle/TBS-Policy-Hawk/issues/553)<br>
**Category:** Cabinet Directive<br>
**GUID:** `CD_Regulation20180628_changed_20261223`<br>
**Change type:** Existing source change

### Policy change analysis

[Cabinet Directive](https://www.canada.ca/en/government/system/laws/developing-improving-federal-regulations/requirements-developing-managing-reviewing-regulations/cabinet-directive-regulation.html) · [Previous capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/db77441472a29f16eb0a5c0ac6325105f1db50d9/data/CabinetDirectives/CD_Regulation20180628/captures/20261223/previous.md) · [Current capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/db77441472a29f16eb0a5c0ac6325105f1db50d9/data/CabinetDirectives/CD_Regulation20180628/captures/20261223/current.md)

#### Summary

The outgoing Cabinet Directive on Regulation remains in force until the December 31, 2026 transition. Its revised introduction links to the successor and announces plans to replace all policies under the outgoing directive. Both pages were modified and captured on December 23.

| Area | Before | After | Interpretation |
|---|---|---|---|
| Commencement | December 31 replacement announced | Same date, with a link to the successor | No change to timing. |
| Supporting policies | No transition instructions in the opening notice | All policies under the outgoing directive will be replaced. Consult [GC Wiki](https://wiki.gccollab.ca/Cabinet_Directive_on_Regulation_%28CDR%29) for interim policies. | The notice gives no individual replacement dates. |

#### Practical effect

For files crossing December 31, regulatory teams should check which interim instructions apply before relying on earlier references, such as the Policy on Regulatory Development for impact statements. The notice alone does not establish that each supporting policy has already expired. The operative sections are unchanged. This is the same transition described in [#554](https://github.com/PatLittle/TBS-Policy-Hawk/issues/554) and announced in [#527](https://github.com/PatLittle/TBS-Policy-Hawk/issues/527).

**Classification** `reference-update`, implementation clarification

<!-- policy-hawk:issue-553:end -->

---

<!-- policy-hawk:issue-554:start -->
## 2026-12-23 - Cabinet Directive on Regulatory Competitiveness and Red Tape Reduction

**Issue:** [#554](https://github.com/PatLittle/TBS-Policy-Hawk/issues/554)<br>
**Category:** Cabinet Directive<br>
**GUID:** `CD_RegCompRedTape20261021_changed_20261223`<br>
**Change type:** Existing source change

### Policy change analysis

[Cabinet Directive](https://www.canada.ca/en/government/system/laws/developing-improving-federal-regulations/red-tape-reduction-office/regulatory-reform-reduce-red-tape/cabinet-directive-regulatory-competitiveness-red-tape-reduction.html) · [Previous capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/db77441472a29f16eb0a5c0ac6325105f1db50d9/data/CabinetDirectives/CD_RegCompRedTape20261021/captures/20261223/previous.md) · [Current capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/db77441472a29f16eb0a5c0ac6325105f1db50d9/data/CabinetDirectives/CD_RegCompRedTape20261021/captures/20261223/current.md)

#### Summary

The directive announced on October 21, 2026 still takes effect on December 31. Its revised introduction links back to the outgoing directive and directs regulators to interim policies while the supporting policies are replaced. Both pages were modified and captured on December 23.

| Area | Before | After | Interpretation |
|---|---|---|---|
| Commencement | December 31 replacement announced | Same date, with a link to the predecessor | No change to timing. |
| Supporting policies | No transition instructions in the opening notice | All policies under the outgoing directive will be replaced. Consult [GC Wiki](https://wiki.gccollab.ca/Cabinet_Directive_on_Regulation_%28CDR%29) for interim policies. | The notice gives no individual replacement dates. |

#### Practical effect

Teams preparing to implement the new directive should check the interim policies before updating templates or approval checklists. The notice gives no new reporting deadline or approval threshold. The operative sections are unchanged. This is the same transition described in [#553](https://github.com/PatLittle/TBS-Policy-Hawk/issues/553) and announced in [#527](https://github.com/PatLittle/TBS-Policy-Hawk/issues/527).

**Classification** `reference-update`, implementation clarification

<!-- policy-hawk:issue-554:end -->

---

<!-- policy-hawk:issue-555:start -->
## 2026-12-24 - Student Rates of Pay for 2017

**Issue:** [#555](https://github.com/PatLittle/TBS-Policy-Hawk/issues/555)<br>
**Category:** PIN (HRIN)<br>
**GUID:** `pin_hrin_041c16ebbacf_removed_9bbbd7d21c09_2026-12-24`<br>
**Change type:** pin_removed

### Policy change analysis

[HRIN notice](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice/student-rates-pay-2017.html) · [Previous capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/4d13225a1a5ca4d87cb493d7c2d8db02129c984b/data/PINs/changes/pin_hrin_041c16ebbacf_removed_9bbbd7d21c09_2026-12-24/previous.md) · [Delisting record](https://github.com/PatLittle/TBS-Policy-Hawk/blob/4d13225a1a5ca4d87cb493d7c2d8db02129c984b/data/PINs/changes/pin_hrin_041c16ebbacf_removed_9bbbd7d21c09_2026-12-24/current.md)

#### Summary

The [HR information notices index](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice.html) no longer lists this bulletin. Policy Hawk recorded its absence after two successful checks on the monitoring cycle ending December 24, 2026. On **December 27**, the index still omitted it and the direct link returned **HTTP 200** with the notice text and no redirect.

#### Historical direction

The April 12, 2017 bulletin announced a 5.5% increase over 2014 rates effective May 1, 2017. It also allowed the university rate for students attending college as part of a recognized university degree program.

#### Practical effect

The notice is **delisted but directly accessible**. For historical pay reviews, retain the direct link and August 26 archive. The December record is a listing-removal marker, so there is no comparable new notice text to diff. Delisting establishes neither formal rescission nor a change to current student pay rates.

**Classification** `pin-update`, `administrative-cleanup` (index change)

<!-- policy-hawk:issue-555:end -->

---

<!-- policy-hawk:issue-556:start -->
## 2026-12-24 - Student Rates of Pay for 2014

**Issue:** [#556](https://github.com/PatLittle/TBS-Policy-Hawk/issues/556)<br>
**Category:** PIN (HRIN)<br>
**GUID:** `pin_hrin_d4fe8da39587_removed_dfee9ef924f4_2026-12-24`<br>
**Change type:** pin_removed

### Policy change analysis

[HRIN notice](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice/student-rates-pay-2014.html) · [Previous capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/4d13225a1a5ca4d87cb493d7c2d8db02129c984b/data/PINs/changes/pin_hrin_d4fe8da39587_removed_dfee9ef924f4_2026-12-24/previous.md) · [Delisting record](https://github.com/PatLittle/TBS-Policy-Hawk/blob/4d13225a1a5ca4d87cb493d7c2d8db02129c984b/data/PINs/changes/pin_hrin_d4fe8da39587_removed_dfee9ef924f4_2026-12-24/current.md)

#### Summary

The [HR information notices index](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice.html) no longer lists this bulletin. Policy Hawk recorded its absence after two successful checks on the monitoring cycle ending December 24, 2026. On **December 27**, the index still omitted it and the direct link returned **HTTP 200** with the notice text and no redirect.

#### Historical direction

The February 4, 2014 bulletin announced a 1.5% increase over the 2013 rates for Treasury Board student employment programs, effective January 1, 2014. The later [2017 bulletin](https://github.com/PatLittle/TBS-Policy-Hawk/issues/555) used these rates as its comparison point.

#### Practical effect

The notice is **delisted but directly accessible**. For historical pay reviews, retain the direct link and August 26 archive. The December record is a listing-removal marker, so there is no comparable new notice text to diff. Delisting establishes neither formal rescission nor a change to current student pay rates.

**Classification** `pin-update`, `administrative-cleanup` (index change)

<!-- policy-hawk:issue-556:end -->

---

<!-- policy-hawk:issue-557:start -->
## 2026-12-24 - Revised Student Rates of Pay for 2012 and 2013

**Issue:** [#557](https://github.com/PatLittle/TBS-Policy-Hawk/issues/557)<br>
**Category:** PIN (HRIN)<br>
**GUID:** `pin_hrin_9975d8806b6e_removed_d343b1ed5700_2026-12-24`<br>
**Change type:** pin_removed

### Policy change analysis

[HRIN notice](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice/revised-student-rates-pay-2012-2013.html) · [Previous capture](https://github.com/PatLittle/TBS-Policy-Hawk/blob/4d13225a1a5ca4d87cb493d7c2d8db02129c984b/data/PINs/changes/pin_hrin_9975d8806b6e_removed_d343b1ed5700_2026-12-24/previous.md) · [Delisting record](https://github.com/PatLittle/TBS-Policy-Hawk/blob/4d13225a1a5ca4d87cb493d7c2d8db02129c984b/data/PINs/changes/pin_hrin_9975d8806b6e_removed_d343b1ed5700_2026-12-24/current.md)

#### Summary

The [HR information notices index](https://www.canada.ca/en/treasury-board-secretariat/services/information-notice.html) no longer lists this bulletin. Policy Hawk recorded its absence after two successful checks on the monitoring cycle ending December 24, 2026. On **December 27**, the index still omitted it and the direct link returned **HTTP 200** with the notice text and no redirect.

#### Historical direction

The March 5, 2012 bulletin described a 1.5% increase effective January 1, 2012 and another 1.5% for 2013. It removed step 1 for secondary students and took the Inshore Rescue Boat grid out of the departmental program schedule. It allowed Fisheries and Oceans to continue administering rates under departmental authority in the Terms and Conditions of Employment for Students.

#### Practical effect

The notice is **delisted but directly accessible**. For historical pay reviews, retain the direct link and August 26 archive. The December record is a listing-removal marker, so there is no comparable new notice text to diff. Delisting establishes neither formal rescission nor a change to current student pay or departmental authority.

**Classification** `pin-update`, `administrative-cleanup` (index change)

<!-- policy-hawk:issue-557:end -->

---
