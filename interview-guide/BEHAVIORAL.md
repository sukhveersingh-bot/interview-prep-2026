# Behavioral Interview Guide (Pass 2)

> SDE + AI Engineer tracks — 2025–2026 market calibration.
> Model answers are ~60–90 seconds spoken (~150 words). Sound human: contractions, real numbers, one honest imperfection per story.

---

## Table of Contents

### [How to Use](#how-to-use)

### [SECTION 1 — The 25 Questions That Cover 95% of Behavioral Rounds](#section-1--the-25-questions-that-cover-95-of-behavioral-rounds)
- [1a. Conflict & Disagreement (4)](#1a-conflict--disagreement-4)
- [1b. Failure & Mistakes (4)](#1b-failure--mistakes-4)
- [1c. Leadership & Ownership (4)](#1c-leadership--ownership-4)
- [1d. Ambiguity & Prioritization (3)](#1d-ambiguity--prioritization-3)
- [1e. Delivery Under Pressure (4)](#1e-delivery-under-pressure-4)
- [1f. Growth & Feedback (3)](#1f-growth--feedback-3)
- [1g. Cross-Team Collaboration (3)](#1g-cross-team-collaboration-3)

### [SECTION 2 — Company-Calibrated Prep](#section-2--company-calibrated-prep)
- [Amazon — 16 Leadership Principles](#amazon--16-leadership-principles)
- [Google — GCA & Googleyness](#google--gca--googleyness)
- [Meta — Signal-Based Loops](#meta--signal-based-loops)
- [AI-First Startups (OpenAI / Anthropic Style)](#ai-first-startups-openai--anthropic-style)

### [SECTION 3 — Your Story Bank Worksheet](#section-3--your-story-bank-worksheet)

### [SECTION 4 — Process & Logistics (2026 Market)](#section-4--process--logistics-2026-market)

---

## How to Use

1. **Start with Section 1** — Read each question's "why interviewers ask" line so you know what signal you're selling, not just what happened.
2. **Build your bank in Section 3 first** — Fill in 8 real stories before memorizing templates. One strong story should answer 4–6 different questions.
3. **Practice aloud, timed** — Each worked example is ~150 words (~90 seconds). Record yourself; cut filler and jargon.
4. **Calibrate to the company** — Section 2 tells you which stories to lead with. Amazon wants LP tags explicit; Google wants structured thinking; Meta wants velocity with judgment; AI startups want mission + safety awareness.
5. **Use Section 4 for logistics** — Loop structure, OA format, take-home rubric, and negotiation scripts are where candidates lose offers they already earned.

**Golden rules for 2026 behavioral rounds:**
- Lead with outcome, then rewind to context — interviewers tune out long setups.
- Name your role explicitly ("I owned…" vs "we decided…").
- Include one imperfection you learned from — perfection reads as rehearsed fiction.
- Quantify: latency, revenue, users, error rates, timeline slippage.
- End with what you'd do differently, not a humble-brag.

---

## SECTION 1 — The 25 Questions That Cover 95% of Behavioral Rounds

---

### 1a. Conflict & Disagreement (4)

---

#### Q1. Tell me about a time you disagreed with a teammate or manager about a technical decision.

**Why interviewers ask:** They want evidence you can push back with data, stay respectful, and commit once a decision is made — not that you're agreeable or permanently argumentative.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | One sentence: team, stakes, what was at risk | Don't spend 60 seconds on company history |
| **T** | Your specific responsibility in the disagreement | Don't make it about personality ("he was difficult") |
| **A** | Your alternative + evidence; how you listened; escalation path if any | Don't say "I was right and they were wrong" without showing you heard them |
| **R** | Decision outcome + relationship intact + metric moved | Don't leave the conflict unresolved or claim you "won" |

**Worked example (~150 words):**

At my last role, our platform team wanted to migrate 40 microservices to a new service mesh before Q4. I owned the inference API stack — about 12K RPS at peak — and I pushed back because our p99 latency was already 180ms and the mesh added an estimated 8–12ms per hop.

I pulled a week of staging benchmarks and showed that three of our hottest paths would miss SLA. My manager wanted the migration for compliance reasons, which I respected. I proposed a phased rollout: non-latency-sensitive services first, inference last, with a feature flag to bypass the mesh on critical paths.

We didn't agree fully in the room — I actually wanted to defer entirely — but after the data review, leadership approved the phased plan. We hit compliance on 85% of services by year-end without a latency regression. I should've brought the staging numbers to the *first* meeting instead of the third; that delay cost us two weeks of debate.

---

#### Q2. Describe a situation where you had to work with someone difficult. How did you handle it?

**Why interviewers ask:** Collaboration under friction predicts how you'll behave in code review, incident channels, and cross-functional meetings — especially in hybrid/async teams.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Project with a specific friction point (communication style, standards, timezone) | Never name-call or diagnose the person |
| **T** | What you needed from them to ship | Don't make yourself the victim |
| **A** | Concrete adaptation: 1:1 sync, written RFCs, shared doc, mediator | Don't say "I just avoided them" |
| **R** | Deliverable shipped + working relationship improved | Don't claim you "fixed" them |

**Worked example (~150 words):**

I was paired with a senior infra engineer — call him Raj — on a Kubernetes migration. Raj was brilliant but responded to Slack messages every 2–3 days, which blocked my Terraform PRs. We had six weeks to cut cloud spend by 20%, and I was getting anxious.

Instead of escalating immediately, I asked for a 30-minute weekly sync and moved all decisions to a shared RFC doc with explicit "approve by EOD Friday" checkboxes. I also shifted my PRs to smaller chunks — 200 lines max — so review was less overwhelming.

Raj later told me he was juggling an on-call rotation I didn't know about. We finished the migration in five weeks and saved 23% on compute — slightly above target. The relationship got better, though I'll admit my first week I sent a passive-aggressive message in the team channel; I apologized in our 1:1 and that taught me to assume context I don't have.

---

#### Q3. Tell me about a time you received harsh or critical feedback. How did you respond?

**Why interviewers ask:** Resilience and coachability — can you separate ego from improvement, especially after a failed launch or bad review?

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Who gave feedback, in what forum | Don't pick feedback that makes you look blameless |
| **T** | What behavior they were calling out | Don't dismiss the feedback as "wrong" |
| **A** | What you changed — specific, within 30 days | Don't say "I reflected on it" with no action |
| **R** | Measurable improvement + relationship | Don't use this to subtly criticize the giver |

**Worked example (~150 words):**

After we shipped a RAG pipeline for internal docs, my skip-level told me in a cal review that I was "optimizing for clever architecture over user trust." Our pilot users had complained that citations were wrong 14% of the time, and I'd kept tweaking chunk size instead of fixing retrieval.

It stung because I'd spent three weekends on hybrid search tuning. I took 48 hours, then came back with a two-week plan: freeze feature work, add a human eval set of 200 queries, and ship a "I don't know" fallback when confidence was below 0.6.

Citation accuracy went from 86% to 94% in three weeks. My manager said the turnaround was the best part. I still tend to over-engineer early — I've started forcing a "bad version in prod in one week" milestone on ML projects so I get user signal before I fall in love with my own design.

---

#### Q4. Give an example of when you had to convince stakeholders who didn't have a technical background.

**Why interviewers ask:** Translation skill — PMs, legal, execs, and customers can't read your architecture diagram; they need risk, cost, and timeline in their language.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Business goal + non-technical audience | Don't condescend ("I simplified it for them") |
| **T** | What decision you needed | Don't bury the ask |
| **A** | Analogy, visual, pilot, or $ impact framing | Don't use acronyms without defining once |
| **R** | Approval + outcome metric | Don't claim they "didn't understand" if you failed |

**Worked example (~150 words):**

Legal asked us to pause a customer-facing summarization feature because they worried about hallucinated financial advice. I owned the model layer; PM wanted to launch in two weeks for a Fortune 500 pilot worth ~$400K ARR.

I didn't lead with transformer architecture. I built a one-page memo: three real failure examples from our eval set, a side-by-side of "with guardrails" vs "without," and a proposed human-in-the-loop step that added ~4 seconds latency but cut high-risk outputs to near zero in testing.

I walked the GC through it in 25 minutes using their own contract language as the example. They approved a limited pilot with disclosure copy and logging. We closed the deal. I probably over-prepped — the deck was 22 slides when 8 would've worked — but I'd rather overshoot for legal than under-explain risk.

---

### 1b. Failure & Mistakes (4)

---

#### Q5. Tell me about a time you failed. What happened and what did you learn?

**Why interviewers ask:** Accountability and learning velocity — do you own misses, or reframe them as "learning experiences" with no scar tissue?

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Real failure with real cost (time, money, trust) | Don't pick a disguised success ("I worked too hard") |
| **T** | What you were accountable for | Don't blame the team |
| **A** | What you did after discovering failure | Don't skip the moment you realized |
| **R** | Lesson applied to a later project | Don't end with "I don't fail anymore" |

**Worked example (~150 words):**

I was tech lead on a pricing model refresh. We A/B tested a new gradient-boosted model and saw a 2.1% revenue lift in the experiment bucket — great, right? I rushed sign-off because leadership wanted it live before quarter close.

I missed that the experiment population skewed toward mobile users. When we rolled out globally, desktop conversion dropped 0.8% — net negative after week two. We rolled back in 36 hours, but the revenue ops team lost trust in ML launches for months.

I owned it in the postmortem. We added stratified holdout checks and a mandatory 72-hour "segment sanity review" before any pricing model goes prod. The next launch six months later was clean. I wish I'd pushed back on the deadline; my mistake was treating statistical significance as business significance.

---

#### Q6. Describe a production incident you caused or contributed to. How did you handle it?

**Why interviewers ask:** Incident behavior — communication, mitigation, postmortem culture — matters as much as coding for senior roles.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Incident scope: duration, users, $ | Don't pick a trivial typo unless junior role |
| **T** | Your specific contribution to root cause | Don't hide behind "the system was complex" |
| **A** | Mitigation steps in order: stop bleeding, comms, fix, verify | Don't skip comms timeline |
| **R** | Postmortem action items you drove | Don't claim zero recurrence without process change |

**Worked example (~150 words):**

I merged a config change that pointed our embedding service to a stale index — didn't catch it because integration tests mocked the vector store. Within 20 minutes, search quality collapsed; support tickets jumped from ~5/hour to 60/hour.

I was on-call. I rolled back the deploy in four minutes, posted in #incidents with ETA updates every 15 minutes, and pulled in the search owner to rebuild the index — about 90 minutes total downtime for search-heavy workflows.

Root cause was mine: no canary on index version. I added a pre-prod smoke test that runs 50 golden queries and fails CI if NDCG drops below 0.85. We haven't had a repeat. I didn't sleep great that night, honestly — I should've caught it in review, and I rushed the merge because I wanted to leave for dinner.

---

#### Q7. Tell me about a project that didn't meet its goals. What would you do differently?

**Why interviewers ask:** Goal-setting realism, mid-course correction, and hindsight without hindsight bias.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Original goal with numbers and deadline | Don't pick a project cancelled for reasons outside your team |
| **T** | Your role in planning and execution | Don't say "requirements kept changing" without how you adapted |
| **A** | Pivots attempted, trade-offs made | Don't pretend you had perfect information |
| **R** | Partial win or clean handoff + specific "I'd do X" | Don't only criticize others |

**Worked example (~150 words):**

We set out to fine-tune a 7B model for code completion in our IDE plugin — target was 15% acceptance rate uplift in eight weeks. I owned the data pipeline and eval harness.

We hit data quality walls: 40% of our internal repos had license issues, and labeling was slower than forecast. By week six we'd only shipped a 3% uplift to dogfooders. I recommended killing the fine-tune and shipping prompt + retrieval improvements instead, which got us to 9% — not 15%, but shippable.

I'd do two things differently: negotiate a phased goal with PM upfront ("8% by week 6 or pivot"), and start legal review on day one instead of week three. The team wasn't happy with the miss, but leadership appreciated the honest pivot. I should've raised the data risk earlier — I knew labeling was optimistic and stayed quiet too long.

---

#### Q8. Have you ever missed a deadline? What happened?

**Why interviewers ask:** Estimation honesty and escalation — do you silently slip, or renegotiate scope early?

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Deadline, who cared, why it mattered | Don't pick a deadline nobody tracked |
| **T** | What you underestimated | Don't blame "unexpected complexity" vaguely |
| **A** | When you flagged slip + scope cut or help requested | Don't say you hero-worked silently until the last day |
| **R** | What shipped, when, and new estimation habit | Don't claim you're always on time now |

**Worked example (~150 words):**

I committed to delivering a batch inference pipeline for our nightly re-ranking job by sprint end — 10 days. I estimated from a similar CSV pipeline; I didn't account for GPU quota contention and a bug in our S3 multipart upload library.

By day seven I was 60% done and knew I needed four more days. I told my PM in standup, not in Slack at midnight. We cut the stretch goal of real-time metrics and shipped batch-only with manual CloudWatch checks.

We missed the original date by three days but hit the revised MVP. Quota got fixed the following sprint. I now add 30% buffer for anything touching GPU schedulers, and I block a "mid-sprint reality check" on my calendar. Embarrassing moment, but early escalation saved the relationship — my PM said she'd rather hear bad news on day seven than day ten.

---

### 1c. Leadership & Ownership (4)

---

#### Q9. Tell me about a time you took ownership beyond your job description.

**Why interviewers ask:** Senior signal — do you wait for permission, or fix broken things that aren't "yours"?

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Gap you noticed (process, reliability, docs) | Don't pick something so big it sounds implausible solo |
| **T** | Why it was falling through cracks | Don't criticize your manager heavily |
| **A** | What you did without being asked — nights/weekends optional, not required | Don't imply you did others' jobs because they were incompetent |
| **R** | Team/org benefit with numbers | Don't make it sound like permanent unpaid labor |

**Worked example (~150 words):**

Our ML platform had no standard way to track experiment metadata — people were storing configs in random Notion pages. I wasn't the platform PM; I was a applied scientist on the recommendations team, but onboarding new hires took two weeks just to find prior runs.

I spent maybe 15 hours over three weeks building a lightweight MLflow wrapper with required tags (owner, dataset hash, eval metric) and a pre-commit hook that blocked untagged training jobs in CI.

Adoption wasn't automatic — I ran two lunch sessions and paired with the loudest skeptics. Within two months, 90% of new runs had metadata; time-to-reproduce a experiment dropped from ~4 hours to 45 minutes on average. I didn't ask permission first, which in hindsight I'd do differently at a bigger company — but the gap was costing us every sprint.

---

#### Q10. Describe a time you mentored or helped someone on your team grow.

**Why interviewers ask:** Multiplier effect — hiring managers want people who level up juniors, not hoard interesting work.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Mentee's starting point and gap | Don't pick someone you "saved" from incompetence |
| **T** | Your mentoring goal | Don't make it about your greatness |
| **A** | Specific tactics: pairing, review rubric, scoped project | Don't say "I gave them advice" |
| **R** | Their measurable growth (promo, ownership, quality) | Don't take credit for their work |

**Worked example (~150 words):**

A junior engineer on my team — first job out of school — was struggling with our gRPC services. PRs were coming back with three rounds of comments; she was losing confidence.

I suggested we do two 45-minute pairing sessions per week for a month, and I gave her ownership of a low-risk endpoint (user preference sync) with a written "definition of done" checklist I use myself.

Her next PR after the module averaged 1.2 review rounds instead of 3. She presented the feature in demo day and got shout-outs from PM. Six months later she led a small migration on her own. I wasn't a perfect mentor — I jumped in to fix bugs too quickly early on, which robbed her of debugging reps. I learned to ask "what have you tried?" before touching the keyboard.

---

#### Q11. Tell me about a time you had to make a decision without all the information you wanted.

**Why interviewers ask:** Judgment under uncertainty — the daily reality of shipping software, especially in AI where evals are never complete.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Decision with deadline and incomplete data | Don't pick a coin flip — show reasoning |
| **T** | Options considered and risk of each | Don't pretend you had a crystal ball |
| **A** | Decision criteria, who you consulted, reversible vs one-way door | Don't skip how you'd detect if wrong |
| **R** | Outcome + monitoring you set up | Don't claim perfect outcome |

**Worked example (~150 words):**

We had to pick an embedding model for a new semantic search feature — launch gate was 10 days out, and we only had eval results on 300 internal queries, not production traffic.

I couldn't wait for a full offline benchmark. I framed it as a two-way door: ship `text-embedding-3-small` behind a flag, route 5% traffic, compare click-through and "zero results" rate for 72 hours. The alternative — a self-hosted model — saved $ but needed two more weeks of GPU provisioning.

Leadership signed off. The hosted model won on quality; self-hosted would've saved ~$2K/month but wasn't worth delay. If CTR had dropped, we'd flip the flag. I hate deciding on thin data, but defining reversibility and a kill metric made it defensible. I'd still prefer 1,000-query eval sets as a team standard.

---

#### Q12. Give an example of when you drove a project from idea to launch.

**Why interviewers ask:** End-to-end ownership — discovery, alignment, execution, rollout, and often adoption metrics.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Problem/opportunity with business hook | Don't start at "I wrote code" |
| **T** | Scope you defined | Don't hide that others helped execute |
| **A** | Milestones: design, build, test, launch, comms | Don't skip launch plan |
| **R** | Adoption/revenue/reliability metric 30–90 days out | Don't stop at "we shipped" |

**Worked example (~150 words):**

Support was spending ~120 hours/month answering "why was my transaction flagged?" — rules engine, no explanation layer. I proposed an LLM summarization layer over audit logs, scoped to internal agents first.

I wrote a one-pager, got eng + support lead sign-off, built a MVP in four weeks with guardrails (no PII in prompts, template fallbacks), and ran a two-week shadow mode where agents could compare AI draft vs manual.

We launched to 50 agents, then full team. Handle time per ticket dropped from 18 minutes to 11 — about 35% savings, ~42 hours/month. I owned roadmap through v2, including feedback thumbs-down retraining. Marketing wanted customer-facing explanations too early; I pushed back and I'm glad — we hadn't hardened abuse cases yet.

---

### 1d. Ambiguity & Prioritization (3)

---

#### Q13. Tell me about a time you had to prioritize when everything seemed urgent.

**Why interviewers ask:** Focus — can you say no, stack-rank, and communicate trade-offs to stakeholders?

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Competing demands with names (PM, on-call, tech debt) | Don't say "I just worked harder" |
| **T** | Capacity constraint (people, time) | Don't pretend you did everything |
| **A** | Framework: impact × urgency, explicit deferrals | Don't skip who you told "not now" |
| **R** | What shipped, what slipped, stakeholder reaction | Don't claim zero slip — unrealistic |

**Worked example (~150 words):**

During a week when I was on-call, we had: a P1 latency regression, a compliance deadline for log retention, and a demo for a enterprise prospect in nine days.

I wrote a ranked list with my EM: (1) P1 — customer-facing errors up 3×, (2) compliance — legal hard date, (3) demo — could show staging with manual steps. I moved two small features to next sprint and told PM in writing what we'd cut.

We fixed the regression in 6 hours, compliance shipped Thursday, demo ran on Friday with one mocked screen — not ideal, but the core flow was real. The prospect still converted. I didn't sleep much that week, and I probably should've delegated the compliance ticket instead of doing it myself; my EM pointed that out in retro.

---

#### Q14. Describe a situation where requirements were unclear or kept changing. How did you proceed?

**Why interviewers ask:** Agile reality — PMF search, shifting legal constraints, model behavior surprises. They want process, not frustration.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Source of ambiguity | Don't bash PM |
| **T** | What you needed clarified to build | Don't build the wrong thing silently |
| **A** | Prototype, spike, user interview, written assumptions | Don't gold-plate before alignment |
| **R** | Aligned deliverable + process to reduce future churn | Don't say requirements stabilized magically |

**Worked example (~150 words):**

PM wanted "smart notifications" for our fitness app — no spec beyond "use ML." I got three different answers on whether we were optimizing open rate, workout completion, or churn.

I stopped coding for two days and ran a structured spike: interviewed five users, pulled 30 days of notification logs, and shipped a clickable Figma + rules baseline to leadership. We aligned on churn reduction in the 7-day post-signup window as the north star.

That let me scope a simple uplift model instead of a full recommender. Requirements still changed twice — legal added opt-out copy — but we had a written decision log in Notion. v1 lifted 7-day retention 1.3% in the test cohort. I lost a week to alignment upfront, which felt slow, but it beat rewriting after building the wrong model.

---

#### Q15. Tell me about a time you said no to a request. How did you communicate it?

**Why interviewers ask:** Boundary-setting protects teams from death-by-stakeholder. Senior engineers protect throughput.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Request and requester | Don't make requester sound stupid |
| **T** | Why yes would hurt (capacity, risk, strategy) | Don't say no without alternative |
| **A** | How you said no: data, trade-off, offer | Don't be passive-aggressive |
| **R** | Requester outcome + relationship | Don't brag about being "the bad guy" |

**Worked example (~150 words):**

Sales asked us to build a custom on-prem deployment for a $200K deal — two eng-months minimum, and we'd inherit security patches forever. I was tech lead for the inference stack; we had three engineers and a platform rewrite on the roadmap.

I didn't reply "no" in Slack. I scheduled 30 minutes, showed our Q3 commitments, estimated on-prem at 2 eng-months, and offered alternatives: VPC deploy with their SSO (2 weeks) or a managed private link (4 weeks).

They pushed back hard. I looped in our VP who supported the VPC path. Deal closed at $180K with VPC — slightly smaller, but we didn't fork the codebase. Saying no felt uncomfortable; I'm a people-pleaser by default. Having numbers and options made it a business conversation, not a personal one.

---

### 1e. Delivery Under Pressure (4)

---

#### Q16. Tell me about your most challenging deadline and how you met it.

**Why interviewers ask:** Execution under constraint — scope cutting, parallelization, risk acceptance — not martyrdom.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Deadline, why immovable | Don't pick self-imposed fake urgency |
| **T** | Gap between plan and date | Don't hide scope cuts |
| **A** | Tactics: MVP, parallel work, risk list, comms | Don't only mention overtime |
| **R** | Shipped outcome + debt tracked | Don't claim zero shortcuts |

**Worked example (~150 words):**

Regulatory required us to add audit logging for all model inference calls by Jan 1 — hard external date. Discovery started Nov 15; we had six weeks including holidays.

I broke it into: schema + ingestion (week 1–2), async writer so latency impact <5ms (week 3), backfill + dashboards (week 4–5), buffer (week 6). We cut nice-to-haves: fancy UI, long-term retention tiering.

I pulled one backend engineer from another project with EM approval. We shipped Dec 28 with 3ms p99 overhead and passed audit. We deferred 90-day cold storage to Q1 — tracked as debt ticket ML-441. I worked one weekend, not three; the team would've burned out otherwise. Cutting scope early was the real win — I used to try to fit everything until the last day.

---

#### Q17. Describe a time you had to deliver results with limited resources.

**Why interviewers ask:** Startup and cost-conscious big-co reality — especially AI teams fighting GPU bills.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Resource constraint (budget, headcount, infra) | Don't pick "we had plenty but I was frugal" |
| **T** | Goal that still had to happen | Don't lower bar without saying so |
| **A** | Creative substitution: open source, manual process, reuse | Don't skip trade-offs accepted |
| **R** | Outcome vs original ambition | Don't pretend unlimited scale |

**Worked example (~150 words):**

We had $800/month GPU budget for fine-tuning experiments — one A100 slot shared across four scientists. Leadership still wanted a domain-specific chatbot demo for a conference in five weeks.

I couldn't train from scratch. I used QLoRA on a 8B base with 2K curated examples, ran hyperparam sweeps on a smaller subset first, and scheduled jobs at off-peak hours to avoid preemption. For eval, I used LLM-as-judge sparingly — 50 prompts, not 500 — supplemented with human review.

Demo landed; qualitative feedback was strong, though our automated safety score was only 0.82 vs 0.90 target. We got follow-up funding for proper eval infra. I cut corners on eval breadth that I'd never do for prod — I said that explicitly in the readout. Scrappy isn't the same as reckless when you're honest about gaps.

---

#### Q18. Tell me about a time you handled multiple competing priorities from different stakeholders.

**Why interviewers ask:** Matrix org navigation — eng often serves two PMs, platform, and sales.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Named stakeholders and asks | Don't anonymize into confusion |
| **T** | Your decision authority | Don't wait for perfect alignment |
| **A** | Alignment meeting, written stack rank, exec escalation if needed | Don't play stakeholders against each other |
| **R** | Delivered priorities + deferred items documented | Don't claim everyone was happy |

**Worked example (~150 words):**

In the same sprint, platform wanted me on K8s upgrades, product wanted a recommendation API for Black Friday, and data science wanted embedding pipeline fixes — I was the only senior on the trio.

I facilitated a 45-minute joint prioritization with written RICE scores. Black Friday API was highest revenue impact; embedding fix was blocking two model retrains; K8s could slip one sprint if we accepted slightly higher patch risk.

EM and I presented the stack rank to leadership in one email — no side deals. We shipped the API and embedding fix; K8s slipped with documented risk acceptance from platform. Black Friday revenue beat forecast by 4%. Platform lead was annoyed — fair — so I committed my next sprint buffer to their upgrade. Transparency beat trying to secretly satisfy everyone.

---

#### Q19. Give an example of performing well under stress (e.g., on-call, launch day).

**Why interviewers ask:** Composure — can you think clearly when pages fire and execs are in the war room?

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | High-stress context with stakes | Don't perform stress for drama |
| **T** | Your role in the moment | Don't claim you single-handedly saved everything |
| **A** | Triage order, comms cadence, delegation | Don't skip emotional regulation |
| **R** | Service restored / launch succeeded + retro | Don't omit what stress cost you |

**Worked example (~150 words):**

Launch day for our real-time fraud model — first time scoring live payments at 8K TPS. At hour two, false positive rate spiked 2×; finance paused $1.2M/hour in transactions.

I was incident commander. I muted panic in the Zoom, assigned roles (one on rollback, one on feature diff, one on customer comms), and enforced 10-minute status updates. We identified a bad categorical encoding in a upstream feed within 40 minutes, hotfixed, and restored throughput.

Total impact ~$800K held transactions — bad, but bounded. After, I wrote a launch checklist including feed schema validation. Under stress I talk faster — my PM had to tell me to slow down for exec updates. I'm working on that with deliberate pauses. The launch stayed live; FPR normalized by EOD.

---

### 1f. Growth & Feedback (3)

---

#### Q20. Tell me about a time you learned a new technology quickly to solve a problem.

**Why interviewers ask:** Learning agility — critical for AI engineers where the stack rotates every 12 months.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Problem requiring unfamiliar tech | Don't pick hello-world tutorials |
| **T** | Timeline pressure | Don't claim expert depth in a week |
| **A** | Learning path: docs, spike, mentor, ship | Don't skip what you didn't learn yet |
| **R** | Problem solved + knowledge shared | Don't hoard new skill |

**Worked example (~150 words):**

Our chatbot needed tool calling; I'd never built with function schemas before — only plain completion APIs. We had two weeks before a partner integration demo.

I spent day one on OpenAI and Anthropic tool-calling docs, day two–three on a spike with three tools (weather mock, CRM lookup, ticket create), paired with a backend engineer who knew our auth layer. I copied patterns from an internal repo instead of inventing middleware.

Demo worked; partner signed a POC. I wrote a internal "tool calling cookbook" that three other teams reused. I'm still not deep on edge-case retry semantics — I'd want another month for prod-hardening — but I shipped enough for the milestone. Reading docs alone wouldn't have worked; pairing cut my mistakes in half.

---

#### Q21. Describe a time you identified a process improvement and implemented it.

**Why interviewers ask:** Continuous improvement — senior folks fix systems, not just tickets.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Pain point with frequency/cost | Don't pick one-off annoyance |
| **T** | Why it persisted | Don't blame individuals |
| **A** | Change: automation, template, CI gate, doc | Don't skip adoption plan |
| **R** | Time/error metric before/after | Don't claim org-wide transformation from a script |

**Worked example (~150 words):**

Model releases required a manual checklist — 22 steps in a Google Doc — and we'd skipped step 17 twice in six months, causing rollback both times (missing bias eval on age cohort).

I proposed automating what we could: CI job that fails if `model_card.md`, eval JSON, and dataset hash aren't attached to the release tag. I built it in a week using GitHub Actions and our existing eval bucket.

Rollout took longer than build — I had to walk two teams through failures. Skipped-step incidents went to zero in Q3; release prep time dropped ~3 hours per model. Not glamorous work, but it stuck because I solved the pain people actually felt in retro. I should've surveyed teams before building — my first version broke someone's custom branch naming.

---

#### Q22. Tell me about a time you sought feedback proactively. What did you do with it?

**Why interviewers ask:** Self-awareness and growth mindset — not just responding when forced.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Why you sought feedback (new role, new skill) | Don't pick feedback you already knew |
| **T** | Specific questions you asked | Don't ask vague "how am I doing?" |
| **A** | Changes implemented within 2–4 weeks | Don't collect feedback and file it away |
| **R** | Follow-up showing improvement | Don't use this to vent about reviewer |

**Worked example (~150 words):**

Three months into leading inference infra, I asked my EM, two peers, and our SRE lead for 360-style feedback — one thing to keep, one to change.

The theme hurt: "You decide too fast in design reviews." I was trying to show decisiveness but was shutting down junior voices.

I changed my meeting format: first 15 minutes silent doc read, round-robin input before I speak, explicit "disagree?" prompt before closing decisions. I also started sending design docs 24 hours early.

Next retro, a junior said I "actually listen now." Design review NPS-ish survey went from 3.2 to 4.1 over two months. I still catch myself jumping in — it's a habit — but the structure compensates. Proactive feedback beat waiting for cal review by six months.

---

### 1g. Cross-Team Collaboration (3)

---

#### Q23. Tell me about a time you worked cross-functionally with PM, design, or other eng teams.

**Why interviewers ask:** Product sense and interface skill — shipping requires alignment, not isolation.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Cross-functional goal | Don't say "PM was useless" |
| **T** | Your technical contribution to shared outcome | Don't disappear into eng-only work |
| **A** | Rituals: sync, shared metrics, joint trade-offs | Don't skip non-eng constraints |
| **R** | Shipped feature + metric | Don't claim you did PM's job |

**Worked example (~150 words):**

PM wanted personalized email subject lines; design cared about brand voice; compliance cared about PII. I owned the generation service.

I set up a weekly trio sync and a shared doc with constraints: max 60 chars, banned phrases list from legal, offline eval on 500 historical subjects with open-rate proxy. Design gave tone examples; I fine-tuned prompts, not weights, for v1 to move faster.

We A/B tested — 2.4% open rate lift, no compliance flags. Design initially hated that early outputs sounded "too casual"; we added a formality slider instead of retraining. Cross-functional friction was real, but shared metrics kept us honest. I learned to invite design to eval review earlier — waiting until eng-complete wasted a sprint on tone fixes.

---

#### Q24. Describe a time you had to depend on another team to deliver your project. How did you manage it?

**Why interviewers ask:** Dependency management — escalations, SLAs, fallbacks — without territorialism.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Your deliverable blocked on external team | Don't pick a team that completely failed without your mitigation |
| **T** | Timeline impact | Don't harass-by-Slack as "management" |
| **A** | Early alignment, written deps, exec sync, plan B | Don't surprise them late |
| **R** | Delivery outcome + relationship | Don't burn bridge in story |

**Worked example (~150 words):**

My ranking model needed a real-time feature store entry from the data platform team — their sprint was full with a warehouse migration.

I created a dependency ticket in week one with acceptance tests they'd run, not us. When they slipped two weeks, I built a temporary batch feature join — higher latency, acceptable for v1 — and escalated with data, not anger: "Here's revenue at risk if we slip launch."

They delivered the streaming path in sprint +1; we swapped with a flag flip, latency dropped 40ms. Launch was one week late, not three. I'd email their manager without looping them first — they called that out, fairly. Now I always give teams a chance to renegotiate before escalation.

---

#### Q25. Give an example of improving collaboration between two groups that weren't working well together.

**Why interviewers ask:** Organizational glue — staff+ signal, especially between ML and traditional backend teams.

**STAR template + trap to avoid:**

| Part | Template | Trap |
|------|----------|------|
| **S** | Two teams, symptom of dysfunction | Don't diagnose toxic individuals |
| **T** | Your stake in fixing it | Don't appoint yourself hero |
| **A** | Structural fix: interface contract, office hours, shared on-call | Don't one-off dinner without process |
| **R** | Metric: fewer handoff bugs, faster cycle time | Don't claim culture transformed |

**Worked example (~150 words):**

ML team and backend kept throwing tickets over the wall — "bad features" vs "bad API." Incident count on model-serving mismatches was 4/month.

I volunteered to draft a serving contract: schema registry, SLA for feature freshness, joint on-call runbook for one quarter. We ran biweekly "interface review" with both tech leads and rotated one engineer from each side into the other's planning for a sprint.

Handoff incidents dropped to 1/month in two quarters; time from model train to prod deploy went from 12 days to 6 median. It wasn't me alone — backend lead co-owned the registry. My mistake early was blaming in Slack threads; moving debate to a doc with signatures changed the tone. Process is boring until it prevents a 3 a.m. page.

---

## SECTION 2 — Company-Calibrated Prep

---

### Amazon — 16 Leadership Principles

Amazon behavioral loops are **LP-targeted**: interviewers enter the room with 2–3 principles to probe. Bar Raiser rounds use the same format but the interviewer is trained to calibrate **across levels** — they'll dig until they hit "definitely no" or "definitely yes," and weak data = no hire regardless of other rounds.

**How to answer Amazon-style:** Explicitly name the LP in your head (not aloud unless asked), use "I" not "we," include a metric, show customer impact for external-facing work, and demonstrate "Disagree and Commit" when applicable.

| # | Leadership Principle | Question 1 (very common) | Question 2 (common) |
|---|---------------------|--------------------------|---------------------|
| 1 | **Customer Obsession** | Tell me about a time you went above and beyond for a customer. | Describe when you used customer feedback to change a technical decision. |
| 2 | **Ownership** | Tell me about something outside your job scope you owned end-to-end. | When did you fix a broken process nobody assigned you? |
| 3 | **Invent and Simplify** | Describe an innovative solution that simplified a complex system. | Tell me about a time you rejected unnecessary complexity. |
| 4 | **Are Right, A Lot** | Tell me about a decision where you had incomplete data but were right. | Describe when you changed your mind based on new evidence. |
| 5 | **Learn and Be Curious** | What have you taught yourself in the last year? | Tell me about feedback that changed how you work. |
| 6 | **Hire and Develop the Best** | Tell me about mentoring someone who improved measurably. | Describe raising the bar in hiring or interviews. |
| 7 | **Insist on the Highest Standards** | When did you refuse to ship because quality wasn't there? | Tell me about catching a defect others missed. |
| 8 | **Think Big** | Describe a bold idea you proposed that seemed risky. | Tell me about a project with long-term strategic impact. |
| 9 | **Bias for Action** | Tell me about a calculated risk you took without full analysis. | When did speed matter more than perfection? |
| 10 | **Frugality** | Describe delivering results with limited budget/resources. | Tell me about a cost-saving technical change. |
| 11 | **Earn Trust** | Tell me about admitting a mistake to your team or manager. | Describe handling sensitive information or conflict with integrity. |
| 12 | **Dive Deep** | Tell me about debugging a problem by going several layers deep. | When did summary metrics hide the real issue? |
| 13 | **Have Backbone; Disagree and Commit** | Tell me about disagreeing with your manager and committing anyway. | Describe pushing back on a popular but wrong decision. |
| 14 | **Deliver Results** | Tell me about overcoming obstacles to hit a critical deadline. | Describe a time you recovered a project that was off track. |
| 15 | **Strive to Be Earth's Best Employer** | Tell me about making your team more inclusive or supportive. | Describe improving work-life balance without sacrificing delivery. |
| 16 | **Success and Scale Bring Broad Responsibilities** | Tell me about considering broader societal or community impact of your work. | Describe a decision where short-term gain conflicted with long-term responsibility. |

**Bar Raiser differences (2026):**
- **Level calibration:** Same story for L5 vs L6 — bar raiser probes scope ("Did you influence the roadmap or execute tickets?").
- **Depth over breadth:** They'll ask 4–5 follow-ups on one story: "What exactly did *you* do?" "What would you do differently?" "What did the customer see?"
- **No leading the witness:** Vague answers get silence until you clarify — treat pauses as prompts to add data.
- **Negative evidence:** "Tell me about a time you failed to Deliver Results" is common — have a real failure ready.
- **Veto power:** One bar raiser "no" typically fails the loop even with 4 "yes" votes.

**Prep tactic:** Build a 12-story bank (Section 3) tagged to LPs. Aim for 2 stories per your top 6 most relevant LPs for the role.

---

### Google — GCA & Googleyness

**GCA (General Cognitive Ability)** in 2026 Google loops still means structured problem-solving in behavioral clothing — not IQ trivia. Interviewers score:
- Decomposition of ambiguous problems
- Hypothesis-driven approach
- Communication of trade-offs
- Learning from outcomes

**Typical GCA behavioral prompts:**
- "Tell me about the most complex problem you solved."
- "Describe a time you had to make a decision with conflicting data."
- "Walk me through how you'd approach [open-ended system problem]" — answer with a past analog, not purely hypothetical.

**Answer format Google favors:** Situation (brief) → Framework you applied → Actions in logical order → Result with metric → Reflection. They often interrupt to redirect — don't fight it; adapt.

**Googleyness** (collaboration, humility, ambiguity tolerance, bringing others along):
- **Signals they want:** Credit-sharing, intellectual humility ("here's what I got wrong"), helping team over personal visibility, ethical judgment.
- **Signals that hurt:** Hero narratives, dismissing non-eng functions, "I'm always the smartest person in the room" energy.
- **Common questions:** "Tell me about working with someone unlike you." "Describe a time you made a trade-off between speed and quality." "Tell me about a time you didn't know the answer."

**Google-specific prep:**
- Prepare **one** "complex problem" story with a whiteboard-worthy structure (diagram in your notebook if virtual).
- Prepare **one** "Googleyness" story showing you changed someone's mind *without* authority.
- Expect **cross-functional** interview (PM or SWE from another team) — translate jargon.

---

### Meta — Signal-Based Loops

Meta (2026) uses **signal-based** evaluation: each interviewer submits independent hire/no-hire + level signal; hiring committee synthesizes. Behavioral rounds often overlap with "Leadership & Drive" and "Building Inclusion."

**What "Move Fast" means in behavioral answers:**
- Show **bias for action** with **guardrails** — shipped MVP, measured, iterated.
- "Move fast" ≠ reckless: mention feature flags, rollbacks, staged rollout.
- Meta penalizes over-analysis paralysis and also production carelessness — thread the needle.

**High-frequency Meta behavioral questions:**
- "Tell me about your most impactful project." (Impact at scale — users, revenue, efficiency)
- "Tell me about a conflict with a coworker." (Direct communication, no escalation too early)
- "Describe a time you received critical feedback."
- "Tell me about a time you had to influence without authority."
- "What's the most ambiguous project you've worked on?"

**Meta loop structure notes (2026):**
- **Screen:** Recruiter + technical phone (often 45 min coding + 15 min behavioral).
- **Virtual onsite:** 4–5 rounds — 2 coding, 1 system/design (role-dependent), 1 behavioral ("Leadership & Drive"), sometimes dedicated ML design for AI roles.
- **Behavioral scoring:** Strong hire requires **scope at Meta scale** — refactor "100 users" stories to show scalability thinking even if numbers were smaller ("designed so it would scale to X").

**Framing tip:** Use **"I"** for your contributions, **"we"** for team outcomes, always state **impact metric** (latency, DAU, revenue, eng hours saved).

---

### AI-First Startups (OpenAI / Anthropic Style)

**What differs from big-tech behavioral:**
- **Mission alignment** is scored explicitly — "Why this company?" and "Why AI safety / responsible deployment?"
- **Scrappiness** — doing more with fewer people, wearing hats, shipping with incomplete evals *consciously*.
- **Technical depth + judgment** — they'll ask about a model launch, eval failure, or safety edge case in behavioral form.
- **Values tension** — moving fast vs safety; commercial pressure vs user trust.

**Common question themes:**

| Theme | Example questions |
|-------|-------------------|
| Mission | Why do you want to work on AGI / safe AI specifically? What responsibility do engineers have for model behavior? |
| Safety | Tell me about a time you identified a risk others overlooked. How would you handle a model that performs well on benchmarks but fails in production? |
| Scrappiness | Describe shipping with severe resource constraints. Tell me about the hackiest thing you shipped that worked. |
| Integrity | Tell me about a time you pushed back on shipping despite pressure. Describe handling sensitive data or dual-use concerns. |
| Learning | How do you stay current? Tell me about being wrong about a model approach. |

**"Why AI safety matters" framing (without sounding preachy):**

> "I've seen what happens when capability outruns evals — we shipped a summarization feature that scored well offline but hallucinated citations in prod. That gap between demo and trust is why I care about safety as an engineering discipline: red-teaming, monitoring, rollback paths, and saying no when eval coverage isn't there. Safety isn't a separate team to me; it's part of the launch checklist."

**Answer calibration:**
- Show you've **shipped LLM products**, not just notebooks.
- Acknowledge **uncertainty** in model behavior — interviewers fear candidates who treat models like deterministic code.
- Mention **specific evals** (human, automated, adversarial) and **failure modes** you've seen.
- For Anthropic-leaning loops: emphasize **harm prevention, transparency, honest capability bounds**.
- For OpenAI-leaning loops: emphasize **user impact at scale, iteration speed, rigorous measurement**.

---

## SECTION 3 — Your Story Bank Worksheet

Fill this in with **your** experiences. One story should map to many questions — that's the goal.

---

### Story Slot 1 — Big Win

| Field | Your notes |
|-------|------------|
| **Title** | |
| **Situation** | Team, context, stakes (1–2 sentences) |
| **Task** | Your specific responsibility |
| **Action** | 3–5 bullets: what *you* did, tools, timeline |
| **Result** | Metrics (%, $, latency, users, time saved) |
| **Imperfection** | One thing you'd do differently |
| **Best for** | Q12, Q9, Q16, Meta impact, Amazon Deliver Results / Think Big |

---

### Story Slot 2 — Failure

| Field | Your notes |
|-------|------------|
| **Title** | |
| **Situation** | |
| **Task** | |
| **Action** | Include moment you realized + postmortem |
| **Result** | Cost + lesson applied later |
| **Imperfection** | Own your part explicitly |
| **Best for** | Q5, Q6, Q7, Amazon Earn Trust, bar raiser negative probe |

---

### Story Slot 3 — Conflict

| Field | Your notes |
|-------|------------|
| **Title** | |
| **Situation** | |
| **Task** | |
| **Action** | Data used, how you listened, resolution path |
| **Result** | Decision + relationship + metric |
| **Imperfection** | e.g., waited too long to escalate, sharp email |
| **Best for** | Q1, Q2, Q3, Amazon Disagree and Commit, Meta conflict |

---

### Story Slot 4 — Ambiguity

| Field | Your notes |
|-------|------------|
| **Title** | |
| **Situation** | |
| **Task** | |
| **Action** | Alignment tactics, spikes, written assumptions |
| **Result** | Shipped outcome despite churn |
| **Imperfection** | |
| **Best for** | Q13, Q14, Q15, Google GCA, Meta ambiguity |

---

### Story Slot 5 — Leadership

| Field | Your notes |
|-------|------------|
| **Title** | |
| **Situation** | |
| **Task** | |
| **Action** | Mentoring, ownership, influence without authority |
| **Result** | Team outcome + someone's growth |
| **Imperfection** | |
| **Best for** | Q9, Q10, Q11, Amazon Hire and Develop / Ownership |

---

### Story Slot 6 — Deadline / Pressure

| Field | Your notes |
|-------|------------|
| **Title** | |
| **Situation** | |
| **Task** | |
| **Action** | Prioritization, scope cut, comms under stress |
| **Result** | |
| **Imperfection** | |
| **Best for** | Q8, Q16, Q17, Q18, Q19, Amazon Bias for Action |

---

### Story Slot 7 — Deep Technical

| Field | Your notes |
|-------|------------|
| **Title** | |
| **Situation** | |
| **Task** | |
| **Action** | Debugging layers, incident, architecture trade-off |
| **Result** | |
| **Imperfection** | |
| **Best for** | Q6, Q20, Q21, Amazon Dive Deep, Google complex problem |

---

### Story Slot 8 — Learning Fast

| Field | Your notes |
|-------|------------|
| **Title** | |
| **Situation** | |
| **Task** | |
| **Action** | How you ramped: docs, people, spikes |
| **Result** | |
| **Imperfection** | What you still don't know |
| **Best for** | Q20, Q22, Amazon Learn and Be Curious, AI startup scrappiness |

---

### Many-to-Many Mapping Table

Check off which stories apply. Aim for **every question covered by 2+ stories** so you have backup if interviewer says "I heard that one already."

| Question / LP / Company theme | S1 Win | S2 Fail | S3 Conflict | S4 Ambig | S5 Lead | S6 Deadline | S7 Tech | S8 Learn |
|------------------------------|:------:|:-------:|:-----------:|:--------:|:-------:|:-----------:|:-------:|:--------:|
| Q1 Disagreement | | | ✓ | | ✓ | | ✓ | |
| Q2 Difficult person | | | ✓ | | ✓ | | | |
| Q3 Harsh feedback | | ✓ | ✓ | | | | | ✓ |
| Q4 Non-technical stakeholders | ✓ | | ✓ | ✓ | | | | |
| Q5 Failure | | ✓ | | | | ✓ | ✓ | |
| Q6 Production incident | | ✓ | | | | ✓ | ✓ | |
| Q7 Missed goals | | ✓ | | ✓ | | ✓ | | |
| Q8 Missed deadline | | ✓ | | | | ✓ | | |
| Q9 Ownership | ✓ | | | | ✓ | | ✓ | |
| Q10 Mentoring | | | | | ✓ | | | ✓ |
| Q11 Decision w/o info | | | | ✓ | ✓ | ✓ | | |
| Q12 Idea to launch | ✓ | | | ✓ | ✓ | | ✓ | |
| Q13 Prioritization | | | | ✓ | ✓ | ✓ | | |
| Q14 Changing requirements | | | | ✓ | | ✓ | | ✓ |
| Q15 Said no | | | ✓ | ✓ | ✓ | | | |
| Q16 Hard deadline | ✓ | | | | | ✓ | | |
| Q17 Limited resources | ✓ | | | | | ✓ | ✓ | ✓ |
| Q18 Competing stakeholders | | | ✓ | ✓ | ✓ | ✓ | | |
| Q19 Stress / on-call | | ✓ | | | | ✓ | ✓ | |
| Q20 Learned quickly | | | | | | | ✓ | ✓ |
| Q21 Process improvement | ✓ | | | | ✓ | | ✓ | |
| Q22 Sought feedback | | ✓ | ✓ | | ✓ | | | ✓ |
| Q23 Cross-functional | ✓ | | | ✓ | ✓ | | | |
| Q24 Dependency on other team | | | ✓ | | ✓ | ✓ | ✓ | |
| Q25 Improved collaboration | | | ✓ | | ✓ | | ✓ | |
| Amazon Customer Obsession | ✓ | | | | | | | |
| Amazon Dive Deep | | ✓ | | | | | ✓ | |
| Google GCA | ✓ | | | ✓ | ✓ | | ✓ | |
| Google Googleyness | | | ✓ | | ✓ | | | ✓ |
| Meta Move Fast | ✓ | | | ✓ | | ✓ | ✓ | ✓ |
| AI startup safety / scrappy | | ✓ | ✓ | | | ✓ | ✓ | ✓ |

---

## SECTION 4 — Process & Logistics (2026 Market)

---

### Typical Loop Structures: SDE vs AI Engineer

| Stage | SDE (2026 typical) | AI / ML Engineer (2026 typical) |
|-------|-------------------|--------------------------------|
| **Recruiter screen** | 20–30 min: role fit, visa, comp range, timeline | Same + often "ML depth" and publication/production model questions |
| **Phone / video technical** | 45–60 min: 1–2 coding problems (LeetCode medium common) | 45–60 min: coding *or* ML coding (numpy/pytorch) + ML fundamentals |
| **Online assessment (OA)** | CodeSignal (4 questions, 70–90 min) or HackerRank; some skip for experienced | Same platforms + occasional ML quiz; some use take-home instead |
| **Take-home** | Less common for big tech; common at startups (backend API, small feature) | **Very common** — RAG pipeline, fine-tune + eval report, deployment writeup |
| **Virtual onsite** | 4–5 × 45 min: 2 coding, 1 system design, 1 behavioral, 1 hybrid | 4–6 rounds: ML system design, coding, ML depth, behavioral, sometimes research deep-dive |
| **Hiring committee / bar raiser** | Amazon bar raiser; Google HC; Meta RC | Same at big tech; startups = founder conversation + team fit |
| **Timeline** | 2–6 weeks recruiter to offer | Often +1 week for ML design / take-home review |

**AI-specific 2026 additions:**
- **ML system design** round (feature stores, training pipelines, serving, monitoring) is now as common as pure coding for senior AI roles.
- **Product sense for ML** — "How would you eval this?" appears in behavioral + technical hybrid rounds.
- **Research vs eng track** — confirm which loop you're in; research loops weight publications and novel methods more heavily.

---

### Online Assessment Trends (2026)

| Trend | What it means for you |
|-------|----------------------|
| **CodeSignal GCA** | Industry Score still used by many; practice timed 4-problem format. Proctoring common. |
| **AI-assisted coding allowed** | Meta, some startups, and an increasing number of mid-size companies allow Copilot/Cursor **in OAs or live rounds** — ask recruiter explicitly. If allowed: practice *with* AI (prompt for tests, refactor) but **you** must verify correctness and complexity verbally. |
| **AI-proctored integrity** | Tab tracking, webcam, ID check — treat as exam conditions unless told otherwise. |
| **Adaptive difficulty** | Some OAs get harder after early solves — accuracy on first two matters. |
| **ML knowledge screens** | Multiple choice on metrics, transformers, debugging training — drill Section 1 of TECHNICAL.md. |
| **Shorter OAs, more take-homes** | Companies offload depth to 4–8 hour projects with written README. |

**Prep plan:**
1. Confirm format with recruiter email (template below).
2. If AI tools allowed — practice explaining your verification process aloud.
3. If not allowed — two timed CodeSignal practice sessions per week for two weeks.

---

### Take-Home Project Rubric (What ML Reviewers Actually Check)

Reviewers typically spend **30–60 minutes** on your submission. Scoring weights:

| Category | Weight | What "strong" looks like |
|----------|--------|--------------------------|
| **Problem understanding** | 15% | README restates goal, constraints, assumptions; you flag ambiguities you resolved |
| **Correctness & reproducibility** | 25% | `docker compose up` or `make run` works; pinned deps; seed set; instructions match behavior |
| **Data handling** | 15% | Train/val/test split sane; no leakage; basic EDA or data issues documented |
| **Model / approach choice** | 15% | Justified for problem size — not over-engineered; baselines included |
| **Evaluation** | 20% | Right metrics for task; error analysis; not just one accuracy number |
| **Code quality** | 10% | Readable structure, tests on critical paths, no hard-coded secrets |
| **Communication** | 10% | Short demo or Loom; "next steps if I had 2 more weeks" section |

**Common fail reasons:**
- Doesn't run on reviewer's machine
- Train/test leakage inflates metrics
- No baseline comparison
- 500-line notebook with no entry point
- Missing eval on edge cases (empty input, OOD queries for RAG)

**Time box:** If spec says 4 hours, submit at 5–6 with a note on what you'd add — don't silently spend 20 hours; reviewers distrust perfection on short specs.

---

### Salary Negotiation Script (2026)

**Know your numbers first:**
- **Levels.fyi** / **Glassdoor** / blind posts for level + location + company
- **Total comp** = base + bonus + equity (refresh/grant size, not just headline RSU)
- **AI premium (2026):** ML/LLM specialists often see 10–25% premia at same level — use comparable titles ("ML Engineer" vs "SDE")

**What's negotiable:**

| Component | Negotiability |
|-----------|---------------|
| Base salary | Moderate — bands are tighter at big tech |
| Sign-on bonus | **High** — easiest lever to close gap |
| Equity grant | Moderate — refresh cycles harder to negotiate |
| Level | Sometimes — strong if interview feedback supports bump |
| Remote / location | Depends — geo tiers still exist at many companies |
| Start date / PTO buyout | Occasional |

**Live call script:**

> "I'm really excited about [team/problem]. Based on our conversations, I believe I can contribute [specific impact]. I received an offer at [X base / Y total comp]. Competing offer from [Company B] is at [Z total]. Can we explore moving toward [target number] on sign-on or base? I want to make this work — what flexibility do you have?"

**Rules:**
- Never lie about offers — industry backchannels exist
- Negotiate **after** written offer, verbally first, then email confirm
- If they say "best and final," decide your walk-away number beforehand
- Ask for **24–48 hours** to decide — standard, not offensive

---

#### Email Template — Recruiter: Clarify Loop Format

**Subject:** Interview process question — [Your Name] — [Role]

Hi [Recruiter],

Thanks again for moving me forward on the [Role] loop. To prepare effectively, could you confirm:

1. OA platform and whether AI coding assistants are permitted  
2. Number and type of onsite rounds (coding / system or ML design / behavioral)  
3. Expected timeline from OA to decision  

Happy to jump on a quick call if easier.

Best,  
[Name]

---

#### Email Template — Request Extension on Offer

**Subject:** Offer timeline — [Your Name]

Hi [Recruiter/HM],

Thank you for the offer — I'm excited about [team]. I'm finishing final conversations with [one/other company] and want to make a thoughtful decision. Could I have until [date, 48–72h out] to respond?

Thanks,  
[Name]

---

#### Email Template — Counter-Offer (After Verbal Agreement)

**Subject:** Offer discussion follow-up — [Your Name]

Hi [Recruiter],

Great speaking today. As discussed, I'm enthusiastic about joining [Team] and contributing to [specific project/mission].

To confirm our conversation: I'm hoping we can adjust [sign-on bonus to $X / base to $Y] to align with [market data / competing offer / level expectations]. That would make it easy for me to accept promptly.

Please let me know once you've had a chance to check with comp.

Best,  
[Name]

---

#### Email Template — Decline Offer Gracefully

**Subject:** Offer decision — [Your Name]

Hi [Recruiter/HM],

I appreciate the time your team invested and the offer for [Role]. After careful consideration, I've decided to pursue another opportunity that's a closer fit for [brief reason — growth area, location, domain].

I hope we can stay in touch, and I wish the team success on [launch/product].

Best,  
[Name]

---

### 30 / 60 / 90-Day Onboarding Plan Template

Use this in **final rounds** when asked "How would you approach your first 90 days?" — customize brackets.

**Days 1–30 — Learn & deliver small wins**

| Goal | Actions |
|------|---------|
| Understand systems | Read on-call docs, architecture diagrams, run staging locally, shadow 2 incidents or model launches |
| Meet stakeholders | 1:1s with PM, tech lead, SRE, [design/data science] — ask "what's broken?" not just "what's the stack?" |
| Quick contribution | Pick 2–3 starter tickets (bug, doc gap, small eval improvement) — ship in week 3–4 |
| AI-specific | Reproduce one training or eval pipeline end-to-end; document gaps you find |

**Days 31–60 — Own a component**

| Goal | Actions |
|------|---------|
| Own a feature or subsystem | Take medium ticket from backlog; write RFC if needed; weekly demos |
| Improve team leverage | One process fix (CI, eval harness, runbook) based on month-1 observations |
| Feedback loop | Mid-point check-in with manager: am I focusing on right things? |

**Days 61–90 — Scale impact**

| Goal | Actions |
|------|---------|
| Lead initiative | Drive one project (launch, migration, eval framework) with clear metric |
| Mentor | Help onboard next hire or junior on area you learned |
| Strategy input | Propose Q+1 roadmap item backed by data from your first 60 days |

**Sample spoken answer (60 seconds):**

> "First 30 days I'd prioritize learning your production stack — get staging running, shadow on-call, meet PM and SRE leads, and ship a couple small fixes so I'm contributing while I ramp. Days 30–60 I'd own a well-scoped feature, probably something in [inference/eval pipeline], and fix one papercut I found in week two — maybe missing eval gates. By 90 days I'd lead a launch or migration with a clear metric, and give my manager a written proposal for what I'd tackle next quarter based on what I've learned. I don't pretend to transform the org in 90 days — I'd rather earn trust with early delivery and good questions."

---

*Source task: `agent-tasks/04-interview-study-guide---776919d3-5ecb-4ce6-a4a7-803675cb4334.md` (Pass 2)*
