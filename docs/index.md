# AI Impact Assessment (in a hypothetical case): AgroClima AI  
**Pedro Trujillo Vargas**  
pe.trujillo@uniandes.edu.co  
**Maestría en Inteligencia Artificial**  
**Universidad de Los Andes**  
**Ética de la IA**  

**System assessed:** AgroClima AI, an agricultural recommendation system  
**Requested by:** Ministry of Agriculture (legal department, ethics committee, and technical team), in alliance with a public university, an agricultural federation, and a technology company  
**Assessment:** AI Impact Assessment (independent assessment, pre-deployment and pre-expansion)  
**Jurisdiction:** Republic of Colombia  
**Date:** November 27, 2026 · **Version:** 1.2 EN (English translation of Spanish v1.2, dated November 25, 2026)  
**Methodology:** AI Impact Assessment (AIIA) v2.0, complemented with the Fundamental Rights and Algorithms Impact Assessment (FRAIA) and the Ethical-Legal Toolkit, adapted to the applicable Colombian legal framework  
**Status of the system assessed:** pilot in operation; assessment requested before national expansion and before use as an input for prioritizing credit, subsidies, agricultural insurance, and technical assistance  

> **Confidentiality and use notice.** This document contains information relevant to the system's governance. The full version is subject to the right of access to public information (Ley 1712 de 2014), with the applicable legal exceptions. Publication of the summary and of the main findings is mandatory for the uses that Joint Directive 007 de 2025 requires.

---

## Abstract

AgroClima AI is an AI system of Colombia's Ministry of Agriculture, in alliance with a public university, an agricultural federation, and a technology company, that recommends sowing dates, fertilizer amounts, and climatic and phytosanitary alerts to small and medium-sized producers, and predicts yields; the Ministry plans to scale it nationally and use it to prioritize credit, subsidies, insurance, and technical assistance. The AIIA v2.0 methodology is applied, complemented by the FRAIA and an ethical-legal toolkit, adapted to the Colombian framework (Ley 1581/2012, Circular 002/2024, T-067/2025, Directive 007/2025). Main risks: scarce or unrepresentative data, exclusion of producers without connectivity, algorithmic discrimination in benefit allocation, insufficient personal-data protection, and lack of documented explainability and objection mechanisms. Main benefits: timely early warnings and optimized fertilization. **Decision: approve only a limited pilot of the recommendation function; defer prioritization until conditions are met and reassess.**

## Theoretical framework

The framework is not an isolated literature review: each concept is linked to a concrete dimension of the AgroClima AI assessment.

### 1.1 Responsible artificial intelligence

Responsible AI is an approach that requires aligning the design, implementation, and use of AI systems with human rights, dignity, and social welfare, verifiable across the life cycle (OECD, 2019; UNESCO, 2021). For AgroClima AI this means that the Ministry's claim of "social benefit" is not sufficient: the benefit must be documented, measured, and distributed without discrimination. The socio-technical approach (Dignum and Dignum, 2018) additionally requires analyzing the system's effects together with its institutional and cultural context, not only its technical performance. Colombia's National AI Policy (CONPES 4144 de 2025) explicitly adopts the axes of ethics, governance, and risk mitigation, and guides this report.

### 1.2 Applied AI ethics: dignity, autonomy, and non-maleficence

Applied AI ethics examines how concrete technological decisions affect concrete people (Floridi et al., 2018). The dignity of persons and the pursuit of justice are aims of the Colombian State (Arts. 1 and 2 of the Constitution). The non-maleficence criterion requires asking not only whether the system "works," but whether it can cause harm even when operating as designed: a model accurate on average can be systematically unreliable for producers in areas without data coverage. The moral-integrity approach (Kaptein and Wempe) adds that ethical decisions must be consistent with one another and between institutional discourse and practice: the concerns expressed by peasant organizations cannot be filed away without a verifiable response.

### 1.3 Algorithmic accountability

Algorithmic accountability requires that every output of an automated system be attributable to people and institutions able to answer for it (Mittelstadt et al., 2016). In a four-entity consortium (Ministry, university, federation, technology company), diffuse attribution is in itself a governance risk. Ruling T-067 de 2025 and Joint Directive 007 de 2025 give effect to this principle by requiring the State to have active and passive transparency over its algorithmic systems, and the SIC's Circular 002 de 2024 demands "demonstrable accountability" in AI data processing.

### 1.4 Algorithmic transparency and access to information

The Constitutional Court (T-067 de 2025) defined algorithmic transparency as "the availability of information about algorithmic systems that allows one to understand their operation and assess their performance," with two facets: active (periodic publication of information on design and operation) and passive (understandable responses to requests). Joint Directive 007 de 2025 sets the minimum disclosure content and, for systems that allocate benefits or subsidies or affect vulnerable populations (Art. 13), additionally requires publication of decision criteria, an explanation of the use, a pre-deployment algorithmic impact analysis, mitigation measures, and objection procedures (Art. 14). This is the direct Colombian legal basis for this assessment and for Section F.

### 1.5 XAI and the right to explanation

The XAI literature distinguishes pre-hoc explanations (interpretable design), post-hoc (methods over opaque models), and instance-level explanations (why this output, for this holding?) (Doshi et al., 2020). Crabtree et al. (2018) warn that a "right to explanation" formulated in the abstract can be counterproductive if it is not linked to effective human intervention and to accountability. Directive 007 de 2025 (Art. 17) recognizes that, when publishing source code is not feasible, a "significant explanation" in plain language must exist. AgroClima AI requires audience-differentiated explanations: the producer, the extension agent, the auditor, and the oversight body (Section F.2).

### 1.6 Algorithmic bias, fairness, and discrimination

Bias can be pre-existing (inherited from the data and from society), technical (design), or emergent (context of use) (Friedman and Nissenbaum, 1996). Research on disparate-impact discrimination shows that a system can be discriminatory in its effect on a group even if not by intent or by explicit variables (Barocas and Selbst, 2016; ProPublica, 2016). Fairness metrics (demographic parity, equality of opportunity, calibration) are mutually incompatible in general conditions, so choosing metrics is a political decision that must be documented (Calders and Verwer, 2010; Chouldechova, 2017; Hardt, Price, and Srebro, 2016; Kleinberg, Mullainathan, and Raghavan, 2017). In AgroClima AI the relevant risk is structural: if historical data come predominantly from technology-intensive and connected holdings, the model may "not see" rural, Indigenous, and Afro-Colombian communities and, in subsidy prioritization, reproduce or aggravate exclusion (Sections D and E.2). The Dutch childcare benefits scandal (Amnesty International, 2021) documents what happens when an algorithmic system uses proxy factors (nationality as a fraud-risk factor) against families of Antillean origin and low income, with no effective objection channel: unfounded accusations for years, debt, evictions, and the fall of the cabinet in 2021. It is the clearest precedent that disparate-impact discrimination and opacity are real risks, not hypothetical ones.

### 1.7 Privacy and personal data protection

Personal data processing in Colombia is governed by Ley 1581 de 2012 and Decreto 1377 de 2013, with the SIC as supervisory authority. The SIC's External Circular 002 de 2024 extends these principles to AI systems: balancing on the grounds of suitability, necessity, reasonableness, and proportionality; a documented privacy impact study when the risk is high; data truthfulness and quality; and the right of data subjects to be informed about the processing "at any time and without restriction." The Ibero-American Network for Data Protection (RIPD) recommendations for AI (2019) add purpose limitation and the prohibition of commercial reuse without a new legal basis, a central point given the documented concern of peasant organizations that the data could be used by insurers, banks, and buyers.

### 1.8 Fundamental rights, equality, and special protection

The FRAIA (Netherlands Ministry of the Interior and Kingdom Relations, 2022) organizes the analysis into four clusters of rights: rights pertaining to the person, liberty rights, equality rights, and procedural rights. For AgroClima AI, the right to equality (Art. 13 of the Constitution) and due process (Art. 29 of the Constitution) are joined by the constitutional protection of Indigenous communities (Art. 330 of the Constitution, Ley 70 de 1993, ILO Convention 169 ratified by Ley 21 de 1991) and the differentiated approach required by the National Development Plan (Ley 2294 de 2023). The right to prior consultation applies when a measure directly affects ethnic communities: a national policy for allocating agricultural support based on an algorithmic system may fall within that scope, and it must be assessed case by case with the affected communities.

### 1.9 Human oversight

Meaningful human oversight requires that a competent person can understand the system, intervene, correct or override its outputs, and be accountable (analogous to Art. 14 of Regulation (EU) 2024/1689, used here as an analytical reference and not as applicable law). In Colombia, ruling T-323 de 2024 set twelve criteria for AI use in the judiciary (among them "non-substitution of human rationality," transparency, and human control) and ordered the issuance of the corresponding guidelines; the PCSJA24-12243 de 2024 agreement operationalized them and attributes to the judicial official every decision made with AI support. This standard applies to the Ministry's prioritization decisions: the system's score is input, not the decision.

### 1.10 AI governance and risk management

AI governance distributes responsibilities among developers, providers, deployers, and overseers across the life cycle (CONPES 4144 de 2025; NIST, 2023; ISO/IEC, 2023). This report's risk-management method follows AIIA v2.0: level classification (applicable as a reference; in Colombia the binding instrument is Directive 007 de 2025), inherent and residual assessment, and treatment by reduction, avoidance, or documented acceptance (Section D and risk register). The AIIA v2.0 risk analysis, like the FRAIA, is carried out by a multidisciplinary team, not a technical-only one.

### 1.11 Proportionality and necessity

AIIA v2.0 makes proportionality the central question of its Part A: is the use of AI proportionate to the problem, and are there less radical means to achieve the objective? (AIIA v2.0, ch. 3). Circular 002 de 2024 operates a four-criterion test (suitability, necessity, reasonableness, strict proportionality) that is applied in Section B to each function of the system separately, because the recommendation function and the prioritization function have different risk profiles.

### 1.12 The common good, participation, and the democratic deficit

Coeckelbergh (2024) argues that the claim that AI must serve the "common good" conceals who defines it and by what procedure; the democratic deficit in current governance is reduced by active citizenship and deliberation, not only by technical audits. For AgroClima AI this means that peasant organizations, the agricultural federation, and ethnic communities are not "users" but holders of the decisions on the system's scope (Sections G.4 and H).

### 1.13 Environmental sustainability

AIIA v2.0 (ch. 2.2) requires assessing the ecological footprint of the system's life cycle (energy, water, materials) and considering simpler models when they achieve the same end. Although consumption figures are not yet standardizable, the principle guides: predicting sowing and fertilization calendars from tabular data is feasible with compact models; incorporating satellite imagery requires documenting the computational cost of periodic retraining (Sections E.5 and G.1).

### 1.14 Methodological adaptation to the Colombian context

AIIA v2.0 was drafted for the Dutch public sector and refers to Regulation (EU) 2024/1689 as the risk-level reference. Colombia still has no comprehensive AI law (ruling C-212 de 2026 confirms this; bill PL 025 de 2026 (Chamber of Representatives) and bill PL 065 de 2026 (Senate) are pending); the binding basis is Ley 1581 de 2012, Decreto 1377 de 2013, Ley 1712 de 2014, the SIC's Circular 002 de 2024, ruling T-067 de 2025, Joint Directive 007 de 2025, ILO Convention 169, and constitutional case law. The structure and questions of AIIA v2.0 and the FRAIA are retained; the Dutch legal references are replaced by the Colombian ones, and the AI Act classification is used as an analytical reference (Section D), not as an applicable legal classification. The ethical-legal toolkit (Flórez Rojas, n.d.) provides the four-category checklist structure (organizational, development, ethical-legal, and testing), integrated into Sections B, C, E, and G and into the traceability matrix.

## Introduction and scope (Section A)

AgroClima AI is a pilot-stage AI system that generates agricultural recommendations (sowing, fertilization, alerts, yield) for small and medium-sized producers, from climatic, soil, satellite, holding, and production-practice data. Colombia's Ministry of Agriculture, in alliance with a public university, an agricultural federation, and a technology company, requests that its impact be assessed before national expansion and before its use to prioritize credit, subsidies, insurance, and technical assistance.

**Objective.** To determine whether use of the system is necessary, proportionate, legally admissible, and ethically acceptable, and to set the conditions and safeguards for each phase.

**Affected populations.** Directly: data-holding producer users and extension agents and agricultural technicians. Indirectly: peasant, Indigenous, and Afro-Colombian communities with lower connectivity; insurers, banks, and buyers in a secondary use of the data; the entity that allocates resources.

**Scope.** Includes the life cycle from pilot to national production and both functions (recommendation and prioritization). Excludes the internal financial management of each holding and third-party systems that consume the outputs.

**Limitations.** No technical documentation of the model, validation metrics, evidence of consent, security controls, or definition of responsibilities is on record; the gaps are listed in Annex B and condition the decision.

## Purpose, necessity, and justification of the use of AI (Section B)

**Problem.** Climate variability affects small and medium-sized producers, and access to technical advice is uneven: some areas have a nearby weather station and rich data, others have low coverage where information arrives late or not at all. The technical team acknowledges that the model works better where sufficient data exist.

**Main objective.** To deliver localized and timely agricultural recommendations. **Secondary objectives:** reduce losses from climate and pests, optimize fertilizers, predict yield and, in the expansion phase, prioritize producers for technical assistance, credit, subsidies, and insurance.

**Why AI?** The problem combines many variables (climate, soil, crop, history, water) with temporal patterns beyond the capacity of homogeneous manual analysis across the whole territory; machine learning generalizes from historical data and is updated. A non-AI alternative is viable: zonal agronomic norms, weather bulletins, and technical visits. AI adds scale and personalization, but it does not replace rural extension.

**Necessity and proportionality (test of Circular 002 de 2024).** *Recommendation:* suitable and proportionate if it remains as support to the producer and the extension agent, with human oversight and non-digital channels; the expected benefit reasonably outweighs the risks, which are mitigable. *Prioritization of public benefits:* the need has not yet been demonstrated. Assigning credit and subsidies on the basis of an algorithmic score affects access to essential public services and due process (Art. 29 of the Constitution); efficiency in allocation does not, by itself, justify an automated decision over people. The claimed benefit is compatible with the National Development Plan (Ley 2294 de 2023), but proportionality is achieved only with public criteria, human review, and non-discrimination guarantees, which are absent today. **Conclusion:** the recommendation function is necessary and proportionate under conditions; the prioritization function is not, in the current state of evidence.

## Description of the system and its context of use (Section C)

**Technology type.** A machine-learning system with five output families: yield prediction (regression), early warnings (classification/anomaly detection), sowing date and fertilizer amount (constrained optimization), and producer prioritization (scoring). The specific architecture, provider, and models are not documented; a hybrid system of tabular models and, possibly, satellite imagery is assumed.

**Data sources.** Weather stations and satellite imagery (third parties), soil and holding records, crop and yield history, fertilization practices, sowing dates, water availability, pest reports, records from agricultural technicians, and forms completed by producers or extension agents.

**Personal and sensitive data.** Producers' identity, geographical location of the holding (georeferencing), production and economic data (harvests, yields), which allow inferring asset information. Ethnic condition by territory (sensitive data under Ley 1581 de 2012) and a credit-risk profile could also be inferred if prioritization is enabled.

**Collection and storage.** Forms and records transmitted to the platform; hosting, retention, and security are not documented (Annex B).

**Actors and responsibilities.** Ministry of Agriculture: data controller and decision-maker. Technology company: developer; its role as data processor is not contractually documented. Public university: research and, proposed, independent evaluation. Agricultural federation: representation and channel with communities. Extension agents: collectors. Regulators: SIC (data), Procuraduría and Defensoría (Directive 007), Comptroller (public resources).

**Participation of affected people.** The case documents concerns expressed by peasant organizations and producer associations; it does not document a consultation process or participatory design (Annex B).

### C.1 Conceptual map of data and responsibilities

Figure 1 identifies the data subjects, the controller and the processor, the external sources, the data-and-model layer, and the potential secondary-use flow (not documented, without legal basis) to insurers, banks, and buyers.

![Figure 1. Conceptual map of data and responsibilities (AgroClima AI)](diagrams/conceptual-data-map_en.svg)

Source: own elaboration.

### C.2 Personal data flow analysis

Figure 2 represents the personal-data lifecycle in ten stages, with the Ministry's organizational boundary, external services (weather, satellites, computing), and the stages that are not documented (hosting, logs) marked in red. No flow is represented as implemented unless the case study evidences it.

![Figure 2. Personal data lifecycle flow (AgroClima AI)](diagrams/personal-data-flow_en.svg)

Source: own elaboration.

## Risk level classification (Section D)

**Method.** The AIIA v2.0 procedure (Annex 1) is applied, replicating the levels of Regulation (EU) 2024/1689 as a reference, together with the FRAIA rights clusters. In Colombia this level is not a legal classification: there is no AI law (C-212/2026); the binding obligation is Directive 007 de 2025: its Art. 13 subjects to enhanced disclosure any system that "evaluates, prioritizes, and determines the allocation or denial of benefits, subsidies, support, or services" or affects vulnerable populations; its Art. 14 requires a pre-deployment impact analysis.

**Key questions (AIIA Annex 1).** *Unacceptable risk:* no subliminal manipulation, no social scoring within the meaning of Art. 5 of the AI Act, no prohibited biometrics → ruled out. *High risk:* prioritization profiles individuals with personal data and conditions access to essential public services (subsidies, technical assistance, insurance) → yes, by both routes. The recommendation function alone is not high-risk, but it uses personal data and affects data subjects' economic decisions → transparency in any case.

**D.1 Inherent risk.** High for the whole system; very high for prioritization: national exposure, vulnerable populations, uneven data coverage, absence of verified safeguards, and potentially irreversible harm in sowing cycles and credit.

**D.2 Residual risk.** Without implemented or verified measures, the residual equals the inherent; the safeguards in Section G are *proposed*. If implemented and verified, the estimated residual of the recommendation function would drop to medium; that of prioritization would remain high without full algorithmic due process.

**D.3 Safeguards.** *Legal:* the current framework (Ley 1581 de 2012; Circular 002 de 2024; T-067/2025; Directive 007/2025; ILO Convention 169). *Technical:* not documented (bias, explainability, logs, security). *Organizational:* existing multidisciplinary team (legal, ethics, technical); responsibilities and audit are not documented.

**D.4 Treatment decisions.** Automated prioritization is avoided until mitigations are verified (R-03); data and exclusion risks are reduced with a coverage threshold and non-digital channels (R-01, R-02); due process is reduced with explanations and human review (R-07); R-10 (environmental footprint, low) is accepted, with a responsible party and monitoring. Table D-1 summarizes.

**Table D-1. Treatment decisions for significant risks**

| Risk | Treatment | Brief justification |
|---|---|---|
| R-01 Unrepresentative data | Reduce | Coverage threshold + subgroup validation + warning in the output |
| R-02 Exclusion by connectivity | Reduce | Non-digital channels, on-site extension, explicit inclusion in the design |
| R-03 Discrimination in prioritization | Avoid (defer) | High risk without algorithmic due process; reassess before enabling |
| R-04 Secondary use of data | Reduce | Contractual and legal purpose limitation; consent for each use |
| R-07 Lack of explanation/objection | Reduce | Audience-specific explanations + objection channel (Directive 007, Arts. 9–14) |
| R-10 Environmental footprint | Accept | Low risk; responsible: Ministry; monitoring: annual energy measurement |

## Expected impacts: benefits, risks, and affected rights (Section E)

Positive and negative effects on individuals, groups, the institution, and society. Twelve risks (register in the support section) and three benefits; affected rights or groups are indicated, for failure and by design.

### E.1 Technical risks

R-01 **Scarce or unrepresentative data:** in low-coverage areas the model is less reliable (acknowledged by the technical team); if the data come from technology-intensive holdings, inference generalizes poorly (affects: truthful information (Ley 1581/2012); non-discrimination (Art. 13 of the Constitution); rural, Indigenous, and Afro-Colombian communities). R-05 **Degradation:** climate change alters the training distributions; without retraining, recommendations age. R-08 **Security:** unauthorized access or poisoning of holding data; affects privacy and security.

### E.2 Ethical risks

R-02 **Digital exclusion:** without internet, phones, or technical assistance, producers are left out and technology-intensive holdings are favored (equality, Art. 13 of the Constitution; non-discrimination, Ley 1482/2011). R-03 **Discrimination in prioritization:** disparate impact on groups by effect, without explicit ethnic variables (Barocas and Selbst, 2016; Ramírez-Bustamante and Páez, n.d.); territorial stigmatization. R-06 **Tension with traditional knowledge:** erodes the producer's autonomy and peasant knowledge.

### E.3 Legal risks

R-04 **Processing without a documented legal basis:** no notice, authorization, or purpose limitation on record; reuse risk by insurers, banks, and buyers (Ley 1581/2012; Circular 002/2024; RIPD, 2019). R-07 **Due process:** a decision based on a score without explanation, human review, or objection channel violates due process (Art. 29 of the Constitution) and algorithmic transparency (T-067/2025; Directive 007/2025); a structural gap: of 409 state systems, only 6 have a complete objection channel (Condor and Pérez, 2026). R-11 **Non-compliance with Directive 007/2025:** in force since September 30, 2025; reporting from September 2026 to February 2027, results in March 2027.

### E.4 Social risks

R-12 **Loss of trust:** visible failures or undeclared uses erode trust in the institution and rural extension; unequally distributed benefits and harms reproduce territorial gaps (Ley 2294/2023).

### E.5 Environmental and sustainability risks

R-10 **Computing footprint:** retraining with satellite imagery consumes energy and water; low risk with compact models and documented consumption (AIIA v2.0, ch. 2.2); fertilization co-benefit: to be measured.

### E.6 Potential benefits

B-01 **Timely early warnings** (covered areas; evidence: alerts vs. real events; indicators: lead time, % of alerts acted on, loss avoided). B-02 **Optimized fertilization** (producers and environment; evidence: applied vs. recommended doses; indicators: kg/ha, cost/ha, yield). B-03 **Better-targeted technical assistance**, conditional on a selection independent of the quality of reported data (R-02); indicator: visits in areas without connectivity. None is measured: they are expected, not achieved.

## Transparency, explainability, and the right to dispute (Section F)

### F.1 System transparency

To be published, in plain language, with annual updating (Directive 007/2025, Art. 9): name and purpose; institutional function and role of the system; status (pilot/production/suspension); whether it uses personal data and which categories; whether a third party developed it and who; objection and information channels. For prioritization of benefits (Art. 13), additionally published: decision criteria (general variables and weightings), explanation of why automation is used, summary of the impact analysis (this report), mitigation measures, objection procedures with deadlines, and the type and origin of training data. Undeclared uses (resale or transfer of data to commercial third parties) and unvalidated uses (areas without data coverage) are prohibited.

### F.2 Explainability of results

By audience: (i) *producer and extension agent:* readable factors for each recommendation ("based on forecast rainfall, soil type, and previous crops in the area"), with an uncertainty warning if data coverage is low; (ii) *developers:* model card, subgroup metrics, sensitivity; (iii) *auditors and controllers:* logs, data snapshot, and model version to reconstruct any output; (iv) *Ministry and oversight bodies:* summary of the findings and risks of this AIIA. Exposing code or parameters is not the same as explaining (T-067/2025; Crabtree et al., 2018): the explanation must be timely, proportionate to the audience, and sufficient to intervene (Directive 007/2025, Art. 17).

### F.3 Right to dispute and human review

Producers must be able to: know that their case was processed by an AI system and request information about the processing (Ley 1581/2012; Circular 002/2024); receive the explanation of the recommendation or score; correct inaccurate data (rectification and erasure); demand human review of any prioritization decision for credit, subsidy, or assistance, by competent staff empowered to depart from the system's result (T-323/2024; Agreement PCSJA24-12243/2024: the decision belongs to the official); dispute through the channel of Directive 007/2025 (Art. 12) with public deadlines; and escalate to PQRS, the Procuraduría, and tutela (constitutional amparo) (Art. 86 of the Constitution) if a fundamental right is affected.

### F.4 Accountability and traceability

Mechanisms: decision register with model version, inputs, and result; version control of data and models; incident and objection logs with follow-up; explicit assignment of responsibility (Ministry: final responsibility; technology company: processor under contract with confidentiality and purpose limitation; university: independent audit; Defensoría/Procuraduría: oversight); annual review of the AIIA and upon significant change (Annex A, phase 5). System transparency, output explainability, and personal accountability are three distinct layers; all must exist.

## Mitigation measures and conditions of use (Section G)

Preventive, detective, and reactive controls are proposed in four groups mapped to the register. None is verified as implemented; all require a responsible party and a deadline.

**G.1 Technical (preventive/detective):** minimum data-coverage threshold per area to recommend (R-01); accuracy validation by subgroup each cycle (R-01–R-03); instance-level explanations in plain language with uncertainty warning (R-07); logs and versioning (R-07, F.4); security, access, and encryption (R-08); pre-deployment evaluation and planned retraining with drift monitoring (R-05). *Responsible:* technology company under Ministry supervision; *verification:* reports audited by the university.

**G.2 Organizational (preventive):** AI governance committee with legal, ethics, technical, and federation members (R-09); written designation of the controller and the data processor (R-09); human oversight with real override power in prioritization (R-03, R-07); training in ethics and use (R-06, R-12); incident and model-retirement procedures (R-05, R-08). *Responsible:* Ministry; *verification:* minutes, contracts, and records.

**G.3 Legal and procedural (preventive):** privacy notice and documented authorization by purpose (R-04); contractual purpose limitation, no commercial reuse without new consent (R-04, R-12); objection and rectification channel with deadlines (R-07); publication of the impact analysis and enhanced disclosure (Directive 007/2025, R-11); prior-consultation assessment with ethnic communities before expansion (E.3). *Responsible:* legal department; *verification:* review by the SIC and the Public Ministry.

**G.4 Social and participatory (preventive/reactive):** design with peasant organizations and the federation, with non-digital channels (on-site extension agent, radio, in-person points) (R-02); the producer can discard the recommendation without consequence for access to support (R-06); controlled pilot with control groups and reporting of benefits (B-01, B-02); independent evaluation by the university with published results (R-12). *Responsible:* Ministry, federation, and university; *verification:* participation minutes and pilot measurements.

**Table G-1. Mitigation measures (summary)**

| Risk | Main control | Responsible | Priority | Verification |
|---|---|---|---|---|
| R-01 | Coverage threshold + subgroup validation | Technology company / Ministry | High (condition) | University audit |
| R-02 | Non-digital channels + participatory design | Ministry / Federation | High (condition) | Minutes + access measurement |
| R-03 | Defer prioritization + human oversight | Ministry (legal department) | Critical (condition) | New AIIA |
| R-04 | Authorization + contractual purpose limitation | Ministry (legal department) | High (condition) | SIC |
| R-05 | Drift monitoring + planned retraining | Technology company | Medium | Quarterly metrics |
| R-06 | Refusal without consequence + co-design with local knowledge | Ministry / Federation | Medium | Minutes + surveys |
| R-07 | Explanations + objection channel + human review | Ministry | High (condition) | Objection register |
| R-08 | Security by design + restricted access | Technology company / Ministry | Medium | Security testing |
| R-09 | Written designations + governance committee | Ministry | High | Contracts + minutes |
| R-10 | Annual energy measurement and compact models | Ministry | Low | Annual report |
| R-11 | Publication per Directive 007/2025 | Ministry (communications) | High (condition) | Web verification |
| R-12 | Controlled pilot + independent evaluation | University | Medium | Published report |

## Final decision (Section H)

**Decision: approve only a limited pilot (option 2 of 5), with conditions; expansion and prioritization are not approved.**

The recommendation function is necessary and proportionate in areas with verified coverage, as support to producer and extension agent, with human oversight, explanations, and an objection channel. Prioritization of credit, subsidies, insurance, and assistance presents a very high inherent risk (R-03, R-07) without verified safeguards: enabling it would be disproportionate, violating due process and algorithmic transparency (Directive 007/2025).

**Conditions (responsible party and deadline for each):** (1) scope limited to areas with minimum coverage; (2) no use of the score to allocate benefits until, with a new AIIA, the mitigations of R-01, R-02, R-03, and R-07 are verified; (3) privacy notice, authorization by purpose, and reuse limitation (R-04); (4) a readable explanation of each recommendation and an uncertainty warning; (5) human review with override power before any decision affecting rights; (6) publication of the AIIA summary and the objection channel (Directive 007/2025); (7) consultation and participatory design with peasant organizations and ethnic communities (prior consultation where applicable); (8) quarterly monitoring by subgroup and annual reassessment; (9) written designation of controller and processor. Non-compliance with any of them suspends the phase (Figure 4).

## Support: risk register


**Scoring method.** A model based on probability (likelihood) × severity (an expert-based, rather than measured, scale) is used, where $P$ and $S$ represent probability and severity, respectively, on a scale of 1 to 5.

Inherent Risk:

$$R_{\mathrm{inherent}}=P\times S,\quad P,S\in\{1,2,3,4,5\}$$

Risk Classification Thresholds:

$$
C(R)=\begin{cases}
\text{Low}, & 1\leq R\leq 4\\
\text{Medium}, & 5\leq R\leq 9\\
\text{High}, & 10\leq R\leq 15\\
\text{Very high}, & 16\leq R\leq 25
\end{cases}
$$

Residual Risk:

$$R_{\mathrm{residual}}=P_r\times S_r$$

Where $P_r$ and $S_r$ represent probability and severity; the same formula is applied after accounting for verified safeguards.

When no safeguards have been verified:

$$R_{\mathrm{residual}}=R_{\mathrm{inherent}}$$

As none are verified at this time, the residual risk is noted as "equal to the inherent risk" or as an explicit conditional estimate.
This is an evaluation method specific to this report, not a formula prescribed by law. The uncertainty surrounding the scores (which are expert based, not measured) and the underlying assumptions are documented on a row by row basis.

**Nature of the scores.** P is an ordinal rating of *likelihood* (probability of occurrence in the broad sense, and not mathematical probability in [0, 1], per note 2 of the *likelihood* definition in ISO/IEC 31010:2019, which adopts NIST's terminology): therefore **no numerical conversion is applied**, and the product P × S is a semi-quantitative risk index, not a probability. The values are expert judgments grounded in the case-study evidence (the basis for each score is in the register's "Description" column and in the justifications of Section E); for example: R-02 (P=5) because the case documents that not all producers have connectivity or means to record data; R-03 (P=4, S=5) because prioritization is a planned function that profiles individuals and conditions access to essential services, with potentially irreversible harm per sowing cycle; R-05 (P=3, S=3) because the technical team itself acknowledges lower reliability in low-coverage areas. As the case provides no pilot metrics or data inventory (Annex B, gaps 1–3), the scale cannot yet be measured; condition (2) of Section H requires subgroup validation before enabling prioritization. The "conditional" residuals are not calculations over data: they are expert estimates of the risk level *if* the safeguards were implemented and verified.

**Source of the technique.** The probability × consequence matrix with ordinal scales is a standard risk-assessment technique, documented in: NIST SP 800-30 Rev. 1 (2015), Appendix I, pp. I-1 and I-2 (Table I-2, likelihood–impact combination scale; Table I-3, risk levels; the appendix states that the scales "can be used as a starting point with appropriate tailoring"), and in the multiplicative rule of §3.7 (Step 7: Risk Determination) of the original 2012 edition; and in ISO/IEC 31010:2019, §6.3.7.1 (risk measures as a combination of consequence and likelihood) and §B.10.3 (consequence/likelihood matrix, pp. 113–117, example in Figure B.17, p. 115). The ISO/IEC 31010 warnings about operations on ordinal scales justify presenting the product here as an unmeasured expert estimate, with its own documented thresholds as the assessment's criterion.

**Table R-1. Risk register (AgroClima AI; national expansion + prioritization)**

| ID | Category | Description | Affected parties | P | S | Inherent | Safeguard (proposed) | Estimated residual | Treatment | Responsible party |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | Technical | Scarce or unrepresentative historical data in low-coverage areas; unreliable recommendations | Producers in rural areas, Indigenous and Afro-Colombian | 4 | 4 | 16 Very high | Data-coverage threshold; subgroup validation; uncertainty warning | Medium (conditional) | Reduce | Technology company / Ministry |
| R-02 | Social/Ethical | Exclusion of producers without connectivity or means to record data; advantage to technology-intensive holdings | Rural, peasant, Indigenous, and Afro-Colombian communities | 5 | 4 | 20 Very high | Non-digital channels; participatory design; access metric by subgroup | Medium (conditional) | Reduce | Ministry / Federation |
| R-03 | Ethical/Legal | Disparate-impact discrimination in the prioritization of credit and subsidies; territorial stigmatization | Data subjects prioritized adversely; communities with less data | 4 | 5 | 20 Very high | Defer use; human oversight with override; public criteria; new AIIA (precedents: subsidy-targeting cases without an objection channel, T-312/2021 and Condor and Pérez, 2026) | High (not enabled) | Avoid/defer | Ministry (legal department) |
| R-04 | Legal/Privacy | Personal and sensitive data processed without documented authorization; secondary reuse by insurers, banks, and buyers | All producer data subjects | 3 | 4 | 12 High | Notice and authorization by purpose; contractual limitation; prohibition of commercial transfer | Medium (conditional) | Reduce | Ministry (legal department) |
| R-05 | Technical | Model degradation by climate change (distribution drift); outdated recommendations | Producers in climatically variable areas | 3 | 3 | 9 Medium | Drift monitoring; planned retraining; stop criteria | Low–Medium (conditional) | Reduce | Technology company |
| R-06 | Ethical | Conflicts with traditional knowledge and local practices; erosion of producer autonomy | Producers with their own practices; ethnic communities | 3 | 3 | 9 Medium | Co-design; right to refuse without consequence; conflict register | Low (conditional) | Reduce | Ministry / Federation |
| R-07 | Legal/Procedural | Allocation decisions without explanation, human review, or objection channel (due process); structural gap documented in 409 state systems (Condor and Pérez, 2026) | Data subjects subject to prioritization | 4 | 4 | 16 Very high | Audience-specific explanations; mandatory human review; objection channel (Directive 007, Arts. 9.h and 12) | Medium (conditional) | Reduce | Ministry |
| R-08 | Security | Unauthorized access, manipulation, or poisoning of holding and practice data | Data subjects; system integrity | 2 | 4 | 8 Medium | Security by design; access control; penetration testing; incident plan | Low (conditional) | Reduce | Technology company / Ministry |
| R-09 | Organizational | Diffuse responsibility in the consortium (Ministry, university, federation, company) without documented designations | Institution and data subjects (attribution of harm) | 3 | 4 | 12 High | Written designations; governance committee; processor contract | Low–Medium (conditional) | Reduce | Ministry |
| R-10 | Environmental | Energy and water consumption of computing and retraining at national scale | Society (externality); public budget | 2 | 2 | 4 Low | Compact models; annual measurement; retraining justification | Low | Accept (monitor) | Ministry |
| R-11 | Legal | Non-compliance with Directive 007/2025 (disclosure, impact analysis, channel) | State (sanction/discipline); citizen trust | 4 | 3 | 12 High | Publication of AIIA summary; disclosure portal; annual updating | Low (conditional) | Reduce | Ministry (communications) |
| R-12 | Social | Loss of institutional trust by visible failures or undeclared data uses | Producers; rural extension; legitimacy of the program | 3 | 3 | 9 Medium | Controlled pilot; published independent evaluation; risk communication | Low (conditional) | Reduce | University / Ministry |

**Reading.** The overall risk of the expansion project with prioritization is **very high** before measures; with the conditions of Section H verified, the limited-recommendation project would drop to **medium**. Risks R-03 and R-07 are decisive for the decision to defer prioritization.

## Support: methodological traceability matrix

The matrices connect each criterion of the mandatory documents with the report section, the evidence, and the identified gap.

**Table T-1. Traceability: AIIA v2.0 → report**

| Source | Criterion | Section | Evidence | Gap |
|---|---|---|---|---|
| AIIA v2.0 ch. 1.1–1.3 | Purpose, solution, and alternatives | B | Case study (declared purposes) | Real alternatives not documented |
| AIIA v2.0 ch. 1.3–1.4 | Roles, contracts, maintenance | C, D.3, G.2 | Case (consortium) | Contracts and designations absent |
| AIIA v2.0 ch. 2.1 | Fundamental rights | E, F | FRAIA; T-067/2025; Constitution Arts. 13, 15, 29 | Clusters per function not quantitatively assessed |
| AIIA v2.0 ch. 2.2 | Sustainability | E.5, G-1 (R-10) | AIIA v2.0; case | Energy consumption not measured |
| AIIA v2.0 ch. 3 | Proportionality and subsidiarity | B, H | Circular 002/2024 (four-criterion test) | Benefit metrics not measured |
| AIIA v2.0 ch. 4.1 | Bias (input/model/output) | D, E.2, G.1 | Case (acknowledgment of uneven coverage) | Data and weightings inaccessible |
| AIIA v2.0 ch. 4.2–4.3 | Accuracy and reliability | E.1, G-1 | N/A | Performance metrics do not exist |
| AIIA v2.0 ch. 4.5–4.6 | Reproducibility and explainability | F.2, F.4 | N/A | Logs and versioning not documented |
| AIIA v2.0 ch. 5.1–5.2 | Data quality and privacy | C, E.3, G.3 | Case (data sources) | Consents and retention not documented |
| AIIA v2.0 ch. 6 | Prevention, alternative procedure, security | G, H | N/A | Alternative procedure not defined |
| AIIA v2.0 ch. 7 | Accountability, transparency, archiving | F, G.2 | Directive 007/2025 | Archives and decision register absent |
| AIIA v2.0 Annex 1 | Risk levels (ref. AI Act) | D | D.4, Table D-1 | Future Colombian legal classification (PL 025/2026, PL 065/2026) |

**Table T-2. Traceability: ethical-legal toolkit → report**

| Source | Criterion | Section | Evidence | Gap |
|---|---|---|---|---|
| Toolkit, Organizational category (qs. 1–9) | Team diversity, bias audit, training, group decision process | B, G.2 | Case (legal department, ethics committee, technical team) | Composition and manuals not documented |
| Toolkit, Development category (qs. 13–39) | System task, data cleaning, representativeness, logs, in-house vs. external model, periodic review | C, E.1, G.1 | Case (declared sources and tasks) | Cleaning, representativeness, and review not documented |
| Toolkit, Ethical and Legal category (qs. 40–51) | Data origin, authorization, sensitive data, PIA, data audit, represented populations | C, E.3, G.3 | Circular 002/2024; Ley 1581/2012 | Authorization, PIA, and audit not documented |
| Toolkit, Testing category (qs. 52–56) | Pilot against a subset, discussion with a diverse audience, pre-post use, performance follow-up | E.6, G.4 | Case (pilot in operation) | Pilot results not published |

**Table T-3. Traceability: literature → report**

| Source | Principle contributed | Section | Evidence | Remaining uncertainty |
|---|---|---|---|---|
| FRAIA (2022) | Rights clusters; four-part process | E, F | Source cited in References | Severity of the impact per cluster not quantified |
| Flórez Rojas and Vargas Leal (2020) | Risks of AI implementation in the Colombian public sector (techno-fascination, shadow decisions, inconclusive evidence, unaudited automation) | B, D, G | Source cited in References | Preceding Colombian cases do not include agriculture |
| Coeckelbergh (2024) | The common good and the democratic deficit; active citizenship | Framework 1.12, H | Source cited in References | Deliberation procedure not designed |
| Mittelstadt et al. (2016) | Accountability and traceability | F.4 | Source cited in References | Attribution chain in consortia not standardized |
| Doshi et al. (2020) | XAI taxonomy; instance-level explanation | F.2 | Source cited in References | Model explanation method not chosen |
| Crabtree et al. (2018) | Explanation as a means, not an end; human intervention | F.2, F.3 | Source cited in References | N/A |
| Friedman and Nissenbaum (1996); Barocas and Selbst (2016); ProPublica (2016) | Types of bias; disparate impact; evidence of bias | D, E.2, G.1 | Sources cited in References | Fairness metric not chosen |
| RIPD (2019) | Purpose limitation; impact studies; data-subject rights | E.3, G.3 | Source cited in References | N/A |
| Bellamy (2020) | Practical accountability in AI and data protection; limited use and purpose specification | F, G | Source cited in References | N/A |
| Dignum and Dignum (2018) | Socio-technical approach: the system is more than the sum of its components | Framework 1.1 | Source cited in References | N/A |
| Calders and Verwer (2010); Chouldechova (2017); Hardt, Price, and Srebro (2016); Kleinberg, Mullainathan, and Raghavan (2017) | Model fairness metrics (statistical parity, disparate impact, equality of opportunity, calibration) and their mutual incompatibility (impossibility theorem); used to measure model discrimination once pilot data exist, not to score risks | Framework 1.6, T-1 (gap "fairness metric not chosen") | Sources cited in References | Metric to be adopted with pilot validation (Annex B, gaps 1–3) |
| INAI (2020) | Privacy impact assessment methodology for high-risk processing | G.3, Annex B | Source cited in References | Mexican standard; adaptation to Colombia belongs to the SIC |
| Amnesty International (2021) | Precedent of proxy-factor discrimination (nationality) and lack of contestability; Dutch childcare benefits scandal | D, E.2, G.4 | Report cited in References (tens of thousands of families; fall of the cabinet in 2021) | No equivalent quantification in Colombia |
| Condor and Pérez (2026) | Empirical gap in contestability: of 409 state SDAs, only 6 with a complete objection channel; 0 of 154 high-risk publish an impact analysis | E.3, F.3, R-07, R-11 | Study cited in References (applied to Directive 007/2025) | Short compliance window (6 months at measurement) |
| Ramírez-Bustamante and Páez (n.d.) | Systemic disparate-impact regime (U.S.) and legal gaps on algorithmic discrimination in Colombia | E.2, G.3 | Source cited in References | No general regime proposed as law for Colombia |
| T-323/2024; PCSJA24-12243/2024; T-067/2025; C-212/2026 | Human oversight (the decision belongs to the official); algorithmic transparency; absence of a comprehensive AI law in Colombia | Framework 1.9, 1.14, D, F.3 | Official texts verified | Interpretations pending confirmation by legal counsel |
| CONPES 4144/2025; Directive 007/2025; Circular 002/2024 | Applicable Colombian legal framework | D, F, G, H | Official texts verified | PL 025/2026 and PL 065/2026 in progress |
| NIST SP 800-30 Rev. 1 (2015); ISO/IEC 31010 (2019) | Probability × consequence matrix technique with ordinal scales; documented limitations of the product | Risk register (scoring method) | Standard texts verified on 2026-11-26 (App. I, pp. I-1–I-2; §6.3.7.1, B.10.3) | The threshold bands are the report's own criterion (NIST-permitted "tailoring") |

## References

The cited documents without URL or DOI (project reference material: methodology, literature, and toolkit) are available in the study's documentation repository (`literature/` and `context_literature/` folders). Legal instruments and references retain their official Spanish names; annotations and access dates are given in English.

Amnesty International. (2021). *Xenophobic machines: Discrimination through unregulated use of algorithms in the Dutch childcare benefits scandal* [report].

Barocas, S., and Selbst, A. D. (2016). Big data's disparate impact. *California Law Review, 104*(3), 671–736.

Bellamy, B. (2020, February). *Artificial intelligence and data protection: Delivering sustainable AI accountability in practice — Second report: Hard issues and practical solutions*. Centre for Information Policy Leadership.

Calders, T., and Verwer, S. (2010). Three naive Bayes approaches for discrimination-free classification. *Data Mining and Knowledge Discovery, 21*, 277–292.

Cámara de Representantes de Colombia. (2026, July 21). *Proyecto de Ley 025 de 2026 Cámara: por medio de la cual se regula la inteligencia artificial en Colombia para garantizar su desarrollo ético y responsable y se dictan otras disposiciones* [in progress, in committee]. https://www.camara.gov.co/inteligencia-artificial-2/ (accessed November 20, 2026).

Chouldechova, A. (2017). Fair prediction with disparate impact: A study of bias in recidivism prediction instruments. *Big Data, 5*(2), 153–163.

Congreso de Colombia. (1991). *Ley 21 de 1991, por la cual se ratifica el Convenio 169 de la OIT sobre pueblos indígenas y tribales en países independientes*. (accessed November 20, 2026).

Congreso de Colombia. (1993). *Ley 70 de 1993, para el beneficio de las comunidades negras*. (accessed November 20, 2026).

Congreso de Colombia. (2008). *Ley 1266 de 2008, ley estatutaria del derecho a la privacidad*. (accessed November 20, 2026).

Congreso de Colombia. (2011, November 30). *Ley 1482 de 2011, por medio de la cual se modifica el Código Penal, se establecen otras disposiciones [protección contra actos de racismo y discriminación] y se dictan otras disposiciones*. (accessed November 20, 2026).

Congreso de Colombia. (2012, January 8). *Ley 1581 de 2012, por la cual se establecen las normas básicas para la protección de las personas por el tratamiento de sus datos personales y se dictan otras disposiciones*. Official Gazette 47.980. (accessed November 20, 2026).

Congreso de Colombia. (2014, March 6). *Ley 1712 de 2014, por medio de la cual se crea la ley de transparencia y del derecho de acceso a la información pública nacional*. Official Gazette 48.582. (accessed November 20, 2026).

Congreso de Colombia. (2023). *Ley 2294 de 2023, por la cual se expide el Plan Nacional de Desarrollo 2022–2026 "Colombia, potencia mundial de la vida"*. (accessed November 20, 2026).

Consejo Nacional de Política Económica y Social [CONPES]. (2025, February 14). *Documento CONPES 4144: Política Nacional de Inteligencia Artificial*. Departamento Nacional de Planeación, MinTIC, MinCiencias, DAPRE, and participating entities. https://colaboracion.dnp.gov.co/CDT/Conpes/Econ%C3%B3micos/4144.pdf (accessed November 20, 2026).

Consejo Superior de la Judicatura. (2024, December 16). *Acuerdo PCSJA24-12243, por el cual se adoptan lineamientos para el uso y aprovechamiento respetuoso, responsable, seguro y ético de la inteligencia artificial en la Rama Judicial*. https://actosadministrativos.ramajudicial.gov.co/Home/DetalleActoAdministrativo/19280 (accessed November 20, 2026).

Corte Constitucional de Colombia. (2024). *Sentencia T-323 de 2024* [guiding criteria for the use of AI in the judiciary]. https://www.corteconstitucional.gov.co/Relatoria/2024/T-323-24 (accessed November 20, 2026).

Corte Constitucional de Colombia. (2025, February 26). *Sentencia T-067 de 2025* (case T-8.202.533) [right of access to public information and algorithmic transparency]. https://www.corteconstitucional.gov.co/relatoria/2025/t-067-25.htm (accessed November 20, 2026).

Corte Constitucional de Colombia. (2026, July 15). *Sentencia C-212 de 2026* (case D-17052) [personal falsity aggravated by AI; absence of a comprehensive AI regulation in Colombia]. https://www.corteconstitucional.gov.co/relatoria/2026/c-212-26.htm (accessed November 20, 2026).

Coeckelbergh, M. (2024). Artificial intelligence, the common good, and the democratic deficit in AI governance. *AI & Ethics*. https://doi.org/10.1007/s43681-024-00492-9

Condor, E., and Pérez, F. (2026, June). *Contestabilidad algorítmica en el Estado colombiano: un canal de objeción asistido por IA* [research paper, Global South AI Safety Hackathon]. (accessed November 20, 2026).

Crabtree, A., Urquhart, L., and Chen, J. (2018). *Right to an explanation considered harmful: What machine learning can't tell you about healthcare* [technical report, arXiv:1711.01134].

Defensoría del Pueblo, and Procuraduría General de la Nación. (2025, September 30). *Directiva Conjunta No. 007: Estándares sobre transparencia algorítmica para los sistemas algorítmicos utilizados por el Estado*. https://www.procuraduria.gov.co/Documents/2025/Septiembre/DirectivaConjunta007.pdf (accessed November 20, 2026).

Dignum, F., and Dignum, V. (2018). *How to center AI on humans* [document].

Doshi, V., Guttman, M., and Xue, H. (2020). Explainable artificial intelligence (XAI): Concepts, taxonomies, opportunities and challenges toward responsible AI. *Information Fusion, 51*, 62–99. https://doi.org/10.1016/j.inffus.2018.12.008

Flórez Rojas, M. L., and Vargas Leal, J. (2020). El impacto de herramientas de inteligencia artificial: un análisis en el sector público en Colombia. In C. Aguerre (Ed.), *Inteligencia artificial en América Latina y el Caribe: ética, gobernanza y políticas*. CETyS, Universidad de San Andrés.

Flórez Rojas, M. L. (n.d.). *Registro de preguntas Toolkit Ético-Legal completo [XLSX spreadsheet, beta version]*. Universidad de los Andes (Fondo para Profesores project). Retrieved November 20, 2026.

Floridi, L., Cowls, J., Beltrametti, M., Chatila, R., Chazerand, P., Dignum, V., Luetge, C., Madelin, R., Pagallo, U., Rossi, F., Scheutz, M., and Vayena, E. (2018). Ai4People — An ethical framework for a good AI society: Opportunities, risks, principles, and recommendations. *Minds and Machines, 28*(4), 689–707. https://doi.org/10.1007/s11023-018-9421-x

Friedman, B., and Nissenbaum, H. (1996). Bias in computer systems. *ACM Transactions on Information Systems, 14*(3), 333–363.

Gobierno Nacional de Colombia. (2013, July 22). *Decreto 1377 de 2013, por el cual se reglamenta parcialmente la Ley 1581 de 2012*. (accessed November 20, 2026).

Hardt, M., Price, E., and Srebro, N. (2016). Equality of opportunity in supervised learning. *Advances in Neural Information Processing Systems, 29*.

Instituto Nacional de Transparencia, Acceso a la Información y Protección de Datos Personales [INAI, México]. (2020, December). *Guía para la elaboración de evaluaciones de impacto en privacidad*.

ISO/IEC. (2019). *ISO/IEC 31010:2019 Risk management — Risk assessment techniques*. https://www.iso.org/standard/72140.html (accessed November 26, 2026).

ISO/IEC. (2023). *ISO/IEC 42001:2023 Artificial intelligence — Management systems*. https://www.iso.org/standard/42001 (accessed November 20, 2026).

Kaptein, M., and Wempe, J. (2021). Three general theories of ethics and the integrative role of integrity theory. *Philosophy & Technology, 34*, 295–315.

Kleinberg, J., Mullainathan, S., and Raghavan, M. (2017). Inherent trade-offs in the fair determination of risk scores. *Proceedings of the 8th Innovations in Theoretical Computer Science Conference (ITCS)*, Article 43, 1–23. https://doi.org/10.4230/LIPIcs.ITCS.2017.43

Larson, J., Mattu, S., Kirchner, L., and Namee, L. (2016, May 23). *Machine bias: There's software used across the U.S. to predict who will later bump into the criminal justice system. It's biased against Blacks*. ProPublica. https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing

Ministerio de Asuntos del Interior y del Reino [Países Bajos]. (2022, March). *Impact assessment: Fundamental rights and algorithms (FRAIA)*.

Ministerio de Infraestructura y de la Administración del Agua [Países Bajos]. (2024, December). *AI Impact Assessment: The tool for a responsible AI project* (Version 2.0).

Mittelstadt, B. D., Allo, P., Taddeo, M., Wachter, S., and Floridi, L. (2016). The ethics of algorithms: Mapping the debate. *Big Data & Society, 3*(2), 1–21. https://doi.org/10.1177/2053951716669972

NIST. (2015). *NIST Special Publication 800-30 Revision 1: Guide for Conducting Risk Assessments*. https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-30r1.pdf (accessed November 26, 2026).

NIST. (2023). *AI Risk Management Framework (AI RMF 1.0)*. https://www.nist.gov/itl/ai-risk-management-framework (accessed November 20, 2026).

OECD. (2019). *OECD Recommendation on Artificial Intelligence*. https://oecd.ai/en/ai-principles (accessed November 20, 2026).

Parlamento Europeo, and Consejo de la Unión Europea. (2024). *Regulation (EU) 2024/1689 (Artificial Intelligence Act)*. Official Journal of the European Union. https://eur-lex.europa.eu/eli/reg/2024/1689 [analytical reference; not applicable in Colombia].

Ramírez-Bustamante, N., and Páez, A. (n.d.). *Análisis jurídico de la discriminación algorítmica en los procesos de selección laboral* [manuscript]. Universidad de los Andes.

Red Iberoamericana de Protección de Datos [RIPD]. (2019, June 21). *Recomendaciones generales para el tratamiento de datos en la inteligencia artificial*.

Senado de la República de Colombia. (2026, July 22). *Proyecto de Ley 065 de 2026 Senado: por medio de la cual se regula integralmente la inteligencia artificial y se dictan otras disposiciones* [in progress]. https://leyes.senado.gov.co/ (accessed November 20, 2026).

Superintendencia de Industria y Comercio [SIC]. (2024, August 21). *Circular Externa No. 002: Lineamientos sobre el tratamiento de datos personales en sistemas de inteligencia artificial*. Official Gazette 52.856 (August 22, 2024). https://sedeelectronica.sic.gov.co/sites/default/files/normativa/Circular%20Externa%20No.%20002%20del%2021%20de%20agosto%20de%202024.pdf (accessed November 20, 2026).

Turner Lee, N., Resnick, P., and Barton, G. (2020). *Algorithmic bias detection and mitigation: Best practices and policies to reduce consumer harms*. Brookings Institution, Center for Technology Innovation.

UNESCO. (2021). *Recommendation on the Ethics of Artificial Intelligence*. https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence (accessed November 20, 2026).

## Annex A. Assessment methodology and AIIA cycle

This assessment follows the structure of AIIA v2.0 (Part A: purpose and necessity, impact, and use assessment; Part B: technical robustness, data governance, risk management, and accountability) and of the FRAIA (four steps: why, which input, which process, how), and operates as a living artifact: it must be reassessed upon a change of model, data, purpose, affected population, or legal framework, and upon a serious incident. Figure 3 summarizes risk treatment and Figure 4 the proposed governance cycle.

![Figure 3. Risk treatment map (AgroClima AI)](diagrams/risk-treatment-map_en.svg)

Source: own elaboration.

![Figure 4. Assessment, conditions, and reassessment cycle (AgroClima AI)](diagrams/aiaa-lifecycle_en.svg)

Source: own elaboration.

**Evidence classification.** Every relevant finding of this report is classified as: (i) verified evidence (documented in the case study or in a cited primary source); (ii) reasonable inference (derived from the evidence, with the chain of reasoning exposed); (iii) assumption (presumed due to a documentary gap, flagged as such); (iv) unknown (not currently establishable, listed in Annex B); (v) recommendation (proposed action, not implemented). The absence of documented risk is not interpreted as the absence of risk.

## Annex B. Evidence gaps and their impact

| # | Gap | Why it matters | Evidence to be obtained |
|---|---|---|---|
| 1 | Model architecture and algorithm type | Defines explainability, reproducibility, and computational footprint (E.1, F.2) | Provider technical documentation; model card |
| 2 | Training data (origin, size, balance) | Representativeness and bias (R-01, R-02, R-03) | Dataset inventory with coverage metrics by area and group |
| 3 | Validation metrics and pilot results | The claimed benefit is not measured (E.6) | Subgroup and control-group validation report |
| 4 | Consents / privacy notice | Legal basis of the processing (R-04; Circular 002/2024) | Notice, authorization register, privacy impact assessment |
| 5 | Contract with the technology company (processor) | Attribution and purpose limitation (R-04, R-09) | Processor contract with data and audit clauses |
| 6 | Computing infrastructure and data retention | Security and life cycle (R-08) | Hosting architecture, retention and erasure policies |
| 7 | Implemented security controls | Breach risk (R-08) | Security testing report and incident plan |
| 8 | Decision logs and versioning | Traceability and objections (F.4, R-07) | Decision register with data snapshot and model version |
| 9 | Consultation / participation process with communities | Rights of ethnic and peasant communities (R-02, R-06; ILO Convention 169) | Consultation minutes, participatory design, non-digital channels |
| 10 | Governance roles definition (controller, supervisor, auditor) | Accountability (R-09) | Written designations and committee minutes |
| 11 | Credit and subsidy prioritization criteria | Due process and transparency (R-03, R-07, R-11) | Public criteria, decision rules, objection procedure |
| 12 | Environmental footprint measurement | Risk R-10 and sustainability (E.5) | Measurement of energy and water of the computing cycle |
