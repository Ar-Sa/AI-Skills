# Customer Research — Interviews & Surveys (Primary Research)

This reference covers authorized primary research with participants. Public-source review is described in `source-guides.md`; direct interviews and surveys require clear disclosure, consent, and appropriate handling of sensitive responses.

Three primary-research pillars, best used together:
1. **Video calls** — deep, unstructured, follow-the-thread (this file)
2. **Surveys** — broad, quantified, benchmarkable (this file)
3. **Online sleuthing** — Sales Safari and watering-hole mining (see `references/source-guides.md`)

---

## Transparent, neutral interviews

Disclose who is conducting the research, its purpose, how notes or recordings will be used, and that participation is optional. Use a conversational tone and neutral questions; do not pitch or defend the product. Do not promise anonymity or confidentiality unless the process provides it.

**Prove assumptions wrong, not right.** Ask questions that could return an answer you do not expect. Compare participants’ accounts with observed behavior and other evidence rather than treating a single interview as a universal conclusion.

## Sales Safari (Amy Hoy)

Amy Hoy's **Sales Safari**: go where your audience already congregates and observe them in the wild, without interrupting. It's structured online sleuthing — read threads, reviews, comments, and forum posts to mine four things:

| Mine for | What you're capturing |
|----------|-----------------------|
| **Pains** | The problems, frustrations, and workarounds they describe unprompted |
| **Jargon** | The exact words, phrases, and shorthand they use — copy gold |
| **Recommendations** | What they tell each other to buy, try, or avoid |
| **Worldview** | Their beliefs, biases, and how they see themselves and the problem |

Safari is passive (you observe) where interviews are active (you ask). Run it first: it tells you what to ask about, and in whose words. For per-platform search operators and extraction tips, see `references/source-guides.md`.

---

## Customer Interviews (Video Calls)

### Recruit your best customers

Don't interview whoever answers first. Interview the customers you want *more of*. Segment your CRM and prioritize by:

- **High deal size** — the accounts worth the most
- **Short sales cycle** — they "got it" fast; their language converts fast
- **Low churn / high retention** — they got real, lasting value

Recruitment options (choose a lawful, consent-based method that fits the study):
1. If authorized, use approved customer records to identify a balanced shortlist
2. **Ask sales and CS for referrals** — they know who loves the product and who articulates why
3. Optionally ask whether the participant is willing to suggest another person; do not collect contact information or contact referrals without permission.

### Incentives and sample plans

Compensation is optional and depends on participant burden, local rules, budget, and study design. Do not promise, purchase, or distribute incentives without user authorization. State eligibility, amount, timing, and any tax or platform constraints transparently. Choose sample size based on the decision, method, population diversity, and available resources; no fixed interview count guarantees saturation or representativeness.

### Outreach email template

Keep it clear, specific, and low-commitment. State that this is optional research.

```
Subject: Invitation to share feedback (optional)

Hi [First name],

I'm [name] from [company]. We are conducting optional research about [purpose]
and would value your experience with [product area]. The conversation would
last about [duration]. We will [explain note/recording and data handling].
[State any approved compensation and conditions, or omit this sentence.]

Are you free [day] or [day] this week? Here's my calendar: [link]

Thanks either way,
[Name]
```

Notes:
- Be clear that this is research, not sales, and that participation is optional.
- Use one clear ask, realistic duration, accessible scheduling, and an honest data-use statement.
- Obtain required consent before recording or retaining identifiable notes.

---

## Keep Asking Why (5-Why Laddering)

The first answer is never the real answer. **Keep Asking Why** — ladder each response down 3-5 levels until you hit the root motivation, the business outcome, or the emotional driver. Surface answers are features; the bottom of the ladder is why they pay and why they stay.

**Worked example** — laddering a churn signal to NRR:

- **Q: Why did you downgrade your plan last quarter?**
  - "We weren't using the advanced reports."
- **Why weren't you using them?**
  - "Nobody on the team knew how to build one."
- **Why didn't anyone learn?**
  - "The person who set us up left, and onboarding never got re-run for the new hires."
- **Why did that matter enough to downgrade?**
  - "Without the reports, my boss couldn't see the ROI, so at renewal it looked like an easy cost to cut."
- **Why is that the real risk?**
  - "If leadership can't see value, we churn — and if we *had* seen it, we'd probably have added seats, not cut them."

The answer suggests an onboarding hypothesis worth checking against other customers and product evidence. Do not infer causation or business impact from one illustrative interview.

**Pain points vs. passion points.** Ladder for both. Pain points are what's broken and what they'll pay to escape. Passion points are what they love, brag about, and would be "very disappointed" to lose. Passion points drive retention and referrals; pains drive acquisition. Capture both in their words.

---

## Surveys

### Product attachment survey (Sean Ellis / Superhuman)

The single most useful survey question, from Sean Ellis and popularized by Superhuman's Rahul Vohra:

> **"How would you feel if you could no longer use [product]?"**
> - Very disappointed
> - Somewhat disappointed
> - Not disappointed
> - N/A — I no longer use it

Treat response distributions as descriptive evidence for the people who answered. The often-cited 40% threshold is a heuristic from a particular context, not a validated universal PMF test, forecast, or stopping rule. Report who was surveyed, response rate, segment and usage criteria, uncertainty, and corroborating behavior. Do not claim PMF from this question alone.

Run it as a recurring pulse, not once. Follow the core question with:
- *"What type of person do you think would most benefit from [product]?"* (sharpens ICP)
- *"What is the main benefit you receive from [product]?"* (your positioning, in their words)
- *"How can we improve [product] for you?"* (roadmap fuel from fence-sitters)

Segment every answer by the "very disappointed" cohort vs. the rest — that cohort is your true market.

### Survey design guardrails

- Keep it short — every extra question drops completion.
- Prefer open-ended for language mining; multiple-choice answers are artifacts of the options you gave.
- Don't lead. A question that telegraphs the answer you want returns the answer you want, not the truth.
- If an incentive is approved, disclose eligibility and delivery conditions; account for how it may affect who responds.

---

## Case Anchors

- **Airbnb (host photography)**: research revealed listings failed because the *photos* were bad, not the pricing or copy. Airbnb sent photographers to shoot host homes — a fix nobody would have guessed without talking to the market. Research points at problems you can't see from inside.
- **Dropbox (confirmation bias)**: assumed sync speed mattered most; disconfirming research showed reliability/safety of files mattered more. Prove yourself wrong.
- **PMF survey**: a self-reported attachment question can help identify hypotheses; it does not establish retention, willingness to pay, or product-market fit by itself.

---

## Where This Fits

- **Analyze what you gather** with the Mode 1 extraction framework in `SKILL.md` (jobs to be done, pains, triggers, outcomes, language, alternatives) and the confidence guardrails.
- **Mine public sources** (the passive Safari half) via `references/source-guides.md`.
- Interview and survey responses are direct evidence from participants, but may still be biased by recruitment, question wording, recall, and nonresponse. Compare them with behavioral and public evidence where appropriate.
