# Behavioral & Decision-Science Principles for Product UX

**Scope:** the cross-cutting psychological layer beneath interface decisions — for professional tools where trust, efficiency and craft outrank engagement extraction (Linear, Vercel, Stripe, GitHub class products).

**Purpose:** let a diagnostician reason from mechanism, not pattern-matching. Every principle carries its real evidence weight, because the commonest failure in applied behavioural design is not ignorance of a principle — it is confident use of one that was never as strong as the slide deck claimed.

---

## 0. How to read the evidence grades

| Grade | Meaning | Design consequence |
|---|---|---|
| **A — Robust** | Replicated across labs, methods and field settings; meta-analytic support; mechanism understood well enough to predict boundary conditions. | Safe to build on. Still test locally. |
| **B — Reliable but bounded** | Real effect, but magnitude or direction depends on moderators (domain, expertise, stakes, culture, stimuli). | Use after confirming the moderators apply. |
| **C — Contested** | Failed replications, publication-bias corrections, or effects that vanish with realistic stimuli. | Treat as hypothesis, never justification. |
| **D — Folklore** | Popular in design writing; weak, absent, or stretched beyond the evidence. | Do not cite. Use as craft heuristic and say so. |

Two rules keep this honest. An effect in a lab does not mean that effect size in your product — published effects shrink on replication, often by half. And a real mechanism is not automatically an ethical use; §17 is not an appendix.

---

## 1. Dual-process theory, cognitive fluency, and load

**Definition.** Dual-process theory separates fast, automatic, associative processing (System 1) from slow, effortful, rule-based processing (System 2). *Processing fluency* is the subjective ease of processing information.

**Mechanism & evidence.** The System 1/2 vocabulary is a useful model, not a neurological partition; the crisp dual-system architecture is contested. What is **A-grade** is the consequence: fluency reliably shifts judgements of truth, familiarity, liking and effort. Reber, Schwarz and Winkielman (2004) link fluency to aesthetic pleasure and to the felt truth of repeated or high-contrast statements — one of the better-replicated findings in social cognition. **C-grade** is the derivative "System 1 decides in milliseconds, so design for the gut" (see §11).

**UI application.** Fluency is the most under-rated professional-tool principle. High contrast, consistent spacing, short labels, aligned numerals and predictable component geometry reduce parse cost and make the product *feel* competent. Syntax colouring and stable gutters in a code diff raise fluency and lower error rate; aligning decimal points in a pricing table reduces comparison error. Fluency is not decoration — it is a reduction in the work required to parse.

**Abuse & failure mode.** **Abuse:** fluency used to smuggle a claim past scrutiny — a smooth chart with a truncated y-axis, a clean "Trusted by 4,000 teams" band with no link. **Failure:** over-simplifying until the interface misrepresents the system (see Tesler, §2). A fluent lie beats a clunky truth, which is the problem.

**Diagnostic.** *If I stripped the visual polish, would the claim survive scrutiny?*

---

## 2. The "laws": heuristics with uneven evidence

These are cited as physics. They are not.

### Hick's law
**Definition.** Choice reaction time rises logarithmically with equally probable alternatives: `RT = a + b·log₂(n+1)`.
**Mechanism & evidence.** Hick (1952), refined by Hyman (1953). **A-grade in the lab** for speeded choice among equiprobable, unfamiliar options. **C-grade for interfaces**: real menus have unequal probabilities, learned motor programs, visual search and semantic grouping — all of which break the model. Hick's own design confounded information content with raw option count.
**UI application.** Reduce *simultaneous, equally-weighted* choices at a decision moment: a command palette ranked by recency; a checkout with one primary and one secondary action. Do not use Hick to justify hiding necessary options.
**Abuse & failure.** Abuse: burying an option "because Hick's law" when the motive is suppression. Failure: serial micro-decisions that reduce per-screen count while raising total cost.
**Diagnostic.** *Are these options actually equiprobable and unfamiliar, or has expertise collapsed the decision?*

### Fitts's law
**Definition.** Movement time depends on distance and target width: `MT = a + b·log₂(2D/W)`.
**Mechanism & evidence.** Fitts (1954). The most robust law here — **A-grade**, replicated for seventy years across input devices. It predicts *motor* cost, not cognitive cost.
**UI application.** Size and place by consequence and frequency: generous hit areas for primary actions, screen edges as "infinite" targets, real spacing between destructive and safe buttons.
**Abuse & failure.** Abuse: a tiny, offset "decline" target beside a large "accept" — a Fitts's-law attack. Failure: giant buttons that crowd neighbours and cause mis-clicks.
**Diagnostic.** *Is the hardest-to-hit control also the one the user most wants?*

### Miller / Cowan and working memory
**Definition.** Working memory holds a small number of *chunks*, not a fixed number of items.
**Mechanism & evidence.** Miller (1956) proposed "seven, plus or minus two" as a rhetorical estimate of channel capacity; Cowan's (2001) reanalysis, with rehearsal and grouping blocked, converges on **about four chunks**. **A-grade:** capacity is small and chunk-dependent. **D-grade:** "menus must have ≤7 items." That is a misreading of a paper on absolute judgement, and it has damaged more navigation systems than it has saved.
**UI application.** Design for chunking, not counting: group a 14-field form into three named sections; let a command palette accept a fuzzy phrase; externalise state ("3 of 5 checks passing").
**Abuse & failure.** Abuse: "cognitive load" as cover for removing information users need to decide. Failure: over-chunking into many tiny steps, trading memory load for navigation load.
**Diagnostic.** *What is the user holding in their head that the interface could hold for them?*

### Tesler's law
**Definition.** Every process has irreducible complexity; it can be moved between system and user, not deleted.
**Mechanism & evidence.** Larry Tesler, mid-1980s, Xerox PARC/Apple MacApp, arguing that software should absorb complexity rather than impose it on millions of users. **B-grade** — an engineering-economic argument, not an empirical law, but almost always directionally right.
**UI application.** Absorb complexity where the system has scale: defaults, inferred values, pre-submit validation, card/IBAN formatting. Keep it visible where the user's judgement is the point: a deploy diff, a permissions matrix, an invoice breakdown.
**Abuse & failure.** Abuse: "we simplified it" as cover for removing control (hidden fees, collapsed scopes). Failure: abstraction so aggressive the user cannot predict behaviour.
**Diagnostic.** *Who pays for this complexity — one engineer once, or every user daily? And did the removed complexity inform a decision?*

### Parkinson's law
**Definition.** Work expands to fill the time available.
**Mechanism & evidence.** C. Northcote Parkinson (1955), a satirical *Economist* essay on bureaucracy. **D-grade as psychology**, **B-grade as an operational heuristic**: constraints change behaviour, but the "law" is an aphorism, not a measured effect.
**UI application.** Time-boxing and scope limits are legitimate: sprint scopes, rate limits, character counters, "generate 3 variants" rather than infinite regeneration. Use constraints to *create* decisions, not panic.
**Abuse & failure.** Abuse: fake countdowns and artificial deadlines, explicitly targeted by the EU's 2026 Digital Fairness Act proposal. Failure: real deadlines so tight they force error-prone work.
**Diagnostic.** *Is this deadline a property of the world or of my funnel?*

### Pareto principle
**Definition.** Roughly 80% of effects come from 20% of causes.
**Mechanism & evidence.** Pareto's observation about land ownership, popularised by Juran. **D-grade as a law** — a distribution-shaped heuristic that holds for some power-law phenomena and fails for others. Never quote 80/20 as if measured in your product.
**UI application.** Use it to prioritise *investigation*: find which three commands dominate sessions and make those exceptional — then measure the tail before removing it.
**Abuse & failure.** Abuse: cutting accessibility, edge cases or admin tooling because "nobody uses it." Failure: optimising the head while the long tail rots, which is how professional tools lose their best users.
**Diagnostic.** *Did I measure the distribution, and who is in the 20% I am about to ignore?*

### Occam's razor
**Definition.** Prefer the explanation or design with the fewest unnecessary assumptions.
**Mechanism & evidence.** A methodological principle, not a finding. **B-grade as craft guidance**, often misused to mean "simplest to build."
**UI application.** Remove concepts the user must learn before acting. If a flow needs a tooltip to explain why it exists, the flow is the problem.
**Abuse & failure.** Abuse: parsimony that erases necessary nuance (one "Advanced" toggle hiding safety-critical settings). Failure: simplicity that relocates complexity into the user's head.
**Diagnostic.** *Which assumption here is unverified — and can I delete it rather than decorate it?*

---

## 3. Consistency, mental models, and transfer

**Definition.** A *mental model* is a user's theory of how a system works and what happens next. *Transfer of learning* applies a model learned elsewhere. *Jakob's law*: users spend most of their time on other products and expect yours to behave like them.

**Mechanism & evidence.** Mental models trace to Craik (1943) and Johnson-Laird (1983); the operative HCI claim is that users reason by analogy and read system state poorly. Jakob's law is Nielsen's (2000) formulation — **B-grade**, an extremely well-supported designer heuristic rather than a controlled coefficient. Transfer is **A-grade** in learning science and asymmetric: positive when surface and structure match, negative when they superficially match but behave differently.

**UI application.** Follow platform and category conventions unless you have measured reason not to: ⌘K for a command palette, `Esc` to dismiss, sidebar-plus-breadcrumb hierarchy, `git`-shaped models in developer tools. When breaking a convention, preserve the *model* even if you change the surface. Linear's keyboard-first navigation works because it extends a model users already hold rather than replacing it.

**Abuse & failure mode.** **Abuse:** weaponised inconsistency — a "Cancel" that subscribes, a modal styled as a system dialog, a button dressed as a link to lower perceived commitment. **Failure:** rigid convention-following produces undifferentiated products, and internal consistency can entrench a bad model.

**Diagnostic.** *What does the user already believe before they touch this — and where does my design contradict it silently?*

---

## 4. Recognition over recall, information scent, foraging

**Definition.** *Recognition* identifies something present; *recall* retrieves it unprompted. *Information scent* is the user's estimate, from proximal cues, of whether a path will satisfy their need and what it will cost to find out.

**Mechanism & evidence.** Recognition-over-recall is Nielsen's heuristic #6 (1994) and rests on **A-grade** memory science: the cue does the retrieval work. *Information foraging theory* (Pirolli & Card, 1999) models users optimising rate of gain across "patches," choosing links by scent; it has good empirical support in web navigation and is faithfully summarised by NN/g (Budiu, 2020).

**UI application.** Make state visible rather than memorised: recents, saved views, inline validation, autocomplete, filters as chips, breadcrumbs, "you are here." In a CLI, `--help` and completion are recognition scaffolding. Scent is mostly label craft: "Billing → Invoices → Download PDF" beats "Resources → Documents."

**Abuse & failure mode.** **Abuse:** clickbait — high-scent labels that under-deliver, which teaches users to distrust every future label; also low-scent labels hiding cancellation. **Failure:** over-cueing produces noise and banner blindness; a pile of "recent" surfaces makes the product feel like an attic.

**Diagnostic.** *Could a first-time user find the next step without remembering anything from the last one — and does the label predict what is behind it?*

---

## 5. Progressive disclosure and progressive commitment

**Definition.** *Progressive disclosure* defers advanced controls to a secondary layer. *Progressive commitment* asks for a small action first and a larger one later.

**Mechanism & evidence.** Nielsen's NN/g article (2006) is canonical; the logic is **A-grade** (reduce up-front load, preserve access). Progressive *commitment* is weaker than its reputation: Freedman and Fraser's (1966) classic showed a large effect, but Beaman et al.'s (1983) meta-analysis of 120 groups concluded it is "replicable [but] weak and not nearly as robust as assumed," and later meta-analyses find it roughly equal to door-in-the-face. **C-grade.**

**UI application.** Disclosure: an "Advanced" section in a deploy form, a details panel instead of a 40-field modal, a two-step import (map columns, then preview). Commitment: let users draft before creating an account, connect a repo before choosing a plan.

**Abuse & failure mode.** **Abuse:** commitment as a trap — free trial requiring a card, cancellation behind chat; "just your email" escalating to contacts. **Failure:** disclosed-away essentials. If users open "Advanced" every visit, the disclosure boundary is wrong (Nielsen's own criterion: frequent needs belong up front).

**Diagnostic.** *At each step, does the user have more information and control — or less?*

---

## 6. Defaults, status quo, anchoring, framing, decoy, compromise

**Definition.** A *default* is the pre-selected option. *Status quo bias* favours the current state. *Anchoring* pulls judgement toward a prior number. *Framing* reverses preference by describing the same outcome as gain or loss. The *decoy* effect is a dominated third option raising a target's share; the *compromise* effect is a middle option gaining share.

**Mechanism & evidence.**
- **Defaults: A-grade, medium, heterogeneous.** Jachimowicz et al. (2019) meta-analysed 58 studies (n≈73,675): d = 0.68, with >90% unexplained heterogeneity and effects from −0.5 to 2. Defaults work best when read as *endorsement* by a trusted architect or *endowment* of the status quo. They are communication, not magic.
- **Status quo: A-grade.** Samuelson & Zeckhauser (1988); a 2021 preregistered replication supported 3 of 4 scenarios.
- **Anchoring: A-grade for deliberate numeric anchors, C for incidental.** The 2026 *Management Science* meta-analysis (2,601 effects) finds g = 0.825 with I² = 93.7%; a high-powered 2025 replication of a field study found 3.4% (95% CI −3.4% to 10%) where the original claimed 31%. Incidental priming anchors are weak or null.
- **Framing: A-grade.** Tversky & Kahneman's Asian disease problem (1981) is among the most replicated results in judgement research, though size varies with elaboration and expertise.
- **Decoy: C-grade.** Huber, Payne & Puto (1982) found 3–9 point shifts in stylised matrices; Frederick, Lee and Baskin (2014) showed the effect largely disappears with realistic stimuli and meaningful attributes. Do not build a pricing page on it.
- **Compromise: B-grade.** Simonson (1989); robust in lab choice sets, weaker in real markets with heterogeneous preferences.

**UI application.** Defaults should encode the safest or best-practice option and be visible and reversible: 2FA on for org owners, least-privilege scopes, honest monthly billing, region inferred but shown. Anchor with *true* reference values: "last month 1.2M requests" gives a schema for "this month 1.4M." Frame both sides where both are real ("saves 3 hrs/week; costs $12/seat").

**Abuse & failure mode.** **Abuse:** pre-ticked paid extras and consent (blacklisted in the EU DFA proposal); "share my data" defaults; a "was $199" never charged; decoy tiers built only to move buyers up. **Failure:** defaults convenient for you rather than correct for the user destroy trust when discovered — and they are always discovered.

**Diagnostic.** *If the default were explained explicitly, would the user keep it? If the anchor vanished, would the choice change?*

---

## 7. Loss aversion, endowment, sunk cost, scarcity, urgency

**Definition.** *Loss aversion*: losses weigh more than equivalent gains. *Endowment*: people value what they own above what they would pay. *Sunk cost*: continuing because of unrecoverable investment. *Scarcity*: limited availability raises value; *urgency* adds time pressure.

**Mechanism & evidence.**
- **Loss aversion: B-grade.** The framing asymmetry is robust; λ ≈ 2.25 is a model parameter from cumulative prospect theory (1992), not a universal constant, and Gal and Rucker (2018) argue loss aversion is often absent outside constructed reference points. Use the direction, not the coefficient.
- **Endowment: C-grade.** Kahneman, Knetsch & Thaler (1990) is canonical; Plott and Zeiler (2005) made the WTP–WTA gap vanish with training and anonymity; Fehr, Hakimov and Kübler (2015) then failed to replicate *that* disappearance. The gap is real in many settings but procedure-dependent.
- **Sunk cost: B-grade.** Arkes & Blumer (1985); a 2014 meta-analysis finds positive effects varying by decision type and magnitude.
- **Scarcity: B-grade.** Worchel, Lee & Adewole (1975), n=200: scarce cookies rated more desirable, and *becoming* scarce beat *being* scarce. Real, but small-sample and consumer-lab.

**UI application.** Legitimate uses are informational, not motivational: security ("this token grants write access to 14 repos"), migration ("2 workflows won't carry over"), billing ("82% of included quota"). Endowment is honest when you give something real to keep — a saved draft, a generated preview, a populated first-run dashboard.

**Abuse & failure mode.** **Abuse:** manufactured scarcity ("only 2 left" with infinite stock — named in the DFA proposal); countdowns that reset on reload; sunk-cost traps ("you've built 40 automations here"); cancellation framed as losing accumulated value. **Failure:** urgency fatigue — once users learn your timers are theatre, every legitimate warning loses authority.

**Diagnostic.** *Is the scarcity, deadline or loss claim true, checkable, and caused by the world rather than my funnel?*

---

## 8. Social influence: Cialdini's principles and where each turns

**Definition.** Six (later seven) principles: reciprocity, commitment/consistency, social proof, authority, liking, scarcity, unity.

**Mechanism & evidence.** **B-grade as a family** — each rests on real research, but effects are smaller and more conditional than the pop version, and several showcase studies have struggled.
- **Social proof:** Goldstein, Cialdini & Griskevicius (2008) is the showcase, but a German replication (2014) failed to reproduce the "same room" advantage and found the standard environmental message outperforming descriptive norms; a 2023 preregistered study found no significant effect. **B/C-grade.**
- **Authority:** Milgram (1963) is robust as a phenomenon, contested in interpretation (obedience vs. situated trust). In product it works through *verifiable* expertise, not costumes.
- **Reciprocity:** Regan (1971) is solid; the product version is a genuinely useful free tier, not a guilt-inducing gift.
- **Commitment/consistency:** see §5 — real but weak.
- **Liking/unity:** robust in persuasion research; "people like you use this" is ethical only when similarity is true and relevant.

**UI application.** Use proof that is *specific, similar and verifiable*: "11 of the 14 clinics in your region migrated last year," linked. Use authority as provenance: author, date, review status, changelog, security certifications with links. Reciprocity as free utility: a CLI, a calculator, a migration script.

**Abuse & failure mode.** **Abuse:** fabricated counts; invented testimonials; "Dr." with no field; borrowed logos; fake "5 people viewing"; confirmshaming ("No thanks, I like losing money"). **Failure:** proof inflation makes every number suspect, including the true ones. Watch the *negative norm* trap: advertising how many people do the bad thing increases it, as Cialdini's Petrified Forest work showed.

**Diagnostic.** *Could a sceptical user verify this claim in under a minute? If not, why is it here?*

---

## 9. Memory, time and progress: peak-end, serial position, Zeigarnik, goal-gradient

**Definition.** *Peak-end rule*: retrospective evaluation ≈ average of the most intense moment and the ending; *duration neglect*: length matters little. *Serial position*: first and last items are remembered best. *Zeigarnik*: interrupted tasks are remembered better. *Goal-gradient*: effort rises as perceived distance to a goal falls. *Endowed progress*: an unearned head start raises completion.

**Mechanism & evidence.**
- **Peak-end: B-grade.** Kahneman, Fredrickson, Schreiber & Redelmeier (1993); Redelmeier & Kahneman's colonoscopy study (1996). Robust in lab and clinic, but the cold-pressor paradigm has been criticised for demand characteristics and field effects are smaller.
- **Serial position: A-grade** in free recall (Murdock, 1962); **B-grade** as a UI claim, since interface items are recognised in place rather than free-recalled.
- **Zeigarnik: C/D — the important correction.** A 2025 meta-analysis (Ghibellini & Meier) found interrupted and completed tasks recalled at a ratio of **0.99** — no memory advantage. What survives is the **Ovsiankina effect**: the tendency to *resume* interrupted tasks. Design for resumption.
- **Goal-gradient & endowed progress: A/B-grade.** Kivetz, Urminsky & Zheng (2006) in real café data: purchase intervals shrink ~20% near reward, and a 12-stamp card with 2 free stamps beats a 10-stamp card requiring identical purchases. Nunes & Drèze (2006): ~34% vs ~19% completion in a car-wash field experiment.

**UI application.** Endings: make the last ten seconds of onboarding, deploy or cancellation calm and complete ("Done — here's what changed"). Resumption: persist drafts, show "continue where you left off," surface interrupted runs. Progress: show *proportion of remaining distance*, not raw counts; grant a head start only when true (imported data, pre-filled config).

**Abuse & failure mode.** **Abuse:** fake progress bars that jump to 90% and stall; "you're 80% done" when the remaining 20% is the hard part; "your draft will be lost" to force completion. **Failure:** progress theatre — users calibrate on your bar; lie once and every status indicator loses credibility.

**Diagnostic.** *Is this progress derived from real state, and does the ending leave the user feeling competent rather than relieved?*

---

## 10. Reward loops, streaks, and the ethical line

**Definition.** *Variable ratio reinforcement*: rewards after an unpredictable number of responses, producing high, extinction-resistant responding. *Streaks*: consecutive-day counters with loss framing for breaking the chain.

**Mechanism & evidence.** **A-grade in animals** (Ferster & Skinner, 1957); extension to complex human product use is **B/C-grade** and heavily moderated by goals. The "dopamine loop" story is **D-grade** neuroscience: dopamine neurons encode *reward prediction error* — expected versus received (Schultz, Dayan & Montague, 1997) — not pleasure, and not a loop you can reliably engineer. "Dopamine" in a design doc is a metaphor in a lab coat.

**UI application.** Ethical variable reward is uncertainty about *when genuinely useful content arrives*, not about whether you'll be punished. A refresh that shows whatever actually arrived. Streaks are defensible in intrinsically meaningful domains with a user-chosen goal (language practice, therapy exercises) and when a break is forgiven.

**Abuse & failure mode.** **Abuse:** infinite scroll with no end; autoplay; streaks that punish rest; loss-framed "streak repair" purchases; slot-machine reveals on professional data. **Failure:** compulsion substitutes for value — engagement rises, retention quality falls, and the product becomes something users resent opening. Fatal for a tool whose value is trust.

**Diagnostic.** *Would the user endorse this mechanic if I described it plainly — or feel handled?*

---

## 11. Aesthetics, first impressions, and the biases that corrupt research

**Definition.** *Aesthetic-usability effect*: attractive interfaces are judged easier to use. *Mere exposure*: repetition increases liking. *Halo effect*: one salient positive attribute spreads to unrelated judgements.

**Mechanism & evidence.**
- **Aesthetic-usability: B-grade, with a mechanism caveat.** Kurosu & Kashimura (1995) found r ≈ .59 between perceived beauty and apparent ease of use across 26 ATM layouts; Tractinsky (1997) replicated at r ≈ .83–.92; Tractinsky, Katz & Ikar (2000) found it survived use. But Preßler, Schmid & Hurtienne (CHI '23 Extended Abstracts, https://doi.org/10.1145/3544549.3585739) found that controlling for **processing fluency** drops the correlation from .79 to .34 — much of the effect may be fluency causing both. It is real; it is not evidence that the product *is* usable.
- **Mere exposure: A-grade** for liking (Zajonc, 1968; Bornstein, 1989), with the inversion that initial disliking can intensify.
- **Halo: A-grade** as a bias (Thorndike, 1920; Nisbett & Wilson, 1977).
- **"50 ms decides everything": D-grade as stated.** Lindgaard et al. (2006) is real, but the headline study used **500 ms**; the 50 ms condition had much lower *intra-user* consistency; and what is judged is **visual appeal**, not usability or trust. Lindgaard et al. (2011) confirm rapid judgements are "largely driven by visual appeal," and a 2015 *PeerJ* study found early expected-usability ratings did not predict experienced usability after use. Honest version: *visual appeal is judged fast and is sticky; it is not a proxy for quality.*
- **Colour universals: D-grade.** "Blue means trust" is not a cross-cultural law; effects are context-dependent (Elliot & Maier's colour-in-context theory). Use contrast and semantics, not symbolism.

**UI application.** Invest in visual craft because it sets a prior — then *disconfirm* the prior with usability testing. Use consistent visual language to build familiarity in complex tools. Use the halo deliberately for good: a polished empty state raises perceived quality everywhere.

**Abuse & failure mode.** **Abuse:** lipstick on a broken flow; trust-signalling with badges and padlocks that mean nothing; A/B testing "beauty" while ignoring task success. **Failure:** the effect *suppresses bug reports* — users blame themselves. That is a measurement failure disguised as a compliment.

**Diagnostic.** *Am I measuring perceived quality or actual task success? Would users still call it usable after their third failure?*

### Research biases
**Confirmation bias** (Wason, 1960) — **A-grade**: we seek confirming evidence. It appears as leading interview questions and shipping the variant you already believed in. Counter: pre-register the decision rule, assign a devil's advocate, ask what would change your mind.
**Survivorship bias** — **A-grade as a logical error** (Wald's bomber analysis): you see users who stayed, not those who churned at an uninstrumented wall. Counter: instrument abandonment, not just success.
**Hindsight bias** (Fischhoff, 1975) — **A-grade**: after launch the outcome feels inevitable, erasing the lesson. Counter: record predicted outcome and confidence before the test.
**Diagnostic.** *What evidence would falsify this conclusion, and did I look for it?*

---

## 12. Choice architecture, satisficing, decision fatigue

**Definition.** *Choice overload*: more options reduce satisfaction and delay decisions. *Satisficing*: choosing "good enough" (Simon, 1956). *Maximising*: seeking the best. *Decision fatigue*: declining decision quality after many decisions.

**Mechanism & evidence.**
- **Choice overload: C-grade.** Iyengar & Lepper's jam study (2000) is famous; Scheibehenne, Greifeneder & Todd's (2010) meta-analysis of 50 experiments (N≈5,036) found a mean effect "virtually zero," with large variance. Chernev et al. (2015) identify moderators: set complexity, task difficulty, preference uncertainty, decision goal. Overload is real *under specifiable conditions*, not as a general law.
- **Satisficing/maximising: B-grade.** Individual differences are real; the stronger claim that maximisers are unhappier is **C-grade** — the Maximisation Scale has construct-validity problems (Diab, Gillespie & Highhouse, 2008).
- **Decision fatigue / ego depletion: C/D.** The parole-decision study (Danziger et al., 2011) was challenged on case-ordering confounds, and ego depletion failed a 23-lab preregistered replication (Hagger et al., 2016; d = 0.04, 95% CI −0.07 to 0.15). Don't design around a willpower tank. Do design around **attention, interruption cost and context switching**, which are well supported.

**UI application.** Reduce *irrelevant* choice, not *meaningful* choice: opinionated presets with an escape hatch, smart defaults, comparison tables that align attributes, "good enough" recommendations. For expert tools, preserve depth — experts are where overload is weakest.

**Abuse & failure mode.** **Abuse:** hiding options to steer ("contact sales for pricing"); a single plan dressed as a choice; complexity as a moat. **Failure:** over-simplification that removes agency, or "recommended" badges that are margin-maximising.

**Diagnostic.** *Is this hard because it is genuinely complex, or because I made it hard — and would an expert want it removed?*

---

## 13. Error, action, and the gulfs

**Definition.** Norman's *gulf of execution* is the gap between intent and available action; the *gulf of evaluation* is the gap between system state and the user's ability to perceive it. *Affordances* are possible actions; *signifiers* are perceptible cues to them; *mapping* links controls to outcomes; *feedback* reports what happened; *constraints* limit error.

**Mechanism & evidence.** Hutchins, Hollan & Norman (1986); *The Design of Everyday Things* (1988/2013). **A-grade as an analytic framework** — descriptive and highly predictive of confusion, though not quantitative. Norman's later correction matters: affordances are relational (Gibson), and designers actually manipulate *signifiers*.

**UI application.** Bridge execution with command palettes, inline actions and real drop targets. Bridge evaluation with truthful state, "saved" indicators, diff previews and undo. Prevent errors structurally: disable invalid actions with a reason, constrain inputs at source, make destructive actions reversible.

**Abuse & failure mode.** **Abuse:** error prevention inverted into obstruction — a disabled cancel button, support-call-only deletion, fake system modals. **Failure:** confirmation dialogs everywhere produce dialog blindness and *increase* errors. Prefer undo for reversible actions; reserve hard stops for irreversible ones.

**Diagnostic.** *Where does intent break — before the action or after it? And is this confirmation protecting the user or protecting me?*

---

## 14. Trust: credibility, transparency, perceived risk, privacy

**Definition.** Trust is willingness to accept vulnerability based on expected competence and benevolence. *Credibility* is perceived trustworthiness plus expertise.

**Mechanism & evidence.** Fogg's Stanford work is the best anchor. Across 2,684 people evaluating live sites, "design look" appeared in **46.1%** of credibility comments — people judge credibility largely on surface cues. Prominence-Interpretation Theory (Fogg, 2002) explains why: an element affects credibility only if noticed (prominence) and interpreted (meaning), both depending on involvement, task and prior belief. **B-grade:** surface cues dominating is solid; specific "trust badges" are not validated levers.

**UI application.** Make the *basis* of trust visible and checkable: who made this, when, from what source, under what policy, with what change history. In developer tools: signed commits, provenance, audit logs, SOC 2 reports linked rather than badged, a real pricing calculator, data-residency controls showing current state. Privacy cues work when specific and actionable ("logs kept 7 days; change"), not when they are a shield icon.

**Abuse & failure mode.** **Abuse:** trust-washing — unlinked compliance badges, "bank-level security," dark-pattern consent, maximum-sharing privacy defaults (Brignull's *privacy zuckering*). **Failure:** trust theatre. Once a badge is found meaningless it contaminates every other signal, including the true ones.

**Diagnostic.** *For each trust signal: what exactly does it certify, who certified it, and can the user verify it?*

---

## 15. Motivation: SDT, Fogg, COM-B

**Definition.** *Self-Determination Theory*: behaviour is sustained by autonomy, competence and relatedness. *Fogg Behavior Model*: B = MAP — Motivation, Ability, Prompt converge. *COM-B*: Behaviour needs Capability, Opportunity, Motivation.

**Mechanism & evidence.**
- **SDT: B-grade.** The needs are well supported; the claim that *all* tangible rewards undermine intrinsic motivation is **C-grade** — Deci, Koestner & Ryan (1999) found undermining (d ≈ −0.28 to −0.40) for expected tangible rewards, while Cameron & Pierce's competing meta-analysis found effects limited to specific contingencies. Practical reading: *controlling* rewards harm; *informational* feedback helps (positive feedback d ≈ +0.33).
- **Fogg: B-grade as a heuristic**, not a validated quantitative model. Its value is diagnostic: when behaviour doesn't happen, ask which of M, A, P is missing.
- **COM-B: A-grade as a consensus framework** (Michie et al., 2011, synthesising 19 frameworks) — a structured checklist, not an equation.

**UI application.** Autonomy: reversible settings, no forced tours, exit always available. Competence: fast feedback, progressive mastery, visible skill growth, undo. Relatedness: presence, shared workspaces, review culture. Ability: fewer steps, pre-fill, integrations. Prompt: contextual, well-timed, dismissible, tied to a real goal.

**Abuse & failure mode.** **Abuse:** manufactured competence (fake streaks), manufactured relatedness (social pressure), prompts engineered as interruptions rather than assistance. **Failure:** motivating the wrong behaviour — rewarding *time in app* when the goal is *time saved*.

**Diagnostic.** *Which of capability, opportunity or motivation is actually missing — and am I adding pressure where I should remove friction?*

---

## 16. Habit formation

**Definition.** A habit is a context-cued behaviour that has become automatic. The popular *cue–routine–reward* loop is a simplification; the research version is a *context–response* association strengthened by repetition in a stable context.

**Mechanism & evidence.** Wood & Neal (2007) on cue-driven automaticity; Lally et al. (2010): median **66 days** to plateau, range 18–254, with large individual variation — Lally herself stresses the number is an average, not a target. **B-grade.** "21 days" is **D-grade folklore**, apparently from anecdotal adjustment after plastic surgery. *Implementation intentions* ("when X, I will do Y") are **A-grade**: Gollwitzer & Sheeran's (2006) meta-analysis of 94 studies found d ≈ 0.65.

**UI application.** Design for cue and context: "every Monday at 9am, review the backlog"; "after a deploy, check error rate." Surface the cue at the moment of context ("You usually run this on Fridays"). Use implementation intentions in onboarding: let users pick a trigger and a time, then honour it. Make the first repetition trivial — simple behaviours automatise faster.

**Abuse & failure mode.** **Abuse:** compulsive checking loops dressed as habits; streak-loss framing; notifications that create the cue they then satisfy. **Failure:** mistaking frequency for habit. A behaviour done daily under prompt is not automatic; remove the prompt and it stops. That is dependency, not habit — a churn risk, not a moat.

**Diagnostic.** *If I removed every prompt tomorrow, would this behaviour persist? If not, I built a trigger, not a habit.*

---

## 17. Ethics and regulation: where persuasion becomes manipulation

**Definition.** Brignull (2010) defined dark patterns as interface choices that make users do things they did not mean to do. The regulatory formulation is broader: practices that "materially distort or impair" free and informed decisions.

**Mechanism & evidence.** Brignull's twelve: trick questions, sneak into basket, roach motel, privacy zuckering, price comparison prevention, misdirection, hidden costs, bait and switch, confirmshaming, disguised ads, forced continuity, friend spam. Gray et al. (2018) collapsed these into five strategies — nagging, obstruction, sneaking, interface interference, forced action. Mathur et al. (2019) found 1,818 dark-pattern instances across ~53,000 product pages on 11k shopping sites. Luguri & Strahilevitz (2021) found aggressive patterns raise immediate compliance but also later regret and backlash — the business case is weaker than it looks.

**The regulatory floor (late 2026).**
- **EU DSA, Article 25** (applicable since 17 Feb 2024) bars platform interfaces that "deceive or manipulate" or "materially distort or impair" free and informed decisions. Recital 67 names non-neutral prominence, repeated prompts after a decision, and cancellation harder than sign-up; Art. 25(3) flags exactly those three.
- **EU Digital Fairness Act — proposal, 11 Nov 2026** (COM(2026) 1100). Would replace the UCPD with a regulation, add a general B2C dark-pattern ban (Art. 10) and a blacklist (Annex I, Part III) covering false scarcity/popularity, pre-selected paid extras, fake notifications and disproportionately difficult refusal or change. Also targets addictive design and subscription traps. *A proposal, not law — but the clearest signal of enforcement direction.*
- **GDPR Art. 7(3):** withdrawing consent must be as easy as giving it. **Art. 25:** protection by design and by default.
- **US FTC:** the 2024 "click-to-cancel" Negative Option Rule was **vacated in full on 8 July 2025** (*Custom Communications v. FTC*, No. 24-3137) on procedural grounds — but ROSCA, FTC Act §5 and state automatic-renewal laws still apply, and further rulemaking is signalled. The vacatur is not permission.

**Consent and cancellation.** Consent must be affirmative, specific, informed, unbundled, and as easy to refuse as to give. Cancellation must be *symmetric*: same channel, comparable effort, no retention gauntlet. The test is mechanical — count clicks, fields and channels on each side.

**Diagnostic.** *If this screen were shown to the user on a slide with the mechanism labelled, would they consent? If not, it is a dark pattern regardless of legality.*

---

## 18. Quick reference

| Principle | Evidence | Apply when | Avoid when | Metric |
|---|---|---|---|---|
| System 1 / fluency | A / C | Reducing parse cost; building perceived quality | Fluency would disguise a weak claim | Time-to-first-action; comprehension errors |
| Hick's law | A lab / C UI | Equiprobable, unfamiliar, simultaneous choices | Options differ in probability, or user is expert | Decision time; backtrack rate |
| Fitts's law | A | Sizing frequent or destructive targets | Target size used to steer consent | Mis-click rate; time to target |
| Working memory (Cowan) | A | Chunking forms, externalising state | Enforcing "≤7 items" as a rule | Form abandonment; error per field |
| Tesler's law | B | Absorbing complexity at scale | Hiding complexity that informs a decision | Support tickets; settings churn |
| Jakob's law / mental models | B | Convention reduces learning cost | Convention entrenches a bad model | Time to first success; help views |
| Recognition over recall | A | Surfacing state, recents, autocomplete | Cueing so densely it becomes noise | Repeat-task time; retrieval failures |
| Information scent | B | Navigation labels, search results | Clickbait labels that under-deliver | Back-button rate; query refinement |
| Progressive disclosure | A | Rare or advanced controls | Hiding frequent essentials | "Advanced" open rate; task success |
| Progressive commitment | C | Genuine value before asking | Each step reduces the user's exit | Completion vs. regret; cancellation effort |
| Defaults | A (hetero.) | Best or safest option is clear | Default serves you, not the user | Retention at 30 days; opt-out rate |
| Status quo bias | A | Reducing switching anxiety honestly | Exploiting inertia | Migration completion; reversal rate |
| Anchoring | A / C | True reference values for context | Fake "was" prices | Price sensitivity; refund rate |
| Framing | A | Presenting both real gain and real loss | One-sided framing of equal outcomes | Choice distribution; comprehension |
| Decoy / compromise | C / B | Structuring genuinely comparable tiers | Manufacturing a fake middle | Tier mix; post-purchase regret |
| Loss aversion | B | Security, migration, quota warnings | Threatening a loss that isn't real | Dismissal rate; trust score |
| Endowment | C | Giving real, keepable value first | Locking in data to raise exit cost | Export rate; churn sentiment |
| Sunk cost | B | — (defensive) | "You've invested so much" retention | Reactivation after lapse |
| Scarcity / urgency | B | True, checkable limits | Manufactured limits or resetting timers | Conversion vs. refunds/complaints |
| Social proof | B / C | Specific, similar, verifiable evidence | Fake counts or irrelevant crowds | Conversion; verification clicks |
| Authority | B | Linked provenance and credentials | Borrowed logos, costume expertise | Trust survey; report rate |
| Reciprocity | B | Genuinely useful free utility | Guilt-framed "gift" | Free→paid conversion; sentiment |
| Commitment / consistency | C | Small real commitments to a user goal | Escalating asks with hidden cost | Step-through; regret |
| Peak-end | B | Designing endings of flows | Faking a good ending over a bad process | End-of-flow CSAT; 7-day recall |
| Serial position | A / B | Ordering lists and summaries | Assuming it governs on-screen scanning | Recall of key items |
| Zeigarnik | D / B | Supporting resumption of interrupted work | "Unfinished tasks haunt memory" claims | Draft resume rate |
| Goal-gradient / endowed progress | A / B | Real progress toward a real goal | Fake progress or unearned starts | Completion rate; time-to-complete |
| Variable reward | B / C | Uncertainty about content, not punishment | Compulsion loops without a user goal | Session length vs. stated regret |
| Aesthetic-usability | B | Setting a quality prior | Using polish to suppress bug reports | SUS vs. task success; defect reports |
| Mere exposure / halo | A | Familiarity in complex tools | Assuming liking equals usability | Repeat usage; blind-test ratings |
| Choice overload | C | Simplifying genuinely complex sets | Removing expert choice | Decision time; satisfaction; opt-out |
| Satisficing | B | "Good enough" presets with an escape hatch | Hiding the optimal option | Preset acceptance; override rate |
| Decision fatigue | C / D | Reducing interruption and context switching | Designing around a "willpower tank" | Error rate by session position |
| Gulfs / signifiers | A (frame) | Diagnosing confusion | Confirmation dialogs for reversible acts | Error rate; undo usage |
| Credibility (P-I theory) | B | Making trust checkable | Badge theatre | Trust survey; verification clicks |
| SDT | B | Autonomy, competence, relatedness | Controlling rewards for creative work | Intrinsic motivation; quality |
| Fogg / COM-B | B (heuristic) | Diagnosing why a behaviour fails | Treating as predictive equations | Funnel-step diagnostics |
| Habit formation | B | Cue-context repetition | Streak dependency dressed as habit | Behaviour after prompts removed |
| Implementation intentions | A | Onboarding with a chosen trigger | Vague "set a goal" prompts | Follow-through at 2 and 6 weeks |

---

## 19. Dark pattern red flags checklist

One "yes" is a question; three is a pattern.

**Asymmetry**
- [ ] Is the desired action visually dominant *and* the alternative suppressed (grey text, tiny link, low contrast)?
- [ ] Does exit need more clicks, fields, channels or time than entry?
- [ ] Is cancellation phone/chat-only when signup was one click?
- [ ] Does declining require reading more carefully than accepting?

**Dishonesty**
- [ ] Is any scarcity, countdown, viewer count or stock claim unverifiable or reset on reload?
- [ ] Is a "was" price one that was never charged?
- [ ] Is a testimonial, logo, certification or review unlinked or fabricated?
- [ ] Does the copy imply a benefit the product does not deliver?

**Pressure**
- [ ] Does the flow shame the user for declining ("No thanks, I like paying more")?
- [ ] Does it manufacture urgency for infinite supply?
- [ ] Does it use prior investment as a threat ("you'll lose everything")?
- [ ] Are prompts repeated after the user has already decided?

**Concealment**
- [ ] Are material costs, renewal terms or data uses revealed only at the last step?
- [ ] Is a paid extra pre-selected or added via a side path?
- [ ] Is a question worded so a quick skim yields the opposite answer?
- [ ] Is the privacy default the most sharing-permissive option?

**Coercion**
- [ ] Is a feature gated behind a permission it doesn't need?
- [ ] Is account deletion impossible without contacting support?
- [ ] Must the user accept marketing to use the core product?
- [ ] Is the "free" tier designed to humiliate rather than limit?

**Measurement**
- [ ] Are we tracking only conversion, not refunds, complaints, regret or trust?
- [ ] Would a 30-day-later survey show users are glad they did this?

---

## 20. The ethical persuasion decision rule

A technique may be used only if **all five** hold:

1. **Truth.** Every factual claim — scarcity, count, deadline, testimonial, price, risk — is true, current and checkable.
2. **Symmetry.** Accepting and declining cost comparable clicks, time, channels and clarity. Exit is as easy as entry.
3. **Reversibility.** The user can undo, export, downgrade or leave without penalty beyond the terms they agreed to.
4. **Endorsement.** Shown the mechanism plainly ("we pre-selected annual because most teams choose it"), the user would still choose it. If it only works hidden, it fails.
5. **Interest alignment.** The behaviour serves a goal the *user* holds, not only a metric the *business* holds. When they conflict, the user's goal wins — or the technique is not used.

**Procedure.**
1. Name the principle ("loss framing").
2. Name the mechanism and its evidence grade. If C or D, it may not justify anything — only be tested as a hypothesis with a guardrail metric.
3. Apply the five conditions. Any failure means do not ship.
4. Choose the *least potent sufficient* technique. If a clear label works, skip urgency; if a default works, skip the modal.
5. Pre-register the guardrail: refunds, cancellations, complaints, trust score, 30-day regret. A lift that raises any of these is not a win.
6. Re-check quarterly. Dark patterns accumulate by drift, not decision — each looked reasonable alone.

**One-line test.** *Would I be comfortable if this exact screen, mechanism annotated, were published next to my name?* If the answer needs a qualifier, the design needs one fewer trick.

---

## References

**Foundations.** Kahneman, *Thinking, Fast and Slow* (2011) · Reber, Schwarz & Winkielman (2004), *PSPR* 8(4) https://doi.org/10.1207/s15327957pspr0804_3 · Miller (1956), *Psych. Review* 63(2) · Cowan (2001), *BBS* 24(1) https://doi.org/10.1017/S0140525X01003922

**Laws & interaction.** Hick (1952), *QJEP* 4(1) · Fitts (1954), *JEP* 47(6) · Yablonski, *Laws of UX*, Tesler's law https://lawsofux.com/articles/2024/teslers-law/ · Nielsen (2000), Jakob's law https://www.nngroup.com/videos/jakobs-law-internet-ux · Nielsen (2006), progressive disclosure https://www.nngroup.com/articles/progressive-disclosure/ · Budiu (2020), information scent https://www.nngroup.com/articles/information-scent · Budiu (2024), recognition vs recall https://www.nngroup.com/articles/recognition-and-recall · Pirolli & Card (1999), *Psych. Review* 106(4) https://doi.org/10.1037/0033-295X.106.4.643 · Hutchins, Hollan & Norman (1986), *User Centered System Design* · Norman (2008), signifiers https://jnd.org/signifiers-not-affordances/ · NN/g (2018), the two gulfs https://www.nngroup.com/articles/two-ux-gulfs-evaluation-execution

**Judgement & choice.** Tversky & Kahneman (1974), *Science* 185(4157) · Tversky & Kahneman (1981), *Science* 211(4481) · Kahneman & Tversky (1979), *Econometrica* 47(2) · Gal & Rucker (2018), *JCP* 28(3) · Jachimowicz et al. (2019), *Behavioural Public Policy* 3(2) https://doi.org/10.1017/bpp.2018.43 · Samuelson & Zeckhauser (1988), *JRU* 1(1) · Xiao et al. (2021), *Meta-Psychology* 5 https://doi.org/10.15626/MP.2020.2470 · "Fifty Years of Anchoring Effects" (2026), *Management Science* https://doi.org/10.1287/mnsc.2023.03238 · Li (2025), *Economic Inquiry* https://doi.org/10.1111/ecin.13279 · Huber, Payne & Puto (1982), *JCR* 9(1) · Frederick, Lee & Baskin (2014), *JMR* 51(4) · Simonson (1989), *JCR* 16(2) · Kahneman, Knetsch & Thaler (1990), *JPE* 98(6) · Plott & Zeiler (2005), *AER* 95(3) · Fehr, Hakimov & Kübler (2015), WZB SP II 2015-204 · Arkes & Blumer (1985), *OBHDP* 35(1) · Worchel, Lee & Adewole (1975), *JPSP* 32(5) · Scheibehenne, Greifeneder & Todd (2010), *JCR* 37(3) https://doi.org/10.1086/651235 · Chernev, Böckenholt & Goodman (2015), *JCP* 25(2) · Simon (1956), *Psych. Review* 63(2) · Schwartz et al. (2002), *JPSP* 83(5) · Hagger et al. (2016), *PPS* 11(4) https://doi.org/10.1177/1745691616652873

**Social influence.** Cialdini, *Influence* (1984/2021) · Goldstein, Cialdini & Griskevicius (2008), *JCR* 35(3) · Bohner & Schlüter (2014), *PLOS ONE* 9(8) https://doi.org/10.1371/journal.pone.0104086 · Ekelund & Bergquist (2023), *PLOS ONE* 18(12) https://doi.org/10.1371/journal.pone.0289602 · Freedman & Fraser (1966), *JPSP* 4(2) · Beaman et al. (1983), *PSPB* 9(2) · Milgram (1963), *JASP* 67(4) · Regan (1971), *JESP* 7(6)

**Time, memory, progress.** Kahneman, Fredrickson, Schreiber & Redelmeier (1993), *Psych. Science* 4(6) · Fredrickson & Kahneman (1993), *JPSP* 65(1) · Murdock (1962), *JEP* 64(5) · Ghibellini & Meier (2025), *HSSC* https://doi.org/10.1057/s41599-025-05000-w · Kivetz, Urminsky & Zheng (2006), *JMR* 43(1) · Nunes & Drèze (2006), *JCR* 32(4) · Ferster & Skinner (1957), *Schedules of Reinforcement* · Schultz, Dayan & Montague (1997), *Science* 275(5306)

**Aesthetics, trust, bias.** Kurosu & Kashimura (1995), *CHI '95* · Tractinsky (1997), *CHI '97* · Tractinsky, Katz & Ikar (2000), *IwC* 13(2) · "Processing fluency reduces the aesthetic-usability effect" (2023), *CHI EA* https://doi.org/10.1145/3544549.3585739 · Lindgaard et al. (2006), *BIT* 25(2) · Lindgaard et al. (2011), *TOCHI* 18(1) · Zajonc (1968), *JPSP* 9(2) · Nisbett & Wilson (1977), *JPSP* 35(4) · Wason (1960), *QJEP* 12(3) · Fischhoff (1975), *JEP:HPP* 1(3) · Fogg et al. (2003), *DUX '03* · Fogg (2002), P-I Theory https://credibility.stanford.edu/pdf/p-iTheory_Fogg_Oct02.pdf

**Motivation & habit.** Deci, Koestner & Ryan (1999), *Psych. Bulletin* 125(6) · Ryan & Deci (2000), *CEP* 25 · Fogg (2009), https://behaviordesign.stanford.edu/fogg-behavior-model · Michie, van Stralen & West (2011), *Implementation Science* 6:42 · Lally et al. (2010), *EJSP* 40(6) · Gollwitzer & Sheeran (2006), *Adv. Exp. Soc. Psych.* 38 · Wood & Neal (2007), *Psych. Review* 114(4)

**Dark patterns & regulation.** Brignull (2010), https://deceptive.design/ · Gray et al. (2018), *CHI '18* · Mathur et al. (2019), *CSCW* https://doi.org/10.1145/3359183 · Luguri & Strahilevitz (2021), *JLA* 13(1) · EU DSA Art. 25 & Recital 67 https://eu-digital-services-act.com/Digital_Services_Act_Article_25.html · European Commission (2026), Digital Fairness Act proposal, COM(2026) 1100 https://commission.europa.eu/law/law-topic/consumer-protection-law/digital-fairness-act_en · GDPR Art. 7(3), 25 · *Custom Communications v. FTC*, No. 24-3137 (8th Cir. 2025) · FTC https://www.ftc.gov/
