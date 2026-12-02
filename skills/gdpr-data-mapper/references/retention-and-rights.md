# Retention & Data Subject Rights

## Retention

For each category, document the applicable retention rule, criteria, trigger, and source. Do not invent a period; some records may have statutory retention or narrowly defined archival/research purposes that require specialist review.

| Pattern | Example |
| --- | --- |
| Event + duration | "Until account closure + 30 days" |
| Verified legal requirement | Cite the applicable law and jurisdiction; do not assume a duration from this example |
| Rolling window | "Server logs: 90 days, then purged" |
| Until withdrawal | "Marketing data: until unsubscribe" |

Checklist:
- [ ] Period defined per category (not per system)
- [ ] Concrete deletion trigger
- [ ] Backups covered (deletion or documented exception with end date)
- [ ] Automated deletion job where possible

## Data Subject Rights (Chapter 3)

This is a screening list, not an unconditional statement that every right applies to every record. Check each right's statutory conditions, exceptions, and current jurisdiction-specific guidance before advising on an actual request.

For each activity, document how you'd fulfill each right and any blockers.

| Right | Article | What you must be able to do |
| --- | --- | --- |
| Information | 13–14 | Tell people what you collect and why (privacy notice) |
| Access (DSAR) | 15 | Respond without undue delay and generally within one month; Article 12 permits a qualified extension of up to two further months for complexity/number of requests, with notice and reasons |
| Rectification | 16 | Correct inaccurate data |
| Erasure ("right to be forgotten") | 17 | Delete when basis ends, consent withdrawn, etc. (with exceptions) |
| Restriction | 18 | Pause processing while a dispute is resolved |
| Portability | 20 | Where Article 20 conditions apply (including basis and automated-processing requirements), provide eligible data in a commonly used, machine-readable format |
| Objection | 21 | Apply the qualified objection right; direct-marketing objections have specific treatment under Article 21 |
| Automated decisions | 22 | Check Article 22 scope and exceptions for solely automated decisions with legal or similarly significant effects; do not state an unconditional human-review entitlement |

## DSAR readiness questions
- Can you locate **all** copies of a person's data (incl. analytics, CRM, backups, third parties)?
- Can you meet the applicable response period and any valid extension/notice requirements?
- Can you erase it without breaking referential integrity or legal-retention duties?

If the answer to any is "no", that's a gap to record.


Check the current [GDPR Articles 12–22 on EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) and applicable supervisory-authority guidance. Rights and deadlines have conditions and exceptions; obtain counsel/DPO review for an actual request.
