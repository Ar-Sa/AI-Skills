---
name: gdpr-data-mapper
description: Draft a GDPR data map, Record of Processing Activities, lawful-basis questions, retention review, and data-subject-rights readiness notes from supplied evidence. Use for privacy mapping and Article 30 preparation; require current jurisdiction-specific sources and DPO or counsel review. Not legal advice or compliance certification.
license: MIT
---

# GDPR Data Mapper

## Overview

Produce a clear, auditable map of personal-data processing and the core GDPR artifacts that depend on it. Output is a structured draft to be reviewed by a DPO or counsel — **this skill does not give legal advice**.

Keywords: GDPR, data mapping, RoPA, Article 30, record of processing, lawful basis, consent, legitimate interest, retention schedule, data subject rights, DSAR, data minimization, special category data, processor, controller, cross-border transfer, DPIA.

## Workflow

0. **Confirm scope and record-keeping applicability.** Identify controller/processor role, relevant GDPR applicability, jurisdiction, and date. Before presenting a RoPA as required or complete, check current Article 30 requirements and exemptions, including Article 30(5) and its conditions; record the determination as a question for the controller/DPO or counsel where uncertain.
1. **Inventory processing activities.** List each distinct purpose for which personal data is used (e.g. "account management", "marketing emails", "fraud detection"). One activity per purpose.
2. **For each activity, capture the RoPA fields** (see `templates/ropa-template.md`): controller/processor role, purpose, data categories, data subjects, recipients, retention, transfers, and security measures.
3. **Classify the data.** Flag **special category** data (health, biometrics, religion, etc., Art. 9) and children's data — these need stronger justification. Apply data minimization: challenge every field ("why do we hold this?").
4. **Assess the lawful basis** for each purpose using `references/lawful-basis-guide.md` and current official sources. GDPR Article 6 says processing must meet at least one basis; document the actual basis relied on and reasoning. Split distinct purposes. Do not infer that only one basis could ever apply, and do not choose a basis to avoid data-subject rights. For special-category data, separately assess Article 9 conditions. For legitimate interests, flag the need for a documented balancing assessment.
5. **Review retention.** Record the period or criteria, trigger, and supporting law/policy per category (see `references/retention-and-rights.md`). Mark unknowns for review; do not invent a duration or assume that an exception applies.
6. **Map data-subject rights readiness.** For each activity, note how access, erasure, rectification, portability, restriction, and objection would be fulfilled — and any blockers (e.g. data in backups, third parties).
7. **Flag transfers and DPIA questions.** Record destinations and safeguards only when evidenced; flag international transfers for review under current Chapter V rules, including the applicable mechanism and any required assessment. Treat Article 35 triggers and the competent supervisory authority's current lists as a screening step, not a definitive DPIA conclusion.
8. **Summarize risks and gaps** — missing basis, over-retention, undocumented processors, no DSAR path.

## Decision Aids

| Question | Where |
| --- | --- |
| Which lawful basis applies? | `references/lawful-basis-guide.md` |
| How long can we keep this? | `references/retention-and-rights.md` |
| What goes in the record? | `templates/ropa-template.md` |
| Does this need a DPIA? | Check GDPR Article 35, applicable supervisory-authority lists, and current guidance; escalate uncertain or high-risk processing |

## Drafting and review limits

Use the RoPA template as a question set. Mark unknowns as `Not provided` and legal conclusions as `Needs DPO/counsel review`; do not fill them with generic assumptions. Example retention periods, transfer safeguards, lawful bases, and vendor roles must come from current evidence for the specific organization and jurisdiction.

## Best Practices

- **One purpose = one activity.** Don't lump unrelated processing together.
- **Minimize first.** The cheapest compliance is data you never collected.
- **Document the basis actually relied on** for each purpose. Reassess transparently if purposes or circumstances change; never invent a retrospective basis to defeat a rights request.
- **Document evidence-based retention criteria and triggers**; cite applicable law or policy and flag unknowns rather than inventing a period.
- **Treat backups and third parties** explicitly in rights fulfillment.
- **Keep the RoPA living** — update it when a new tool or purpose appears.

## Common Pitfalls

- Using **consent** when you can't truly offer a free choice (use another basis).
- Treating **legitimate interest** as a catch-all without a balancing test.
- Forgetting **processors** (analytics, email, CRM) in the recipients list.
- No documented retention basis, review date, or deletion trigger.
- Missing **special category** flags, which demand an Art. 9 condition on top of the Art. 6 basis.
- No documented path for **erasure/portability**, discovered only when a DSAR arrives.

## Current-law source check

For Article 30 scope and required record fields, check the current [GDPR Article 30 text on EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/), including its scope and Article 30(5) exemption conditions. Do not imply this template is required for, or complete for, every organization.

Before producing a legal assessment, identify the relevant country/EEA jurisdiction, controller/processor role, processing date, and applicable sector rules. Consult current primary legislation and the competent supervisory authority's guidance; record source URL and access date. Useful starting points (verify for changes and local/national provisions): [GDPR text on EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/), [EDPB legal-basis overview](https://www.edpb.europa.eu/topics/key-gdpr-concepts/legal-basis_en), [EDPB lawful-processing guide](https://www.edpb.europa.eu/sme/be-compliant/process-personal-data-lawfully_en).

> This is a drafting aid, not legal advice or a compliance certification. Have the DPO or qualified counsel review the output.
