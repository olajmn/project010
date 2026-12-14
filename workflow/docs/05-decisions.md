# 05 — Decisions

A log of what was decided, and why. Entries are added, never rewritten: each one describes the project as it was on its date, old code paths included.

## Template

**Decision:**
**Date:**
**Alternatives considered:**
**Why this choice:**
**Reversible?**

## 1. 2026-08-20 — Replace the Yes/Still working on it/No/Goal complete buttons with a classified free-text note

**Alternatives considered:** keep the four buttons as the only signal (note stays a footnote); let the LLM classify the free-text note into an outcome; a deterministic phrase-matcher, same approach as `backend/timeperiod.py`'s `resolve_duration()` (at the time this was written, that logic still lived in `goal_to_plan.py` as `_resolve_duration()` — both since renamed/moved).
**Why this choice:** the goal was to stop requiring what actually happened to be mapped onto one of four fixed boxes before writing anything, while explicitly keeping that decision away from an LLM — classifying true/false from ambiguous text is the same kind of guess that produced this project's hallucination findings, just one step earlier in the pipeline. `backend/outcome_classifier.py` recognizes a growing list of known phrases per outcome (no model call) and returns `None` for anything it doesn't recognize; app.py's `/feedback` route treats `None` the same as an explicit "still working on it" — a safe check-in, never a guess toward the two outcomes that change state (done -> replan, goal_done -> permanent). Built as its own module specifically so the phrase lists can grow from real usage without touching app.py or goal_to_plan.py.
**Trade-off:** phrasing the classifier doesn't recognize (e.g. "I sent 2 of 4 applications") gets treated as a no-op check-in even when it actually contains real signal — safe, but the note itself is currently the only place that nuance is preserved (it's not lost, just not acted on automatically).
**Reversible?** Yes — `classify_outcome()` is a single pure function; reverting to explicit buttons or swapping in an LLM-based classifier both are localized changes, not a redesign.

## 2. 2026-08-18 — LLM backend: Ollama (local) instead of Anthropic Claude

**Alternatives considered:** Anthropic Claude API (`claude-opus-5`), a
local model via Ollama.
**Why:** The Anthropic key that was set was invalid, and a completely free/keyless option was worth exploring while learning. Ollama runs locally, no key or internet required.
**Trade-off:** `llama3.1:8b` is weaker at reasoning/planning than Claude Opus 5. Both SDKs (`ollama`, `anthropic`) are kept installed in `requirements.txt`, so switching to Claude later is a small code change, see [[03-architecture]].
**Reversible?** Yes, trivially.

## 3. 2026-08-18 — Project language: English (code and docs)

**Why:** Standard practice, makes the whole project (code + documentation) easier to share/open up later. See `../CONVENTIONS.md`.
**Reversible?** Yes, but costly to change once the project grows.

## 4. 2026-08-18 — Isolated Python virtual environment (`.venv/`)

**Why:** The machine has two competing Python 3.14 installations that caused confusion about where packages get installed. A project-local venv solves this permanently and is standard practice anyway.
**Reversible?** Yes.

## 5. 2026-08-18 — Storage: local plaintext JSON, history not overwrite

**Alternatives considered:** overwrite a single "current plan" file, keep full history, use a real database.
**Why:** "Memory" is a named differentiator in [[01-research]] — an agent that forgets the previous plan the moment a new goal is set isn't better than a todo app. A real database is overkill before the hypothesis is validated, so we start with an append-only JSON history file.
**Privacy trade-off (explicit, revisit later):** the file is unencrypted on disk. Acceptable for a single-user local MVP on a personal machine. Two mitigations applied now: `data/` is git-ignored (goals/plans must never end up in a public repo even after the code itself is), and this decision is logged so it isn't forgotten once the project has multiple users or lives in the cloud — at that point this needs encryption at rest, proper auth, and a real privacy policy.
**Reversible?** Yes — swapping JSON for a database later doesn't change the rest of the architecture (see [[03-architecture]]).

## 6. 2026-08-18 — Reframe: the agent is the product, not a planner app

**Why:** Planning is one capability the agent uses, not the product itself. Reframes the hypothesis as testing a continuous loop (goal → plan → action → feedback → replan → memory), not a one-time plan generator. Arrived at independently in a parallel ChatGPT discussion — treated as a useful consistency check. See `06-development` § Hypothesis, Refined framing.
**Reversible?** Yes — doesn't change any code, only framing/priorities.

## 7. 2026-08-18 — Testing takes priority over further ideation

**Why:** A lot of time went into exploring what the project *could* become (memory architecture, cloud, web UI, aggregation, multi-device). None of that is needed to test the core hypothesis. Decision: finish Prototype 0.1 (the feedback/replan loop) and test on the project owner first, before any further scope expansion. See [[02-product]] § Testing philosophy.
**Reversible?** Yes, but the point is specifically to resist reversing it prematurely.

## 8. 2026-08-18 — Static HTML view (`backend/view.py`) for personal use only

**Why:** the user thinks visually, not abstractly — raw JSON/terminal text makes it hard to follow what the agent is actually doing. This is explicitly a personal debugging/orientation tool, not the product's frontend — no server, no JS, regenerated on demand from `data/plans.json`. Does not contradict "testing over further ideation" (see above) because it isn't a feature, it's a way to see existing data.
**Reversible?** Yes, trivially — delete the file, nothing else depends on it.

## 9. 2026-08-18 — Cleanup pass: fixed correctness/reuse issues, skipped premature efficiency optimization

**Ran `/code-review` + `/simplify` (4 parallel angles) on `backend/`.** Fixed: `today.py` crash on legacy string-format plans (now normalized once in `storage.py`, not special-cased per caller), unvalidated LLM JSON output (schema now checked in `goal_to_plan.py` against a single `PLAN_KEYS` definition), `data/plans.json` corruption risk on a crashed write (now an atomic temp-file+rename), missing-field crashes in the Flask routes, unescaped HTML in the hand-built history page (replaced with a Jinja template — autoescaped, same as the rest of the app), duplicated CSS/HTML-building logic between `view.py` and `app.py`.

**Skipped:** the efficiency agent's finding that every save/read does a full read-and-rewrite of `plans.json` (O(n) per operation). Fixing this properly means changing the storage format (e.g. append-only JSONL) — real behavior change for real cost, at a scale (single user, ~10 records, human click speed) where the cost is negligible. Matches the already-documented "JSON is sufficient for MVP, don't over-engineer" stance in [[03-architecture]] § Architectural principles. Revisit only if history size or request volume actually becomes a problem.
**Reversible?** Yes.

## 10. 2026-08-20 — Built an auto-generated architecture diagram anyway, kept outside `backend/`

**Alternatives considered:** keep the architecture diagram fully hand-maintained (matches "don't build it before it's needed" — this log's own recurring principle); build a code-to-diagram generator now.
**Why this choice:** built specifically in response to the overengineering concern above, with a specific future intent — lift it out of this repo later as an external tool/capability the agent itself could call on (see `06-development` § Parking Lot, "Tools / APIs the agent can use"). Built as `tools/architecture_mapper/` (see its own README.md), not inside `backend/`: it only uses Python's `ast` module on the target source, imports nothing from `backend`, and knows nothing project-specific — a deliberate boundary so it stays extractable intact.
**Trade-off:** it's a second thing to maintain, and it only ever describes the NOW section (functions/imports it can see in code) — it has no way to represent `docs/03-architecture.md`'s VISION section, so `docs/03-architecture.drawio` stays hand-maintained as the full source of truth; the generator's output (`tools/architecture_mapper/output/`, git-ignored) is a cross-check, not a replacement.
**Reversible?** Yes — it's fully self-contained in one folder with no inbound or outbound imports to the rest of the project, by design.

## 11. 2026-08-19 — Write goals in English, don't switch LLM backend yet

**Alternatives considered:** keep writing goals in Norwegian and accept the failures, switch to Claude API now, write goals in English.
**Why:** Norwegian goal text causes severe, reproducible hallucination in `llama3.1:8b` (entire responses disconnected from the actual goal — see `06-development` § Experiments, 2026-08-19). English phrasing of the identical goal produced grounded, sensible answers. Writing goals in English sidesteps the failure immediately, at zero cost, and doesn't block starting the real usage test that's been the priority all evening.
**Trade-off:** the user thinks/writes naturally in Norwegian; this is a real, felt friction, not a free workaround.
**Reversible?** Yes, trivially — revisit switching to Claude (better multilingual handling) if English-only friction becomes a real problem, per the already-logged Ollama-vs-Claude decision above.

## 12. 2026-08-21 — Don't recognize bare 4-digit clock times ("1400")

**Alternatives considered:** recognize a bare 4-digit number as a 24-hour clock time whenever it's a plausible time (0000-2359); require a signal word first ("kl 1400"/"at 1400"); don't recognize it at all, only colon-separated ("14:00") and 12-hour ("2pm"/"1 o'clock") forms.
**Why this choice:** a bare number carries no signal of its own — "1500kr" (a price), for example, is indistinguishable from "1500" the clock time without reading the surrounding text, and the same ambiguity applies to quantities ("1400 meter", "1400 kalorier") and years. This is the same shape of risk `_matched_month_name()` already found and fixed ("I may go" silently resolving to next May) — a bare match doesn't fail honestly here, it confidently states a wrong answer, which is worse than not recognizing it at all. `"14:00"` (colon) and `"2pm"`/`"1 o'clock"` (explicit suffix) stay recognized because both carry their own unambiguous signal; nothing else does.
**Trade-off:** "kl 1400" (a real, common way to write a time, especially in Norwegian/military notation) stays unrecognized — "given, not parsed/verified by code" — rather than risk a wrong answer dressed up as a right one.
**Reversible?** Yes — if this turns out to matter enough in real use, the signal-word option ("kl"/"at" + 4 digits) is the safer middle ground to revisit, not the bare-number option.

## 13. 2026-08-21 — Remove YEAR_FRACTIONS ("half a year"/"quarter of a year")

**Alternatives considered:** keep `YEAR_FRACTIONS` as-is (4th entry in `_FRACTION_TABLES` alongside hour/minute/day); keep the table but drop it from recognition; remove it entirely.
**Why this choice:** questioned whether the whole named-fraction mechanism ("half an hour" etc., alongside the already-working numeric `DURATION_LENGTH_RE`) was worth its cost at all — concluded it earns its place for hour/minute/day because that's genuinely how people phrase those durations in speech ("half an hour" more than "30 minutes"), but year didn't clear the same bar: `MONTH_NAMES` (section 2) already names a year's parts, and a *span* like "half a year" resolving to "6 months from now" wasn't judged to add real value over just writing "6 months" (already handled by `DURATION_LENGTH_RE`).
**Trade-off:** "half a year"/"quarter of a year" now fall through to "given, not parsed/verified by code" instead of resolving — an honest answer, not a wrong one, just a narrower one than before.
**Reversible?** Yes, trivially — re-add `YEAR_FRACTIONS` to `time_segments.py`, put "year" back in `NAMED_FRACTION_RE`'s alternation and `_FRACTION_TABLES`, and re-add the `_add_months()` branch `_named_fraction_end()` used to have for it.

## 14. 2026-08-22 — Not moving to SQL; future personal knowledge base gets RAG, not a database

**Alternatives considered:** migrate `data/plans.json` to SQL now; migrate to SQL once the project grows into a multi-domain/"advanced" agent; use SQL as the retrieval mechanism for a future personal knowledge base (user-supplied documents the agent can draw on).
**Why this choice:** SQL earns its cost (schema, migrations, an opaque binary file instead of a readable one) when data is large AND the access pattern needs real relational queries (joins, multi-criteria filtering) or concurrent writers — none of which this project has: one user, one machine, ~100 records, and every actual lookup so far ("latest record for this goal_id", "group by active/completed") is already a plain, fast Python scan. This also runs directly against the project's own Data Ownership principle ([[03-architecture]] § Architectural principles) — a human-readable file the user can open and inspect without the app — which a SQL file doesn't give up easily. Separately, discussed extending the agent to multiple life-domains (health/work/finance) reasoning about each other — concluded that's a context-passed-to-the-prompt problem (a `domain` field + a short cross-domain summary handed to the model), not a JOIN, so it doesn't move the SQL calculus either. Separately again, discussed a future personal knowledge base (user-supplied documents, e.g. "text files with documented science") — concluded that's a RAG (Retrieval-Augmented Generation) problem, retrieved by embedding similarity, not exact-match SQL querying — see [[03-architecture]] § Knowledge for the sketched design (flat file of chunk+vector pairs, Ollama embeddings, brute-force similarity search — no vector database either, for the same "simplest thing that works at this scale" reasoning).
**Trade-off:** none of this is free forever — the doc above names the concrete trigger for each piece (felt query complexity for goals/plans, felt brute-force search slowness for the knowledge base) rather than a timeline, on purpose: revisit when the trigger is real, not on a schedule.
**Reversible?** Yes — nothing built tonight commits to a storage format that would need un-migrating; this is a decision about what to build next, not a lock-in.

## 15. 2026-08-18 — Local-first architecture for multi-device sync, not blockchain

**Alternatives considered:** blockchain-based consensus for multi-device sync; a conventional server-owns-the-data model; local-first architecture with end-to-end encryption.
**Why this choice:** the actual problem is two-fold — (1) a new device should be able to get the full agent back (history, context) via just a password/key, without the server operator being able to read the data, and (2) no single company should be able to lock the user out of or control access to their own data. Blockchain solves consensus among mutually-distrusting *strangers* via a public ledger — the wrong tool here both because "public" is the opposite of private, and because the actual problem is ownership/lock-out, not consensus. End-to-end encryption (the Bitwarden/1Password/Signal pattern — key derived locally from password, only the encrypted blob ever uploaded, server never sees plaintext) solves (1). Local-first (a device the user owns always holds a complete copy, data stays in an open format, any sync server is a replaceable relay never the owner of the truth) solves (2).
**Trade-off:** requires a real backend + account system to build at all — not an MVP concern, tracked in `06-development` § Parking Lot.
**Reversible?** Yes — the project is already 100% local-first today by construction (no server exists yet); this is a design goal to preserve when sync is eventually added, not a commitment already built.

## 16. 2026-08-24 — Faculty categorization: reuse, understanding, and Infrastructure as a separate category

**Alternatives considered:** treat any broadly reused code as a Faculty; treat any code with a plausible conceptual name as a Faculty; or require a module to be both genuinely reusable and represent a capability through which the agent understands or interprets something.
**Why this choice:** a Faculty is not simply a reusable module, nor is it a conceptual label for a topic. It is a reusable capability through which the agent can understand or interpret something.

This creates a distinction between Domains and Faculties:

- A **Domain** is an area of responsibility or subject matter the system operates on.
- A **Faculty** is a reusable capability for understanding or interpreting something within or across those areas.
- A Faculty does not need to exist for every Domain. It should emerge when a capability proves genuinely reusable, rather than being predetermined as part of the architecture.
- **Infrastructure** is shared technical machinery that may be widely reused but does not itself represent something the agent understands.

Time provides the first concrete example. Time is a Domain because the system operates on durations, timeframes, dates and deadlines. Temporal understanding is a Faculty because it provides the reusable capability to interpret temporal expressions and durations. The two are related, but they are not the same thing.

The same principle explains why `store/data_persistence.py` (was `infrastructure/…`) is Infrastructure-category rather than a Faculty. It is reused broadly by every Domain, but it does not understand what the data represents — it only stores and retrieves it.

Similarly, `outcome_classifier.py` is not currently a Faculty merely because it shares a deterministic phrase-matching *pattern* with `foundation/time/time_logic/phrase_matching.py`. It is currently specific to Goal's feedback flow and has not demonstrated reuse as a general agent capability.

The rule is therefore not "reused code = Faculty." The question is: does this represent a genuinely reusable capability through which the agent understands or interprets something? If not, it should not be elevated to Faculty status merely because it has a good name or is technically reusable.

Also decided the same day: `world/` remains separate from `foundation/`. World represents live external information and services; foundation represents the agent's own reusable understanding and capabilities. They may both sit outside immediate reasoning, but they serve fundamentally different purposes.
**Reversible?** Yes — these are architectural categorization principles rather than load-bearing implementation decisions. A module can be reclassified or moved later without requiring a redesign.

## 17. 2026-08-26 — Represent Vision as a separate, lightweight id+text store, not a hierarchy

**Alternatives considered:** duplicate the Vision's text directly onto every Goal record that shares it (no separate store, no id); a fully relational structure (a Vision "owns" its Goals, cascading updates/deletes, parent-child constraints); a separate, lightweight store (`data/visions.json`, `{id, text}`) with Goal records carrying an optional `vision_id` reference.
**Why this choice:** duplicating text was rejected for the same reason Goal identity itself moved off free-text matching years ago in this project's own history (see the 2026-08-20 decision on `goal_id`) — two goals with independently-typed, slightly different vision wording would silently fork into two visions instead of sharing one, the exact bug that decision already fixed once. A full relational structure was rejected as solving a problem that doesn't exist yet: [[03-architecture]] already discussed extending the agent to "multiple life-domains reasoning about each other" (decision #14 above) and concluded that should be a context-passed-to-the-prompt problem, not a JOIN — a Vision doesn't need to cascade anything, own anything, or enforce referential integrity beyond "does this id exist." The chosen shape — a small separate store plus an optional foreign-key-style id — is exactly the pattern `goal_id` itself already uses, applied to a second, much smaller identity.
**Trade-off:** no editing or deleting an existing Vision yet (create-only) — a typo in a Vision's text has to be lived with or a new one created, until real usage shows whether that's worth building. No Vision text is supplied to the LLM yet either — `generate_plan()`/`replan()` both ignore `vision_id` completely; the relationship, if ever built, is meant to stay "Vision contextualizes Goals," never "Vision generates Goals" (see [[03-architecture]] § Vision).
**Reversible?** Yes — `save_vision()`/`load_visions()`/`get_vision()` are three small, pure functions in `data_persistence.py`; moving to a richer structure later (or dropping Vision entirely) touches an optional field and a handful of call sites, not a schema migration.

## 18. 2026-08-30 — Remove `docs/03-architecture.drawio`; supersede decision #10's "full source of truth" framing

**Alternatives considered:** keep `03-architecture.drawio` hand-maintained alongside the new `04-current-state.md` diagram (two visual artifacts describing overlapping ground); keep it only for the VISION material NOW can't show; remove it and rely on `04-current-state.md` § Visual Overview for current structure, with `03-architecture.md` § 6 (Long-Term Architecture) covering VISION in prose/ASCII form instead.
**Why this choice:** `tools/architecture_mapper/` (the auto-generated cross-check decision #10 describes) was already removed as an unneeded experiment. With it gone, `03-architecture.drawio` had no cross-check and had drifted into the same problem `04-current-state.md`'s intro already warns about for prose — a second, separately-maintained description of the system that goes stale unless actively kept in sync. `04-current-state.md` is now a single combined document (Mermaid diagram + written structure), built and verified against the actual code rather than hand-drawn, and is the file every other doc already points to for "what's true right now."
**Why decision #10 no longer applies:** decision #10 said `03-architecture.drawio` "stays hand-maintained as the full source of truth" for both VISION and NOW, precisely because the auto-generated cross-check "only ever describes the NOW section." That reasoning depended on the auto-generated cross-check existing. It doesn't anymore, and NOW now has its own maintained diagram in `04-current-state.md` instead. Decision #10's own text is left unchanged, as history — this entry supersedes its conclusion, not its record of what was true on 2026-08-20.
**Trade-off:** VISION (§ 6 of `03-architecture.md`, the not-yet-built long-term system) has no diagram of its own anymore, only the existing ASCII sketch. Acceptable — nothing there is built yet, so there is no current structure to keep a second diagram in sync with.
**Reversible?** Yes — nothing about `04-current-state.md`'s diagram depends on `03-architecture.drawio` not existing; a VISION-specific diagram could be added back later if § 6 ever gets built out enough to need one.

## 19. 2026-09-04 — Rename PLAN_KEYS: one_year/one_month/this_week/this_hour/this_minute/right_now → year/month/week/hour/minute/now

**Alternatives considered:** keep the original names; rename only the broadest slot (`one_year`); make PLAN_KEYS dynamic/generated instead of a fixed tuple.
**Why this choice:** the old names mixed two different things under one vocabulary - literal/deictic time expressions (`one_year`, `this_week`, `right_now`) and the actual role each key plays: a plan-record time level, not a promise about the real span it covers. That mismatch became a concrete problem once a goal's own resolved duration could exceed a level's literal name - a 5-year goal's broadest relevant horizon was still called `one_year`. `year`/`month`/`week`/`hour`/`minute`/`now` name the levels themselves; the actual temporal semantics and concrete durations remain entirely `foundation/time`'s job (`resolve_duration()`/`describe_duration()`/`resolve_span()`), unchanged by this rename. `today` was left as-is - already a plain level name, not a literal or deictic expression needing correction. This also supersedes `06-development`'s 2026-08-26 entry, which kept `right_now`/`PLAN_KEYS` unchanged specifically because renaming them "would be a real migration for a purely cosmetic gain" - the motivation here is semantic correctness, not cosmetics, and the migration itself is now done (see Trade-off).
**Trade-off:** none identified - `_HORIZON_LENGTH_THRESHOLDS` and `broadest_relevant_horizon()`'s fill/null logic are unchanged in behavior, only in the strings they use. Existing `data/plans.json` records (saved under the old names) are remapped on load via `data_persistence._LEGACY_HORIZON_KEY_RENAMES`, so no stored plan content was lost or needs a manual migration step.
**Reversible?** Yes - `_LEGACY_HORIZON_KEY_RENAMES` could be reversed the same way it was added; no data was deleted, only remapped on read.

## 20. 2026-09-05 — Classify Math as a Faculty; refine decision #16's Faculty criterion to include fundamental reasoning domains

**Alternatives considered:** classify `backend/foundation/math.py` as Infrastructure (parallel to `data_persistence.py`'s "doesn't understand what the data represents" reasoning); leave it unclassified/informal until real cross-system reuse is demonstrated, per decision #16's literal wording; classify it as a Faculty now, on the grounds that it represents a fundamental reasoning domain rather than interpretation of ambiguous input.
**Why this choice:** decision #16 defined a Faculty as "a reusable capability for understanding or interpreting something," illustrated entirely through Time's role interpreting *ambiguous natural-language* temporal expressions ("this weekend" → a date). That framing left an open question decision #16 didn't need to answer at the time: is resolving ambiguous input the defining trait of a Faculty, or one example of a broader thing - a fundamental, independently-existing domain of reasoning the agent can operate within? Math clarifies this: `add`/`subtract`/`multiply`/`divide` don't interpret ambiguous text the way `phrase_matching.py` does - every input is already unambiguous - but Math represents the same kind of thing Temporal understanding does at a different layer: a basic domain of reasoning (quantitative, not temporal) the agent needs a deterministic, non-guessed capability for, the same "code decides, the model is told" principle Time already established. Math and Time are therefore both Faculties for the same underlying reason - fundamental reasoning domains the agent operates within - not because Math independently cleared decision #16's original "interprets ambiguous input" bar on its own terms.
**Why decision #16 isn't reversed, only refined:** its core three-way distinction - Faculty (understands/interprets) vs. Infrastructure (stores/transports, doesn't understand what the data represents) vs. Domain (subject matter operated on) - stands exactly as decided. What's added is that "understanding" is not limited to resolving ambiguous natural-language input; a fundamental, independently-existing reasoning domain (temporal, quantitative) also qualifies, whether or not any single primitive operation within it is itself ambiguous to resolve. `data_persistence.py` is still Infrastructure by the same original test - it still doesn't understand what the data it stores means. Unlike Time, Math has no paired Domain - nothing yet treats standalone quantities as first-class records the system operates on.
**Trade-off:** the Faculty bar is now somewhat less strict than decision #16's original wording literally implied - a future addition could try to claim Faculty status by analogy to "fundamental reasoning domain" without demonstrated reuse. Mitigated by decision #16's still-standing warning against creating a Faculty "purely as a conceptual category" - a candidate still has to be a genuine, independently-existing domain of reasoning, not just a plausible label, and this refinement doesn't relax that.
**Reversible?** Yes - a documentation/categorization decision, not a code dependency. `backend/foundation/math.py` stays a single flat file regardless (see docs/03-architecture.md § Math) - reclassifying it as Infrastructure later would mean editing docs, not code.

## 21. 2026-09-09 — Swap local model: llama3.1:8b → qwen3.5:9b (Q4_K_M), same runtime and boundary

**Alternatives considered:** keep `llama3.1:8b`; move to a hosted API model; switch to Qwen3.5-9B via a different local runtime (MLX) instead of staying on Ollama.
**Why this choice:** `qwen3.5:9b` is available directly from the Ollama library at a 4-bit (Q4_K_M) quantization (6.6GB) — no new runtime, no new model format handling, and no change to `backend/llm_client.py`'s `send_message()` interface, which already treats the concrete model as a one-line `MODEL` constant no caller depends on. MLX was considered (native to Apple Silicon) but rejected for now: Ollama already runs this exact model well on this machine (M3 Pro, 18GB), and Ollama's own MLX-backed tag (`qwen3.5:9b-mlx`, 8.9GB) is larger on disk/memory for no demonstrated benefit here — see `03-architecture.md` § Architectural principles, "Start simple." This is a development/testing choice, not a permanent architecture decision — the model is expected to change again.
**Trade-off:** `qwen3.5:9b` is a multimodal (text+image) model used here in text-only mode — unused capability, not a cost. Slightly larger on disk than `llama3.1:8b` (6.6GB vs 4.9GB); comparable memory headroom on this machine (see `04-current-state.md`).
**Reversible?** Yes, trivially — the model name is a single constant (`MODEL` in `backend/llm_client.py`); no caller of `send_message()` knows or needs to know which model is behind it.

## 22. 2026-09-14 — Ask a zoom's depth verdict in its own model call, separately from producing the level

**Alternatives considered:** one call deciding both whether a step needs breaking down and what its children are (the shape tried first); one call forbidden to decline, with stopping decided by code or left entirely to the user's choice of what to click; a deterministic rule (step count, duration, tree depth) deciding when to stop.
**Why this choice:** the one-call version was measured, not assumed, and it failed in a specific way — given a response schema where "no children" was valid, the model always took the cheap branch, returning empty for all five test steps including a 2-year "climb Mount Everest". Asked to do nothing but judge (`zoom.py`'s `is_too_coarse()`), the same model was unanimous and correct on five of seven cases; separately, when forbidden to stop, it decomposed well. It can do either job and collapses when one call has to do both. A deterministic rule was rejected on the precedent already set for step count (no entry of its own here — recorded in `04-current-state.md` § 8 and `calendar.py`'s own docstring): whether an Action can be projected from a step is a contextual judgment about resolution, not arithmetic, and the previous attempt to make this kind of call by formula (`step_count()`) had to be deleted for collapsing to a constant.
**Note on the apparent conflict:** `calendar.py` deliberately went the other way, folding two calls into one, because a separate structure call measurably destabilized the content call that *consumed* its output. That reasoning doesn't reach here — the verdict only gates whether the second call happens, and passes it nothing — so this is not a reversal of that decision. Both are recorded in `04-current-state.md` § 8 side by side for that reason.
**Trade-off:** two model calls per zoom instead of one, so every level costs roughly twice the latency; on the local model this is several seconds per click, which is also why `GET /api/tree` exists rather than rebuilding a tree on every page visit. The verdict is also least reliable at the deepest levels — "open the document and write the first paragraph", `planning-model.md` § Structural axis's own example of an Action, was called too coarse twice in three. Tolerable because no step is ever force-expanded: the cost is a zoom offered that shouldn't have been, not a wrong tree.
**Reversible?** Yes — `zoom_into()` is the only composition point, and collapsing back to one call means deleting `is_too_coarse()` and giving `children_of()`'s schema an empty-list branch again. Nothing persists either call's result on the Steps scratch tree (see `04-current-state.md` § 5); Goal `plan.progression` zoom-write is still unbuilt (#24).

## 23. 2026-09-17 — Global Ollama temperature 0.2 on every `send_message()` call

**Alternatives considered:** leave Ollama's default (~0.8); set temperature per caller (Voice higher, Decide/Fill/progression lower); omit the option and rely on prompts alone.
**Why this choice:** all model traffic already passes through `backend/llm_client.py`. Default sampling was producing inventiveness where the agent needs discipline (Voice claiming work already done; Decide ignoring an explicit "1 month"; fragile week-day JSON shapes). One low dial (`TEMPERATURE = 0.2`) for Voice, Describe, llm3, and Planning keeps the boundary honest — callers do not each invent a sampling policy. Same "one place to change the model" reasoning as decision #21's `MODEL` constant.
**Trade-off:** Voice may sound slightly flatter; if naturalness becomes a real product need, a second optional argument on `send_message()` can raise temperature for Voice only without scattering defaults elsewhere.
**Reversible?** Yes — change or remove `TEMPERATURE` in `client.py`; no persisted data depends on it.

## 24. 2026-09-17 — Shadow WHAT progression (`plan.progression`) beside legacy calendar steps; Active prefers it

**Alternatives considered:** keep calendar `plan.steps` / `PLAN_KEYS` as the only plan structure; replace them in one rewrite with recursive Steps; build progression only in the Steps workbench until later.
**Why this choice:** `planning-model.md` already treats Progression (WHAT) and Time (WHEN) as separate axes; runtime had mixed them (week candles as step count). Minting a shallow Step tree via `construct_progression.py` on Decide=PLAN, stored as `plan.progression`, lets Active show a real WHAT list without deleting legacy Fill/`generate_structure` yet. `to_planning_node()` prefers progression when present, else falls back to `plan.steps`. Calendar fill soft-fails without blocking progression. Matches the agreed "shadow first" migration — dual paths visible in `TODO.md` P3 until zoom writes into progression and legacy structure can be demoted.
**Trade-off:** two structures can exist on one record; replan still regenerates `PLAN_KEYS` and carries both trees forward unchanged. (Zoom-into-progression and user +/- beads were added the same day — see [[04-current-state]]; this entry's "zoom not built" line is stale.)
**Reversible?** Yes — stop writing `progression`, or ignore it in manifestation; old records without the field already fall back to legacy steps / surface only.

## 25. 2026-09-17 — Product direction: Project / mental-map workspace; user steers; Goal engine remains for now

**Decision:** Treat the product as a **Project** workspace whose job is a **mental map** (Start → waypoints → End), not an agent that finishes a plan or teaches. The **user steers** the line (chat + click; named beads via +/-); the agent **proposes** (one question or one concrete suggestion) and does not dump a syllabus. **Time is optional** for co-building and for progression zoom — not the gate and not the spine. Primary UI home is **Projects** (`/` → `projects.html`); Active stays as legacy. Persistence may keep `goal_id` / Goal records until a later rename; language and prompts migrate first.

**Date:** 2026-09-17

**Alternatives considered:** stay a Goal/execution planner that mints full progressions on PLAN; require timeframe before any structure; chat-only or click-only editing of the map; rename storage/`goal_id` in the same breath as the UI shell.

**Why this choice:** Live tests showed both failure modes of the old feel — agent dumps a middle, or interrogates forever — while the wanted experience was co-building a map of *the user's* landmarks (e.g. school, first project). Teaching and schedules can be outsourced; the app orients. A Projects shell and user +/- beads already express that; Decide/Fill/prompts still speak Goal and still auto-mint on PLAN — so the direction is settled here, and implementation is a staged migration (thin slice: prompts + UI copy first; `02-product` / IDs later). See `TODO.md` Active 23 / Queue 23 and [[04-current-state]] § 5.

**Trade-off:** dual vocabulary (Project UI, Goal engine) until migration catches up; auto-`construct_progression` on PLAN still fights "user steers" until that path is narrowed. Zoom children can still feel like worksheets — map-vs-teaching is a prompt/product rule, not fully enforced in code. Dual paths must stay **named** in root `TODO.md` § Parallel paths (anti-mess rule) so the base does not grow a second undocumented planner.

**Reversible?** Yes at the product layer — drop Projects, restore Active-as-home, re-emphasize timeframe gates — without deleting `plan.progression`. Storage rename is independent and can wait or never happen.

## 26. 2026-09-19 — Orient the codebase as visual / do / data (inventory first, no mass move)

**Decision:** Treat **visual / do / data** as the standing orientation for where new code belongs and how cleanup is judged. **Visual** = `app/ui/` (DOM, SVG, layout, page chrome). **Do** = `app/backend/` plus entry wiring (`server.py` / `cli.py`) — `backend/project/` (was `planning/`), `backend/agent/` (Voice, Describe, Node 3, manifestation), faculties, model boundary. **Data** = `backend/store/data_persistence.py` and `data/*.json` — store and load only.

**Date:** 2026-09-19

**Alternatives considered:** reorganize `project/engine/` into WHAT/WHEN packages immediately; invent new top-level packages outside `ui/` / `backend/` / `data`; keep organizing only by creation date or by Goal-era subfolders without stating the three buckets.

**Why this choice:** Top level already roughly matches the three buckets; the real muddle is **inside do**, especially `project/engine/` (Decide, calendar structure, WHAT progression, outline import, prompts in one folder). Naming the buckets stops “where does this go?” drift and supports later splits without a premature mass move mid-migration ([[05-decisions]] #25 / `TODO.md` Active 23). Inventory lives in [[04-current-state]] § 2.iv–v.

**Trade-off:** ~~`plan/` stays mixed on disk until a later move~~ — addressed 2026-09-20: WHAT in `panes/canvas/`; Decide/Fill in `engine/judgment/`; calendar dual in `engine/time/`; redundant `engine/plan/` folder removed. `projects.ts` remains a thick visual orchestrator for shell/chat (map visual gathered under `ui/src/map/` as of 2026-09-19) — chat split still flagged for a later round.

**Reversible?** Yes — the buckets are orientation, not a new runtime layer. Drop or refine the wording in docs without touching imports.

## 27. 2026-09-19 — Goal history on disk as JSONL (`plans.jsonl`)

**Decision:** Store goal/plan history as **JSON Lines** (`data/plans.jsonl` — one JSON object per line) instead of one JSON array (`data/plans.json`). `save_plan()` appends a line; in-place edits (`stamp_map_focus`) still rewrite the file atomically. A leftover `plans.json` array is migrated once on first load (written to `plans.jsonl`, original renamed `plans.json.bak`).

**Date:** 2026-09-19

**Alternatives considered:** keep the array file; split one file per goal; separate map storage from history; full event-sourcing (small events, not snapshots).

**Why this choice:** History had grown large enough that a single pretty-printed array was hard to open and costly to rewrite on every save. JSONL keeps the same snapshot semantics, makes append cheap, and stays greppable line-by-line. Per-goal files and map-out-of-band can wait.

**Trade-off:** Reads still load the whole history into memory (same as before). Append is not crash-atomic the way a full temp+rename rewrite is — a torn last line is possible if the process dies mid-append; rare for this single-user local MVP.

**Reversible?** Yes — convert JSONL back to a JSON array with a one-off script; call sites still go through `load_history()` / `save_plan()`.

## 28. 2026-09-19 — Vocabulary: Planning/Goal/map → Project/panes/engine

**Decision:** Treat older **Planning / Goal / map / plan-folder** wording as labels for today's **Project** capability and its layout: capability = Project (`backend/project/`); product unit = Project (wire: `project_id` / `/api/projects`, deprecated `goal_id` / `/api/goals` — #29); WHAT progression = canvas (`project/panes/canvas/`); Decide–Fill motor = engine (`project/engine/judgment/` + `time/`, not a capability; `planner.py` is a facade); UI home = Projects. Canonical table lives in [[04-current-state]] § Vocabulary. Dated history (`06-development`, older entries here) keeps old words on purpose.

**Date:** 2026-09-19

**Alternatives considered:** rewrite all historical docs to say Project; rename store/API in the same pass; leave dual vocabulary without a single map.

**Why this choice:** Knowledge about Decide, WHAT trees, and feedback still applies; only the capability *name* and folder layout changed. One Rosetta table stops re-asking "is Planning still the capability?" without a mass rewrite or a premature `goal_id` migration (#25 storage rename still open).

**Trade-off:** Readers still see "Goal" and `"planning"` in wire paths and llm3 until those renames land. Speculation in `concepts.md` may keep Goal/Plan language.

**Reversible?** Yes — update or drop the 04 table; no runtime dependency.

## 29. 2026-09-20 — Wire identity: `project_id` / `/api/projects`

**Decision:** Persist and expose project identity as **`project_id`**. Primary HTTP surface is **`/api/projects…`**. JSONL on load promotes legacy `goal_id` → `project_id` and rewrites the file when needed. llm3 returns `"project"` (accepts legacy `"planning"`). Display-text field `goal` and most Python symbol names (`create_goal`, `ChatFocus.goal_id`, …) stay for a follow-up.

**Date:** 2026-09-20

**Alternatives considered:** big-bang rename of every Python symbol and the `goal` text field in the same pass; permanent dual keys on disk; skip API alias and break old bookmarks.

**Why this choice:** Phase A product feel was already settled (#25); wire rename was the parked Phase B in `goal-to-project-migration`. Compatibility layer let UI and disk move together without a multi-day symbol sweep.

**Trade-off:** Internal Python still says “goal” in many places; display field `goal` is still the title string.

**Follow-up (same day):** `/api/goals…` handlers and the response `goal_id` mirror were removed — wire is `project_id` / `/api/projects` only. Disk still promotes legacy `goal_id` on load.

**Reversible?** Disk normalize-on-load remains; restoring `/api/goals` would be a deliberate re-add, not a flip of a switch.

## 30. 2026-09-20 — Simulated users as `id#N` (Vision → User wire)

**Decision:** Treat the former Vision store as **simulated users** for multi-user prototyping. Product label: **`id#N`** (N = simulated user id). Active user is chosen from the Projects **sidebar** (`idMenu` / `activeUser`) and remembered in `localStorage`. The sidebar project list is filtered to `sim_user_id === active user`; new projects from Projects are created with that `sim_user_id`; creating a user can claim unassigned projects. Global `project_id` minting is unchanged (sidebar shows local `#1…n` as display only). Chat stays in the same workspace shell.

**Date:** 2026-09-20

**Alternatives considered:** rename the link to stub `user_id` immediately (collides with `DEFAULT_USER_ID` on every plan record); wallet/client product names; scoped project ids in the same pass; keep `vision_id` forever.

**Why this choice:** Same optional FK pattern as before, but named for the multi-user simulation. `sim_user_id` avoids colliding with the existing stub operator `user_id` (= `DEFAULT_USER_ID`). Hard cut in `app/` (UI is the only client); one-shot disk promote `visions.json` → `users.json` and `vision_id` → `sim_user_id`.

**Trade-off:** Stub `user_id` still always `DEFAULT_USER_ID` (auth deferred). Unassigned projects (`sim_user_id` null) are hidden from the sidebar until claimed under a user.

**Follow-up (same day):** Backend + UI hard cut done — store `users.json`, API `/api/users`, `POST /api/projects/<id>/user` body `{sim_user_id}`, planner `set_project_user` / `archive_user`. Stub `user_id` unchanged. UI display label shortened to `id#N`. Later same day: ID management moved from a center topbar tab/panel to the Projects **sidebar brand + in-flow menu** (`sidebar/idMenu.ts`); local list ordinals `#1…n (#project_id)` via `projectListOrder.ts` (display only).

**Follow-up (2026-09-26):** Sidebar brand is **Accounts** (was Manager). Seat display is a custom name + quiet **`account#N`**. UI paths renamed from Manager/id menu → `panes/create/accounts/` (`panel.ts`, `accountCard.ts`, `brandButton.ts`), `user/activeAccount.ts`, `css/…/accountsPanel.css`. Account create/rename/delete live in Settings → Directory; sidebar lists seats + projects + project `+` only.

**Follow-up (2026-09-26, accounts store):** Disk/API renamed to match product — `accounts_persistence.py`, `data/accounts.json`, `/api/accounts` (legacy `users.json` / `visions.json` promoted on load). Project FK stays `sim_user_id`; stub operator `user_id` unchanged.

**Follow-up (2026-09-26, Archive):** Settings → **Archive** lists soft-archived accounts and cancelled/completed projects. Restore un-archives (accounts) or clears `cancelled` (projects). Permanent delete removes the account record or the `data/projects/{id}/` folder. Directory still only soft-archives accounts. A deleted account leaves a tombstone in `data/accounts.json` (`{id, user_id, deleted, deleted_at}`) so its id is never reused — closed projects keep `sim_user_id`, and a reused id would hand them to an unrelated new account. Restoring a project whose account was deleted brings it back unassigned (`sim_user_id` null). Global `project_id` is still `max + 1`, so deleting the newest project frees its id; per-account `account_n` is never reused (high-water mark on the account).


**Follow-up (2026-09-26, sticky mint):** Per-account project chrome uses sticky **`account_n`** on `current.json` (minted in `save_plan`; filled lazily in `load_current` when missing). High-water **`account_n_hi`** on the user record so deletes/moves never reuse a number — no full projects scan on reload. Map bead and Copy-as-ASCII show `#N` from `account_n`. Directory shows **Local #** + **Global ID** (`project_id`). A move to another account gets that account’s next mint. Wire identity remains global `project_id`.

**Reversible?** Promote is one-way on disk once rewritten; restoring Vision copy would be a deliberate rename, not a flip of a switch.

## 31. 2026-09-20 — Remove free conversation (Conversation / CLI / Node 3)

**Decision:** Delete the free-conversation product path. Projects-scoped chat (`POST /api/projects/<id>/feedback` → `take_turn`) is the only chat. Removed: Conversation page (`index.html` / `main.ts`), `/api/message`, `/api/chat-focus`, `cli.py`, `agent/process_turn.py`, `agent/llm3/`. Keep Voice, Describe, manifestation. Mint `start_session()` once from `backend.api.state` on HTTP process start (Log → Sessions).

**Date:** 2026-09-20

**Alternatives considered:** keep CLI + `process_turn` as a lab; keep `/api/message` without the UI.

**Why this choice:** Product home is already Projects with a known `project_id`. A parallel “guess which project” path (Node 3 stub + ChatFocus) duplicated entry and made topic-continuity a standing defect. Removing it clarifies what the app is.

**Trade-off:** No stdin CLI for small-talk→plan experiments; no capability-routing stub for a second capability until one is real.

**Reversible?** Would require restoring deleted modules and routes from git history.

## 32. 2026-09-25 — Chat owns its roles; `backend/agent/` removed

**Decision:** Move Voice and Describe from `backend/agent/llm_roles/` to `backend/project/panes/chat/llm_roles/`, and `translate_nodes.py` to `backend/project/panes/canvas/`. Delete `backend/agent/`. Inside chat, split interaction (`send.py`, `history.py`, `chart/`) from what Voice is given to know (`context/map_labels.py`, `context/recent_chat.py`). Supersedes the `backend/agent/` placement in #26's **Do** list.

**Date:** 2026-09-25

**Alternatives considered:** keep `backend/agent/llm_roles/` as shared roles and gather only the chat flow under `panes/chat/`; put `translate_nodes.py` under chat.

**Why this choice:** Project chat is the only caller of Voice and Describe since free conversation and Node 3 were removed (#31). A top-level `agent/` folder implied a layer above Project that no longer exists. `translate_nodes.py`'s main job is the map tree the UI draws (`api/views.py`), so it sits with the map; chat imports its one-line `surface_text()` from canvas, as it already imports `edit_map`.

**Trade-off:** A second capability that needs Voice or Describe would have to move them out again to a shared home.

**Reversible?** Yes — a file move plus import updates.

## 33. 2026-09-25 — Talk is one plain chat call (Voice and Describe removed)

**Decision:** Replace Talk's Describe → Voice pipeline with one plain chat call: `chat/talk.py` sends `context/messages.py`'s conversation (a short system text with the project name, every map label, and the selected node's path; then earlier Talk turns as real user/assistant messages; then the note) through a new `llm_client.send_chat()`. Delete `chat/llm_roles/` (Voice, Describe, `roles.md`) and `chat/context/recent_chat.py`. Chat folders: `talk.py` (one Send), `context/` (what the model is given), `conversation/` (what the user sees: thread + talk chart). A focused structure request still mints children, now with a fixed "Added under …" reply instead of a Voice call. Partly supersedes #32 (which had just moved the roles under chat).

**Date:** 2026-09-25

**Alternatives considered:** keep Voice and only stop calling Describe; feed Describe's output into Voice; loosen Voice's prompt but keep the two-role split.

**Why this choice:** Describe's output had no consumer once Node 3 was removed (#31) — one model call per message, discarded. Voice's prompt ("one or two short sentences", "never invent", no purpose inference) plus a 12-line / 400-character chat block was the main cause of shallow replies. A plain chat with the map and the real conversation answers from the same facts with far less code. The understand → choose → act → speak design in [[03-architecture]] is unchanged as the target architecture; Talk today simply does not implement it, since no reasoning or capability-choice step exists to sit between the roles.

**Trade-off:** Talk no longer follows the Node 1 / Node 2 split. Replies are longer and less constrained; the only guard kept is that the model sees labels, not file contents. Turns about different nodes now share one conversation (tagged `[about: <node>]`) instead of being kept apart. When a reasoning step is built, the roles return with a real job.

**Follow-up (same day):** chat names made literal so the folder reads without background: `talk.py` → `reply.py` (`reply()`), `context/` → `model_input/` (`messages.py` → `build_prompt.py`, `map_labels.py` → `map_as_text.py`), `conversation/` → `screen/` (`history.py` → `chat_thread.py`, `chart/talk_tree.py` → `talk_chart.py`). `translate_nodes.py` (#32) was split by its only users: `to_planning_node()` → `api/views.py`, `surface_text()` → `chat/screen/chat_thread.py`; the project view's unused `surface` field was dropped.

**Reversible?** Yes — the removed files are in git history; `reply()` returns the same `{record, reply}` the route already used.

## 34. 2026-09-25 — Remove the Module Library code

**Decision:** Delete `backend/module_library/` (`interpret`, `hypothesize`, `critique`, `reason`, `synthesize`). Keep its design in [[03-architecture]] Part 2 § 2.ii. Reverses the earlier "stays built but unwired until a concrete Node need demonstrates it" position.

**Date:** 2026-09-25

**Alternatives considered:** keep it parked, unwired, as before.

**Why this choice:** Nothing ever imported it. The Modules were building blocks for Node reasoning steps; after #31 (no Node 3) and #33 (Talk is one plain chat call), no reasoning step exists or is planned for this stage, so there is no caller in sight. Keeping it cost reader attention — one more folder to understand — for no behavior.

**Trade-off:** A future reasoning step would rebuild or restore the Modules instead of finding them ready.

**Reversible?** Yes — `git checkout <commit> -- app/backend/module_library` restores it unchanged.

## 35. 2026-09-25 — Replace Sessions with an activity log

**Decision:** Remove Sessions (`store/session.py`, `data/sessions.json`, `GET /api/sessions`, `api/state.py`). Settings → Logs shows an activity log instead: `api/activity_log.py` `activity_log()` (first written in `api/screen_data.py`, split into its own file the same day) via `GET /api/log` — every saved change across projects, newest first (last 200), labeled Created / Chat / Map / Owner / Cancelled from each record's `feedback`. Nothing new is recorded; the log reads `plans.jsonl`.

**Date:** 2026-09-25

**Alternatives considered:** keep Sessions and wire `api/state.py` from `server.py` so they record again; remove Sessions without a replacement.

**Why this choice:** A Session meant a server process start — five restarts in an hour were five Sessions, a server left running for days was one — so it never described use of the app. It had also silently stopped: `api/state.py`, its only caller, was never imported, and the Logs page showed a five-day-old record as "Current". Every chat turn and map change is already a timestamped record, so a log of real activity needs no new storage.

**Trade-off:** Renames overwrite the name in place and do not appear in the log. Kinds are read from `feedback` text, so a new kind of saved change needs a label added in `_log_kind()`. What a "visit" is, if the agent later needs one, stays open (`TODO.md` Queue 27).

**Reversible?** Yes — the removed files are in git history.

## 36. 2026-09-25 — A project's saved lines are its timeline

**Decision:** Treat a project's lines in `data/plans.jsonl` as its timeline, and make that record complete and unambiguous. From now on every line's `created_at` is UTC with an offset (`now_utc()`); every line names what happened in a fixed `event` field (`created`, `chat`, `node_added`, `renamed`, `archived`, …); chat lines also store `sent_at` (when the message was sent, before the model replied); a rename appends a line instead of overwriting the name; archiving an id stamps `archived_at`. `backend/project/timeline.py` reads the lines back as events for Settings → Logs and `GET /api/projects/<id>/timeline`; chat messages carry their time to the screen.

**Date:** 2026-09-25

**Alternatives considered:** a separate event file next to `plans.jsonl`; converting existing lines to the new shape.

**Why this choice:** Every change already appended a timestamped line, so the history existed — it had gaps (renames overwrote, local times without a zone, one time for message and reply) and its "what happened" was free text. Closing those gaps in the same file keeps one source of truth. A complete timeline is what the current state of a project adds up to — the same role `docs/04-current-state.md` plays for this codebase — and is the base for giving the chat's model a project status later (TODO 33/34).

**Trade-off:** Old lines stay as they are: local times without a zone, no `event` (named from their text by `event_name()`), no rename history before this date. Each line still stores a full copy of the map, so the file grows with every change.

**Reversible?** Yes for the code; lines written in the new shape keep their extra fields.

## 37. 2026-09-25 — A computed Status replaces the talk chart; the user and the model read the same text

**Decision:** Replace the talk chart above the chat with a **Status** panel: a short summary of where the project stands (name, owner, last change, map size, top level, recent map work, last topic) and its history newest first, with similar events grouped ("Added 12 nodes under X", "Chat · 6 messages about …"). `backend/project/status/` computes it from the timeline (#36) — no model, nothing saved. The chat's model gets the same status as plain text in its system message, marked as fact; the chat is conversation.

**Date:** 2026-09-25

**Alternatives considered:** keep the talk chart and add Status as a second tab; a status written by the model; showing the status as another node tree.

**Why this choice:** The talk chart was an experiment and duplicated the map's tree form. A timeline is a sequence, so text fits it. A computed status cannot disagree with the saved lines, which is what lets it be treated as fact; a model-written one would be a second source that could be wrong. Showing the model's own context to the user means that when the agent says something odd, the user can see what it was working from. The status plays the role for the model that `docs/04-current-state.md` plays for a coding session: its way of seeing the project, which the map is for the user.

**Trade-off:** The status only knows what was saved as a change; facts stated in the chat are not in it (TODO 34). The talk chart's one unique view — which conversation grew out of which — is gone. The model's text puts the day on every history line: with the day only as a heading, the model placed yesterday's changes under today.

**Reversible?** Yes — the talk chart is in git history.

## 38. 2026-09-25 — Project history file is `projects.jsonl`

**Decision:** Rename the on-disk project history from `data/plans.jsonl` to `data/projects.jsonl`. `store/data_persistence.py` reads and writes `PROJECTS_FILE`; a leftover `plans.jsonl` is renamed into place on first load; a still-older `plans.json` array migrates to `projects.jsonl` the same way as before (#27).

**Date:** 2026-09-25

**Alternatives considered:** keep the `plans.jsonl` filename; invent a new name unrelated to the product noun (`history.jsonl`, `timeline.jsonl`).

**Why this choice:** The product unit is a project, and every line is a project snapshot — "plans" named an older Goal/Plan model that no longer matches the Map + Talk surface. Matching the file to `project_id` / Projects avoids a stale noun in the one place developers look for the data.

**Trade-off:** Old backups and docs that mention `plans.jsonl` stay historically accurate; only the live path changes. Code that hard-coded the old path outside this store would break — none does.

**Reversible?** Yes — rename the file back and restore the constant.

## 39. 2026-09-25 — One history file per project

**Decision:** Store each project's append-only history as its own JSONL file under `data/projects/{id}.jsonl`. `store/data_persistence.py` appends and rewrites per project; `load_project_history()` reads one file; `load_history()` scans the directory. A leftover combined `projects.jsonl` (or older `plans.jsonl` / `plans.json`) is split once on first load and renamed `*.bak`.

**Date:** 2026-09-25

**Alternatives considered:** keep one combined `projects.jsonl`; name files by project title; put each project in a subdirectory with multiple files.

**Why this choice:** The product unit is a project, and the developer already wants a per-project tape in Logs. One file per id matches that intuition, avoids rewriting every project's lines when one changes, and makes `get_history_for_project` a single-file read. `{id}.jsonl` stays stable when the display name changes.

**Trade-off:** Listing every project or building the mixed activity log scans the directory. A combined backup may still sit as `projects.jsonl.bak` after migration.

**Reversible?** Yes — concatenate the files back into one jsonl and restore the old constant (git history has the prior store).


## 40. 2026-09-25 — Project/Map/Talk naming (`goal` → `name`, API paths)

**Decision:** Rename the project display field `goal` → `name` on disk and on the wire (`ProjectView.name`). On load, promote legacy `goal` → `name` and rewrite the project file (same pattern as `goal_id` → `project_id`). Rename Goal-era Python symbols to Project/Map/Talk language (`cancel_project`, `get_latest_for_project` / `get_history_for_project`, `add_map_node` / `remove_map_node` / `suggest_map_children` / import helpers). Change HTTP paths together: `/progression` → `/map`, `/zoom/<pN>` → `/suggest/<pN>`, `/feedback` → `/chat`. Leave the nested tree field `plan.progression` and event names unchanged this round.

**Date:** 2026-09-25

**Alternatives considered:** keep `goal` on disk and only rename UI labels; rename `plan.progression` in the same pass; keep old API path aliases forever.

**Why this choice:** The product language is Project / Map / Talk. Keeping `goal` and `/feedback`/`/zoom`/`/progression` in live code forced a constant translation tax. Promoting on load matches how `project_id` was introduced (#29). Renaming API paths in one pass with `api.ts` avoids a half-migrated client. Nested `plan.progression` and event names stay for a later pass (Item 12); the store shape moved to current+events in #41.

**Trade-off:** Old bookmarks or external clients hitting `/feedback` etc. break; only this app's UI talks to these routes today. Docs that quote old paths in dated history stay as written.

**Reversible?** Yes — reverse the promote, restore symbols/paths from git; disk lines already rewritten to `name` would need a reverse promote.

## 41. 2026-09-26 — Current SoT + slim events tape (model A)

**Decision:** Per project under `data/projects/{id}/`, keep **`current.json`** as the source of truth for map and chat, and **`events.jsonl`** as a slim change tape for Status and Logs. Every save updates current and appends one event without embedding the full map. Do **not** rebuild current by replaying events in v1. Legacy `data/projects/{id}.jsonl` snapshot lines migrate once (last line → current; each line → slim event with `surface` when needed); leftover combined `projects.jsonl` / `plans.jsonl` / `plans.json` still split into the same folder shape.

**Date:** 2026-09-26

**Alternatives considered:** keep full-snapshot jsonl per change (#39); full event-sourcing with a replay engine that rebuilds current from events alone; AI-written commit messages on every event.

**Why this choice:** Matches the product metaphor — current ≈ what is true now; events ≈ the log of what happened. Map/chat need the tree; Status/Logs need the tape. Two cheap writes avoid growing fat snapshot files without inventing a git-style replay machine yet.

**Trade-off:** Current and events can drift if a future writer updates only one; v1 keeps them in one `save_plan()` path. Chat thread rebuilds from events via stored `surface` (or mechanical text), not from full plans on the tape.

**Reversible?** Yes — concatenate current+events back into snapshot lines, or restore `{id}.jsonl` from git/backups.


## 42. 2026-09-26 — Model brief package (`backend/model/`)

**Decision:** Gather everything that turns project data into what an external LLM is told into `backend/model/`: `client.py` (the wire — formerly `llm_client.py`) and `brief/` (Talk, Suggest, Read map prompts + packing — formerly `chat/model_input/` and prompt constants in canvas). Not under `foundation/` (Faculties stay deterministic). Call sites stay thin.

**Date:** 2026-09-26

**Alternatives considered:** leave prompts under each pane; put briefing inside `foundation/`; keep `llm_client.py` at `backend/` root forever.

**Why this choice:** The model is outside the program (swap backends, same rules). What *is* inside is how we brief it from our data — that belongs in one Infrastructure package next to `storage/`, not scattered through chat/Suggest/read_map as if the model were part of the core.

**Trade-off:** Brief modules still import map outline helpers from canvas (`read_map/outline`) — they read product shapes, they do not own the wire. An on/off kill-switch for LLM features is not part of this move.

**Reversible?** Yes — move files back; import paths are mechanical.


## 43. 2026-09-26 — Rename `store/` → `storage/`

**Decision:** Rename `backend/store/` to `backend/storage/` (and `test_store` → `test_storage`). File names (`project_persistence.py`, …) stay.

**Date:** 2026-09-26

**Why this choice:** `store` was easy to misread (shop / client state store). `storage` matches the Infrastructure role — on-disk persistence next to `model/`.

**Reversible?** Yes — rename the package back; imports are mechanical.


## 44. 2026-09-26 — Beads above panes; summary ≠ outline

**Decision:** Lift bead shape + machine outline to `backend/project/beads/` (above `panes/`). The canvas map is one visual face of the family tree; chat is another door. Rename the old Read map brief/command to **project summary** (`model/brief/project_summary.py`, Talk `/project_summary`). Outline is for the program/LLM; Print map remains the human dump.

**Date:** 2026-09-26

**Why this choice:** A project is parent/child beads, not “the map.” Keeping shape under canvas implied the UI owned the entity. Summary is an LLM ask about that tree, not “reading” labels.

**Reversible?** Yes — move files back; slash aliases keep `/read_map` working during cutover.


## 45. 2026-09-26 — Package `beads/` renamed to `node/`

**Decision:** Rename `backend/project/beads/` → `backend/project/node/` and `bead.py` → `node.py`. Singular: the package names the *one* unit the tree is made of. Class remains `Step` until a later rename to `Node`.

**Date:** 2026-09-26

**Why this choice:** “Node” matches what the unit is; architecture Node 1/2/3 is no longer live product vocabulary. Singular folder names the atom, not the collection.

**Reversible?** Yes — rename back.


## 46. 2026-09-26 — `outline.py` → `tree_as_text.py`

**Decision:** Rename `project/node/outline.py` → `tree_as_text.py` (`outline_lines`/`outline_of` → `tree_lines`/`tree_of`). Machine walk of node labels into indented text; Talk still packs that via `model/brief/map_context.py` (formerly `map_as_text`).

**Date:** 2026-09-26

**Why this choice:** “Outline” sounded like a document feature. `tree_as_text` → Talk map packing reads as one pipeline (tree → text → model context).

**Reversible?** Yes — rename back.


## 47. 2026-09-26 — `brief/talk.py` → `conversation.py`

**Decision:** Rename `model/brief/talk.py` → `conversation.py` (and `test_talk` → `test_conversation`). Same job: pack status + map labels + earlier turns + the new note for Send.

**Date:** 2026-09-26

**Why this choice:** "Talk" was product UI slang; the file packs the back-and-forth the model is sent. `conversation` is the dumb name for that.

**Reversible?** Yes — rename back.


## 48. 2026-09-26 — Drop Print map / Print path

**Decision:** Remove the chat **Print map** / **Print path** button and `ui/src/panes/chat/printMap.ts`. Human tree-as-text stays on the canvas as **Copy as ASCII**. The model still receives labels via `tree_as_text` → `map_context` on Send.

**Date:** 2026-09-26

**Why this choice:** Print duplicated Copy (clipboard export) and the model path; dumping indented labels into the thread was low value.

**Reversible?** Yes — restore the button + `printMap.ts` from git history.


## 49. 2026-09-26 — Chat `/` command menu

**Decision:** Add a small `/` dropdown next to Send (`ui/src/panes/chat/commands/`) that lists canonical slash-commands and submits the chosen one. Catalog mirrors backend `panes/chat/commands/`; no separate command tab yet.

**Date:** 2026-09-26

**Why this choice:** Slash commands were discoverable only by typing. A one-button menu is enough while the list is short.

**Reversible?** Yes — remove the host + menu module.


## 50. 2026-09-26 — `brief/map_as_text.py` → `map_context.py`

**Decision:** Rename `model/brief/map_as_text.py` → `map_context.py` (and its test). Same job: pack whole-map labels + selected path for Talk.

**Date:** 2026-09-26

**Why this choice:** The file is context for the model, not “print map as text.” `tree_as_text` walks; `map_context` is what Talk attaches.

**Reversible?** Yes — rename back.


## 51. 2026-09-26 — Focus path in chat + `/add`

**Decision:** On map select, the chat placeholder shows `Talk about <label>…` via `ui/src/panes/chat/focusPath.ts`. Talk `/add` and `/select` (`panes/chat/commands/`): under focus or `Parent / Child` by first label match; `/add` uses `edit_map.add_map_node` (no model). Path syntax requires spaces around every `/` (`slash_path_error` in `node_path.py`) — `CLIENT /hey` is rejected, not minted as a label. Sibling labels must be unique at one level: rule in `project/node/node.py` (`sibling_label_clash`); write doors in `edit_map` enforce it.

**Date:** 2026-09-26

**Why this choice:** Chat should aim and grow the tree without relying on canvas chrome. Path-in-placeholder replaces Print path for navigation; `/add` is the write door. Strict ` / ` keeps path segments from becoming accidental labels. Sibling uniqueness is a tree invariant (owned by `node/`), not a chat-only check — so canvas +, paste, and `/add` share one rule.

**Reversible?** Yes — drop the command + restore the old About-label placeholder.


## 52. 2026-09-27 — Node identity: id, label, name path

**Decision:** Keep three things separate for a project node (`Step`, `project/node/node.py`):

| Concept | What it is | Where it lives |
|---|---|---|
| `id` | The node's identity | Every backend write (`_find_step`, `remove_map_node`, `parent_id`), UI selection, `focus_step_id` on events |
| `label` | A human-readable attribute; two nodes may in principle share one | Map, Copy as ASCII, model context (`map_context`) |
| Name path (`Parent / Child`) | An addressing mechanism that resolves to an `id` | `/add`, `/select` (`node_path.id_at_path`, first match per level) |

- A node id is never reused within a project: events, chat focus, and history can refer to nodes that no longer exist, and a reused id would attach them to an unrelated node.
- Consequence: `_id_minter()` (`edit_map.py`) must not derive the next id only from the nodes that exist now. It needs a monotonic per-project counter, the same pattern as `account_n_hi`. **Not implemented yet:** today it mints `max(existing) + 1`, so removing the highest-numbered node frees its id (`TODO.md` Queue 47).
- The sibling-label rule from #51 (`sibling_label_clash`) stays, but is reframed: it is an addressing and readability rule (keeps name paths unambiguous and keeps same-named siblings from being indistinguishable to people and to the model), not an identity rule.

**Date:** 2026-09-27

**Why this choice:** Saved Trees (a subtree stored and re-inserted elsewhere, still open) made the question explicit: re-inserting a tree needs fresh ids and may produce a label that already exists. The model already treated `id` as identity in its core; the name-as-identity assumption only lived at the edges (chat addressing, model view, human reading). Naming the three roles keeps later work from quietly treating a label as identity. Ids are unique per project only (`p12` exists in many projects); an identity that crosses projects would need a separate global id, not a change to this one.

**Reversible?** The framing, yes. The never-reuse guarantee should not be relaxed once events reference node ids.

**Follow-up (same day):** Never-reuse implemented. `_id_minter(plan)` keeps `plan["node_id_hi"]` (on the plan, not progression, because removing the last node sets progression to None); `remove_map_node()` stamps it before removing, so a project saved before the mark existed also retires its highest id. Checked: remove `p9` → next is `p10`; empty the map → next continues past the old high.


## 53. 2026-09-27 — Number clashing sibling labels instead of refusing them

**Decision:** When a user-written node would get a label a sibling already uses, save it as `label (2)`, `label (3)`, … instead of raising. `unique_sibling_label()` in `project/node/node.py` owns the rule; `add_map_node()`, paste/folder import (`_number_sibling_clashes()` in `edit_map.py`), `/add`, and `Step.add_child()` use it. A label already ending in ` (N)` counts on from N (`Taco (2)` → `Taco (4)` when 2 and 3 exist). `/add`'s reply shows the label actually saved. Model-suggested children (`suggest_map_children()`, `suggest_map_from_chat()`) still drop a label that repeats a sibling.

**Date:** 2026-09-27

**Why this choice:** Supersedes #51's "sibling labels must be unique" refusal. With identity on the id (#52), the rule only exists to keep name paths unambiguous and siblings distinguishable; numbering keeps that and removes the error. Alternative considered: allow identical labels outright — rejected for now because `/add` and `/select` resolve by first label match and the model sees only labels, so identical siblings would be ambiguous in chat. A repeated model suggestion is a repeat, not a request for a second node, so it is not numbered.

**Reversible?** Yes — make `add_map_node()` / `_number_sibling_clashes()` raise on `sibling_label_clash()` again.


## 54. 2026-09-27 — Saved trees

**Decision:** A node's subtree can be saved as bare structure (`label`, `ordered`, `children`; no `id`, `resolved`, or `path` — `structure_of()` in `project/node/node.py`) into a per-account library, `data/saved_trees.json`, and inserted later under any node of that account's projects. Node ⋯ menu: **Save as tree**, **Insert saved tree…** (picker; × deletes from the library). Concept in `backend/project/saved_trees/` (above panes, like `node/`), storage in `backend/storage/saved_trees_persistence.py`, UI in `ui/src/panes/canvas/savedTrees/`. Insert reuses `edit_map.import_map_outline()` (the Paste path), which now also carries `ordered`. Saved-tree ids `t<N>` are never reused (`id_hi` in the file). What is kept vs dropped: `project/node/README.md`.

**Date:** 2026-09-27

**Why this choice:** Reuse of a whole structure (a recipe, a design section) without re-typing it. A saved tree is a snapshot, not a template or a link: each insert is a new instance with its own ids (#52), so nothing needs to stay in sync. The library belongs to the account, not a project, because reuse crosses projects. `source` records provenance only — enough for a later cross-project identity (NFT direction) without committing to one now. Going through the Paste path means fresh ids (never reused) and label numbering (#53) come from one place.

**Alternatives considered:** a linked template (edits propagate) — rejected: needs sync rules and a different identity model; storing trees inside a project — rejected: reuse is cross-project.

**Reversible?** Yes — remove the two menu items, the routes, and `saved_trees/`; `data/saved_trees.json` is independent of project data.

**Follow-up (same day):** A bottom-bar **Saved trees** button opens the same picker and inserts under the selected node, or at the top level when none is selected. The folder README first added for saved trees was removed: a README in a code folder is kept for foundational concepts (the node), not features; the kept/dropped rule moved to `project/node/README.md`, open work to `TODO.md` Queue 51.


## 55. 2026-09-27 — Talk `/id`: show node identity

**Decision:** Add `/id` (`panes/chat/commands/node_id.py`). With a node selected it replies `label → id (path)`. With none selected it returns `toggle_map_ids`, and the browser switches the whole map between showing ids and labels (`ui/src/panes/canvas/idView.ts`; per page load, nothing saved). The label stays in each bead's `data-label`, which is what the map reads a node's name from (`beadLabel()` in `mapPane.ts`), so focus, placeholders, and chat About-frames keep using labels while ids are shown.

**Date:** 2026-09-27

**Why this choice:** Makes the id-as-identity model (#52) visible: same-named nodes show different ids. The whole-map case switches the map itself rather than printing the tree into the thread, which would be noise and would go back to the model (#48).

**Reversible?** Yes — remove the command, the toggle module, and the `data-label` reads.

**Follow-up (same day):** Any Talk message starting with `/` is now a command: an unknown one (e.g. mistyped `/id¨`) gets a fixed "Unknown command … Commands: …" reply without a model call (`try_command()` in `panes/chat/commands/__init__.py`). Before, it went to the model as ordinary Talk, which imitated earlier "Map switched…" replies from the thread although nothing ran. Trade-off: a message that merely starts with `/` (e.g. a pasted file path) no longer reaches the model.


## 56. 2026-09-27 — Separate legacy migration from current persistence

**Decision:** Controlled removal (level B of the 2026-09-27 Goal/Plan dependency audit), without converting data:
- Migration-only code moves from `storage/project_persistence.py` (740 → 377 lines) to `storage/legacy_migration.py` (321 lines): old combined files and per-project snapshots → folder shape, and on-load promotion of old fields and shapes (`goal_id`, `goal`, `vision_id`, free-text plan, pre-rename horizon keys, id/user_id backfill). Persistence calls three entry points: `ensure_migrated()`, `normalize_records()`, `normalize_event()`.
- `save_plan()` and its callers stop passing and writing `duration`, `frozen_duration`, `current_step`, `step_status`. Nothing read them. Older `current.json` files keep them until their next save; reads ignore them.
- Dead code removed: `get_latest_plan()`, `stamp_map_focus()`, `_stamp_latest_event()`, `project_path()`, `_ensure_projects_dir()`. Renamed `_next_goal_id()` → `_next_project_id()`, UI `getGoalId` → `getProjectId`.

**Date:** 2026-09-27

**Why this choice:** The audit found Map+Talk reads only `plan.progression.steps`; the migration code found nothing to convert in `data/` (no `goal_id` / `goal` / `vision_id`, no old files outside `.bak`), and the four fields were only passed along. Isolating the migration keeps old backups readable while making current persistence read as the current model. Checked: old and new code return identical results for all 48 projects (current, events, map view, thread, status, timeline) on a copy of `data/`.

**Kept on purpose:** the migration path itself; `_OLD_FEEDBACK` in `timeline.py` (248 of 414 tape lines predate the `event` field); the `plan` / `progression` names; `user_id`; `record_project_id()`'s `goal_id` fallback; the `users.json` / `visions.json` promotion in `accounts_persistence.py`. A one-time data conversion (level C) is left for when Queue 48 changes the data format anyway.

**Reversible?** Yes — code only; the data format is unchanged except that new saves omit four empty fields.


## 57. 2026-09-27 — Short living docs, history in `docs/archive/`

**Decision:** The living docs describe only what is true and intended now, briefly; everything else moves to `docs/archive/`.
- `00-brief`, `01-research`, `02-product`, `03-architecture`, `04-current-state` rewritten short (48–114 lines each, from up to 419). Each old version is kept as `archive/<name>-v1.md`.
- Also archived: `06-development` (closed log), `goal-to-project-migration` (done), `v4-migration-decision`, `visual-reset` (done).
- The brief centres on the node as an object with identity and state; the conversation works on the structure. The NFT direction is not in 00 or 02; it was parked in a temporary salvage file until placed.
- `02-product` splits into the foundation (node model, principles) and the app (screen, every feature).
- Each doc opens with one sentence saying what it is; references go in "See also".
- A temporary `TEMP-salvage.md` held the few points from archived docs still waiting for a home, to be deleted when empty.
- `tools/docs_check.py` knows `ARCHIVED_DOCS` and resolves wikilinks into the archive; `COLLABORATION.md` has an archive row.

**Date:** 2026-09-27

**Alternatives considered:** keep and update every long doc in place — rejected: most of their length was planner-agent history or no longer true, which taught new sessions the wrong system; delete instead of archive — rejected for now: other docs and code point at them, and the archive costs nothing.

**Why this choice:** Map+Talk had outgrown documents written for the planner agent. Short docs that state only the present are cheaper to keep true; history already lives in this file and in git.

**Reversible?** Yes — every old version is in `docs/archive/` and git history.

**Follow-up (same day):** The salvage file was emptied and deleted: its points went into 00, 02, 03, `ui.md`, and `TODO.md` Queue 46. `surfaces` + `visual-principles` merged into `ui.md`; `planning-model` and `concepts` archived (ideas that still fit are in `TODO.md` § Ideas). The NFT direction left this project altogether: it now starts a separate brief for that project, kept outside this repository, which refers back to PROJECT1 (node identity, saved trees, the API boundary). PROJECT1's living docs and TODO no longer mention it.

**Follow-up (same day, archive made deletable):** `docs/archive/` is now optional and unmaintained. Nothing outside it may link or point into it — `tools/docs_check.py` reports that as its own finding (`POINTS INTO ARCHIVE`) and no longer lists archived files; the one relevant point still reached through it (a node's depth is data, not type) lives in `app/backend/project/node/README.md`, and Suggest's one-level rule in `02-product.md` § 2. README and `COLLABORATION.md` no longer mention the folder. Checked by moving the folder out: every check and test stayed green. Deleting it needs no other change.

**Follow-up (2026-10-14, archive deleted):** `docs/archive/` is removed before the repository goes public; every file in it stays in git history. From now on a finished doc is deleted, not archived.


## 58. 2026-09-27 — Rename `sim_user_id` → `account_id`

**Decision:** A project's (and a saved tree's) account reference is `account_id` everywhere: disk, the API between browser and server (request bodies and responses), Python, and TypeScript (`accountId`). The store had been `accounts` since 2026-09-26; only the reference kept the prototype name. Older data is promoted on read by `legacy_migration.promote_account_id()` (`sim_user_id`, before that `vision_id`): a `current.json` is rewritten once on load, `events.jsonl` lines are promoted on read only, saved trees on load and written back on the next save. The browser's active-account key is now `activeAccountId`, reading the old `activeSimUserId` once so the choice survives.

**Date:** 2026-09-27

**Why this choice:** One name for one thing — the UI already said "account"; `sim_user_id` was a leftover from simulated users. Promoting on read reuses the path `vision_id` → `sim_user_id` took, with no bulk rewrite. Checked: old and new code return the same results for all 48 projects, 22 accounts, saved trees, and the activity log on a copy of `data/`, with only the key renamed.

**Reversible?** Yes, in code; data already rewritten keeps `account_id`, which the old code would not read.


## 59. 2026-09-27 — Convert data once; drop the legacy-format code

**Decision:** Level C of the Goal/Plan audit (#56). Every file in `data/` was converted once to the current format, then the code that read older formats was deleted:
- **Data:** `current.json` keeps only current fields (the planner-era `duration` / `frozen_duration` / `current_step` / `step_status` and old `plan` keys are gone; `plan` holds `progression` and `node_id_hi`); every `events.jsonl` line has `account_id` and an explicit `event` (248 older lines were named exactly as the log named them before); saved trees use `account_id`.
- **Code removed:** `storage/legacy_migration.py`; the `users.json` / `visions.json` promotion in `accounts_persistence.py`; the `goal_id` fallback in `record_project_id()`; `_OLD_FEEDBACK` and feedback-based naming in `timeline.py`; the tests for old formats. `project_persistence.py` is 345 lines (740 in the morning).

**Date:** 2026-09-27

**Why this choice:** Nothing in `data/` needed the old readers once converted, and keeping them meant every load ran migration checks for formats that no longer exist. Checked: on a copy, the new code on converted data shows the same map, chat, status, timeline, activity log, accounts, and saved trees as the old code on unconverted data, for all 48 projects. The conversion was a one-off script, not kept in the repository; a backup of `data/` from before it was kept outside the project.

**Trade-off:** Older backups and the `.bak` files in `data/` can no longer be read by the app.

**Reversible?** The code is in git history; the pre-conversion data is in the backup.


## 60. 2026-09-27 — Talk no longer adds nodes on keywords

**Decision:** Remove the path where a Talk message with a node selected and a cue word ("suggest", "generate", "what could", "ideer", …) added child nodes instead of getting a reply. Removed: `_STRUCTURE_CUES` in `panes/chat/reply.py`, `suggest_map_from_chat()` / `_recent_conversation()` in `edit_map.py`, `children_from_conversation()` in `call_suggest.py`, and `CHAT_CHILDREN_SYSTEM_PROMPT`. Every Talk message is now either a slash-command or a model reply. Suggest from the node menu is unchanged.

**Date:** 2026-09-27

**Why this choice:** Substring matching took ordinary questions ("what could go wrong here?") as requests to change the map, and it duplicated the node menu's Suggest. One path per message keeps Talk predictable and leaves one reply path to improve (`TODO.md` Active 46).

**Trade-off:** Suggestions grounded in the recent conversation are gone; menu Suggest sees only the node's position. Old `chat_added_nodes` events are still read and shown as Chat (`timeline.py`, `build_status.py`).

**Reversible?** Yes — in git history; an explicit `/suggest` command is the likelier return path (`TODO.md` Queue 12).


## 61. 2026-09-27 — Remove `/project_summary`

**Decision:** Remove the `/project_summary` command (and its aliases `/map_summary`, `/read_map`, …), `panes/chat/commands/project_summary.py`, and `model/brief/project_summary.py`. Asking in Talk ("what is this project about?") covers the same question.

**Date:** 2026-09-27

**Why this choice:** Since #60 and the Talk prompt slots (`model/brief/talk_prompt.py`), an ordinary Talk turn answers the same question with the project status and the conversation in view, in the same style as every other reply. The command had its own prompt and saw only names and structure, so it was a second path with no job of its own.

**Trade-off:** No one-keystroke summary. A deeper, deliberate pass over a project stays an idea (`TODO.md` Queue 39) until projects hold more than names and change counts.

**Reversible?** Yes — in git history.


## 62. 2026-09-27 — A day of changes as a Talk focus

**Decision:** A day row with changes in Current state is clickable. It selects that day for Talk the way a node is selected: the model gets every non-chat change that day (`changes_on_day_text()`, up to 100), the turn is saved with `focus_day` (YYYY-MM-DD), and the thread frames it as About "changes on 27 Sep". One focus at a time: picking a day clears the node, picking a node clears the day. Without a selected day Talk still gets the last 10 changes (`recent_changes_text()`).

**Date:** 2026-09-27

**Why this choice:** The last 10 changes are enough for a light overview, not for a busy day or several days back. A deliberate click gives the model a whole day without growing every prompt, and reuses the About-frame pattern the user already knows from nodes, rather than a new command.

**Trade-off:** The answers are only as good as the saved change text, which is thin today (`TODO.md` Queue 38). The day is stored as a calendar date, not "Today", so history tags stay correct later.

**Reversible?** Yes — the field is optional; old turns have none.


## 63. 2026-09-27 — Remove Suggest; the model never writes to the project

**Decision:** Remove ⋯ Suggest structure and everything behind it: the `/api/projects/<id>/suggest/<node>` route, `suggest_map_children()` in `edit_map.py`, `panes/canvas/call_suggest.py`, `model/brief/suggest.py`, `send_message()` in `model/client.py`, and the now-unused `node.from_labels()`. The model is used for Talk replies only. Old `suggested` events are still read and shown as Map in Logs.

**Date:** 2026-09-27

**Why this choice:** Talk now answers from the project only and adds no facts of its own (#60, `model/brief/talk_prompt.py`); Suggest did the opposite, inventing nodes from general knowledge, so the app held two stances on what the model may do. Suggest was also the planner's "zoom" (is a node too coarse to act on?), could return nothing without saying why, and was used 4 times in all saved data.

**Trade-off:** No model help for building structure; every node is written by the user (+, paste, folder, saved trees, `/add`).

**Reversible?** Yes — in git history. A likelier return is an explicit `/suggest` that proposes in the chat and leaves adding to the user (`TODO.md` Queue 12).


## 64. 2026-09-27 — Talk demo polish closed (`TODO.md` 46)

**Decision:** Close 46. Talk now answers from the project with fixed prompt slots (`model/brief/talk_prompt.py`), sees recent changes and a selected day (#62), shows only Talk turns in the thread, and has no side paths (#60, #61, #63). What it must handle is written down in [[02-product]] § 2.iii. When the model is not running, the chat says so and nothing is saved.

**Date:** 2026-09-27

**Why this choice:** Every point of 46 is met: the analysis showed the prompt gave data but no behaviour; the fixes cover relevant answers, clear focus, a readable thread, error states, and working commands; the scenarios are written down and pass on `qwen3.5:9b`.

**Trade-off:** A 9B model still sometimes adds a short summary after a specific compliment, and old replies in a thread can carry old wording for up to 20 turns.

**Reversible?** Not applicable.


## 65. 2026-09-27 — Ask before removing a node that has children

**Decision:** ⋯ Remove on a node with children asks first ("Remove "Planning" and the 4 parts under it?"); a node without children is removed at once, as before. The check sits in `removeBead()` in `panes/canvas/mapPane.ts`, the one place the UI removes a node. The question is the app's own box (`panes/canvas/confirmPopover.ts`), not `window.confirm()`: embedded browsers such as the one inside Cursor skip native dialogs and answer yes silently, which removed nodes without asking. Deleting a saved tree uses the same box. Closes `TODO.md` 41 for now.

**Date:** 2026-09-27

**Why this choice:** Remove takes the whole subtree and there is no undo, so one misclick on a top node emptied most of a project. A confirmation is small and matches deleting a saved tree; undo is the fuller answer and is planned separately (`TODO.md` Queue 54).

**Trade-off:** One more click for every removal of a node with children. Keeping the children while removing their parent is not offered.

**Reversible?** Yes; likely replaced by undo.


## 66. 2026-09-28 — Creating a project is not a change

**Decision:** The `created` event stays in `events.jsonl` and in the change lines the chat's model gets, but it is not counted as a change: not in the day pulse, not in a selected day's tally, and not as Last change (`_NOT_CHANGES` in `project/status/build_status.py`). Current state shows it as its own row instead, **Created**, always with the year ("28 Sep 2026"), in place of the old "started 28 Sep" after the project name. Imports now say how many nodes they brought in ("Imported 95 nodes"), not how many top-level steps ("Imported 1 step(s)"); one import is still one change.

**Date:** 2026-09-28

**Alternatives considered:** stop writing `created` at all; keep counting it.

**Why this choice:** "Changes" means edits to the map. A new project with one paste showed "2 changes" for one action. The event itself is real history and dates the project, so it is kept and shown where it belongs rather than dropped.

**Trade-off:** A project that was only created shows 0 changes and no Last change row.

**Reversible?** Yes; one set in `build_status.py`.


## 67. 2026-09-28 — Move a node up or down among its siblings

**Decision:** ⋯ **Move up** / **Move down** swap a node with the sibling above or below it (`move_map_node()` in `panes/canvas/edit_map.py`, route `/map/<pN>/move-up|down`). Same parent, same id, everything under it moves along; one move is one `node_moved` event ("Moved step under Schedule: Friday above Wednesday"). The item is disabled on the first / last sibling. Moving a node under a different parent is not built yet.

**Date:** 2026-09-28

**Alternatives considered:** drag and drop; a `/move` Talk command; moving under another node in the same step.

**Why this choice:** Reordering is the smallest useful move and needs no picker or drop targets: the tree is a list of children per node, so a move is a swap in one list. Drag and drop and moving to another parent can build on the same backend later.

**Trade-off:** Moving a node far takes one click per place, and it cannot yet change parent.

**Reversible?** Yes.


## 68. 2026-09-29 — UI pass: one calm block, shape over lines

**Decision:** Restyle the whole UI without changing what it does (`TODO.md` 56). The three columns float as one rounded block on a neutral backdrop; light and dark are neutral (no warm "stone" tint); the font is the system font; nodes, buttons, fields and menus use soft fills and rounded corners instead of outlines, and menus sit on a lighter surface instead of a shadow; one accent (system blue) means selected / active / focused, Remove is red. The map's top and bottom strips hold their actions as plain signs and words (no boxes, hover only brightens; short hover labels via `src/shell/tip.ts`); the bottom bar is **+ Add** (one menu for Paste structure, Add folder, Insert saved tree — `addMenu.ts`) plus Copy and Archive icons. A faint dot grid behind the map follows pan / zoom (`dotGrid.css`, `placeStage()`). The chat box is one box with / and Send inside and grows with the text (`growInput.ts`); the chat is shown and hidden from a bubble pinned to the block's top-right corner (`chatToggle.ts`) and, hidden, leaves a thin double line at the edge to drag it back. All values live in `css/tokens.css`.

**Date:** 2026-09-29

**Alternatives considered:** frosted glass as the main look (sketched first; kept as a later option, tokens exist); keeping outlined controls; a narrow icon rail for the collapsed chat; putting the chat toggle in the map's top strip or bottom bar.

**Why this choice:** The earlier look had many equal-weight outlines and a warm tint, which made hierarchy hard to see; the goal was a calm, Apple-like shell where the map stays the rich part. Built on a separate worktree and branch step by step, each step looked at before the next, so the demo on `architecture-v6` stayed untouched until the whole pass was done. CSS only, except where the browser could not do it alone: the dot grid needs the camera's position, the growing chat field needs to work in Safari, and the Add menu, icon buttons, hover labels and chat toggle are new controls.

**Trade-off:** Selected Text / Line is no longer shown. A hidden chat can only be dragged back from a thin line at the block's edge (the bubble is the main way). The tree and the dot grid are not aligned (`TODO.md` 57).

**Reversible?** Yes; mostly tokens and CSS.

## 69. 2026-10-11 — Login: one user owns several accounts, built in Python

**Decision:** Add real login. A user signs in and then manages several accounts, as the sidebar does today; projects and saved trees keep belonging to an account. Built in the existing Python backend with the standard library only: passwords hashed with `hashlib.scrypt`, server-side sessions (a random token in an `HttpOnly`, `SameSite=Strict` cookie, stored in `data/sessions.json`), and one check in front of every `/api/*` route. The existing stub `user_id = 1` on accounts and projects becomes the first real user. The server still listens on localhost only. Steps: [[auth-plan]].

**Date:** 2026-10-11

**Alternatives considered:** Node/Express with Passport and `express-session` in front of the Python backend (two runtimes to start and keep in step); rewriting the backend in Node (about 5600 lines plus tests to port, with no new behavior); account = user (drops several accounts per person).

**Why this choice:** Login only touches the HTTP layer and the account store; the domain code does not need to know about it. Staying in Python keeps one runtime and adds no dependency. The owner field already exists on every account and project, so no data has to be moved.

**Trade-off:** Data is still unencrypted on disk, which #5 accepts only for a single machine. That holds while the server stays on localhost; serving it over a network needs HTTPS and a new decision on #5 and #15.

**Reversible?** Yes; the auth code sits in its own folder and in front of the routes.

## 70. 2026-10-13 — Public demo: one shared login, shared seeded data; #69 paused

**Decision:** Deploy a public demo of the existing app from the `public-demo` branch, behind a deliberately limited access model: one shared demo password (a hosting secret), one in-memory session per visitor (manual logout, 30 minutes of inactivity, 8 hours at most), and one shared demo dataset seeded from the repository and restored by a manual reset that leaves sessions alone. A demo mode, off by default, adds the login, an allowlist of API routes, request size limits, and limits on Talk. Storage stays JSON/JSONL on one instance with a persistent volume. Talk uses a hosted model only in demo mode, chosen after a separate test; local Ollama stays the default. #69 (one user owning several accounts) is paused, not dropped: its plan stays on `auth`. How it works now: [[demo]]; the build plan is archived (`public-demo-plan.md`).

**Date:** 2026-10-13

**Alternatives considered:** building #69 first (real users, per-user ownership: more than a day and not needed to show the app); no login with a public URL (anyone could use up the model budget and edit the shared data); one dataset per visitor (`DATA_DIR` in `backend/storage/paths.py` is one module-level path, so isolation reaches through all of storage); a database or Supabase (storage rewrite, moves data off the machine).

**Why this choice:** The goal is a working URL to show the app, not a multi-user product. A shared password limits who can reach the API and the model; separate sessions let each visitor log out and time out on their own; shared data keeps storage as it is. Keeping the demo behind a mode flag leaves local use unchanged.

**Trade-off:** This is the network case #5 and #15 deferred. It is accepted for the demo copy only, because the demo volume holds seed data and never personal data. Visitors share one dataset: they see each other's edits and chat until the next reset, and two saves of the same project at the same moment keep only the last (no file locking). Sessions and rate limits live in memory, so a restart logs everyone out and resets the limits. Talk text passes through the chosen model provider.

**Reversible?** Yes; demo mode is off unless set, and the demo code sits in its own folder in front of the routes.

**Follow-up (2026-10-13, sandbox per visitor):** Replaces the shared dataset. Each login gets its own sandbox: a fresh copy of the demo seed in its own folder, used for every request in that session and deleted when the session ends (logout, 30 minutes of inactivity, or 8 hours). Visitors never see each other's changes and nothing they do outlasts their session, so no reset command is needed. Storage keeps its JSON/JSONL format; it reads and writes under the current request's sandbox instead of one fixed `data/` folder, and outside demo mode that is `app/data/` as before. Because a sandbox only affects its own visitor, every route is allowed in demo mode except the two that reach the server's own file system (`map/folder`, `choose-folder`). A cap on sandboxes at once bounds disk use. Sandboxes are not kept across a restart, so the host needs no persistent volume. Alternative kept from the original decision: the shared dataset, faster to build but every visitor sees and can undo the last visitor's changes until a reset, which does not fit a demo sent to employers. Cost: about 2–4 more hours, and storage paths become per request.


## 71. 2026-10-17 — Rename a node; the chat follows its id

**Decision:** Nodes can be renamed (⋯ Rename; `rename_map_node()` in `panes/canvas/edit_map.py`, event `node_renamed`). The id, place, and children stay; a label a sibling already uses is refused rather than numbered, since the user chose that exact name. The chat ties a turn to its node by id: About frames group by `focus_step_id` and show the node's current name (`panes/chat/showOnlyThis.ts`), a rename of a node that was talked about appears in that conversation as a quiet note ("Renamed from … to …", `chat_thread.py`), and the model sees past turns as "<now> (then called <then>)" (`model/brief/conversation.py`). `save_plan()` now keeps `focus_step_id` without `map_focus`, so a map edit can name its node by id.

**Date:** 2026-10-17

**Alternatives considered:** no rename (remove and add again gives a new id and loses the node's chat and children); rewriting old chat turns to the new name (changes what was actually said); keeping frames keyed by label (a rename would split one node's conversation in two).

**Why this choice:** A node's identity is its id, not its label (#52); rename makes that visible. Showing the old name in place keeps earlier answers readable instead of confusing.

**Reversible?** Yes; remove the menu item and the route. Saved renames stay ordinary log lines.

## 72. 2026-10-23 — pytest runs the tests; the HTTP API is tested over HTTP

**Decision:** pytest is the test runner (`app/pytest.ini`; `python -m pytest` from `app/`). Each test file holds small `test_*` functions; setup and restore use fixtures, `tmp_path`, and `monkeypatch` instead of hand-written `try/finally`. The HTTP API is tested by `backend/api/test_http_api.py`, which starts the real server on a free port and checks status codes and JSON; only its `api` fixture knows how the server is built.

**Date:** 2026-10-23

**Alternatives considered:** keeping one runnable script per test file (no shared runner, no per-test results, and patches that were never restored leaked between tests once they shared a process); `unittest` (standard library, but more ceremony for the same checks); testing the handler's methods directly (tied to `BaseHTTPRequestHandler`, so a new API layer would need new tests).

**Why this choice:** The first framework added to the project: a development tool, with no change to what the app does or how it runs. The HTTP tests describe the routes as the browser uses them, so the same tests can check a replacement of the API layer (`TODO.md` 65).

**Reversible?** Yes; the tests are plain functions with `assert`. Dropping pytest means calling them from a script again.

## 73. 2026-10-23 — FastAPI replaces the standard-library HTTP server

**Decision:** The API is a FastAPI app, `backend/api/app.py`, run by uvicorn from `server.py`; `requests_from_browser.py` (`BaseHTTPRequestHandler`) is gone. Each route reads the request into a small Pydantic body model, calls Project or Storage as before, and answers with the same views. Errors stay plain text with the reason as the body; the two UI calls that read the reason from the HTTP status line now read the body (`ui/src/api.ts`), as the rest already did. The demo checks run as middleware (`api/demo/middleware.py`) that hands `guard()` a handler-shaped view of the request, so `check.py` and its tests are unchanged. The generated reference of every route is at `/docs`.

**Date:** 2026-10-23

**Alternatives considered:** keeping `BaseHTTPRequestHandler` with a routing table for GET as well (closes the `if/elif`, but no typed bodies or generated reference); Flask (familiar, but no body models or reference without extensions); rewriting `guard()` for FastAPI (more change in the security code than the adapter, for no difference in behavior).

**Why this choice:** The routes had grown to over 30, with request reading, error answers, and routing written by hand. FastAPI does those parts and documents them, and leaves the layers as they were ([[03-architecture]] § 3). The same HTTP tests passed against both servers before the old one was removed (#72).

**Reversible?** Yes, from git: the old handler and the new app answered the same tests. The UI change works with either server.

## 74. 2026-10-24 — Ruff formats and lints, mypy checks types

**Decision:** Ruff replaces pyflakes: `ruff check` with the rule groups E, F, I, UP, and B, and `ruff format` with lines of 88 characters (long strings and comments may run over). mypy checks the app's own code under `app/`, not the tests (they pass stand-ins such as `FakeRequest` on purpose) and not the parked Time code (`TODO.md` 66). The settings for all three tools and pytest live in `app/pyproject.toml`; `tools/project_check.py` runs Ruff and mypy and fails when either finds something. The one-time reformat is its own commit, listed in `.git-blame-ignore-revs` so `git blame` skips it.

**Date:** 2026-10-24

**Alternatives considered:** keeping pyflakes (catches unused names only, no formatting); Ruff's full default rule set (61 findings, mostly style preferences); line length 100 (fewer changed lines, but 88 is Ruff's and Black's default); type checking only in the editor through Pylance (checks only for whoever runs that editor, not in `project_check`).

**Why this choice:** One formatter and one linter make every file read the same and catch slips before they run; mypy catches a wrong type passed between functions. Two findings changed code: request bodies no longer share one default object between requests (`Body(default_factory=...)` in `api/app.py`), and `guard()` declares the shape it needs as a `Handler` protocol instead of `BaseHTTPRequestHandler`.

**Reversible?** Yes; the tools only read the code. The formatting stays as it is if they are dropped.

## 75. 2026-10-24 — A chat turn is saved as two fields, message and reply

**Decision:** A chat turn is a line saved with `event: "chat"`, holding the user's `message` and the model's `reply` in their own fields (`save_plan()` in `storage/project_persistence.py`, written by `panes/chat/reply.py`). Only such lines are read as turns, by the chat on screen (`screen/chat_thread.py`), by what the model is sent (`model/brief/conversation.py`), and by Logs (`project/timeline.py`). The 19 turns saved before, in `app/data/` and `app/demo_seed/`, were converted once by a one-off script that split each at the first ` Note: `, as the old reading code did, and checked that every project's chat read the same before and after; `app/data/` was backed up first. There is no code for the old shape.

**Date:** 2026-10-24

**Alternatives considered:** a less common separator than ` Note: ` (any text can still contain it); reading both shapes (keeps the fragile split in the code for old turns); recognising turns by the text alone (a node named "Site Note: walls" read as a conversation).

**Why this choice:** The reply and the message were one text with ` Note: ` between them, so a reply containing ` Note: ` was split in the wrong place, and a map edit naming such a node showed up as a turn. Separate fields cannot be mixed up by anything written in them. First rule of `TODO.md` 71.

**Reversible?** Only by converting back; the backup of `app/data/` from before the conversion is outside the repository.

## 76. 2026-10-24 — The chat names a part by its id, looked up in the tree now

**Decision:** A turn's part is found by its saved `focus_step_id` in the tree as it is now, not by its saved label. The model gets it as a path from the top (`Rooms / Planning`), with its earlier name after a rename, or as "<label> (since removed)" when it is gone (`_part_name()` in `model/brief/conversation.py`). A selected part that is not in the tree is no selection: the model is told nothing is selected, and `panes/chat/reply.py` saves the turn without it. On screen, `thread_messages()` marks turns about a removed part `removed`, and their frame reads "(removed)" and cannot be clicked (`ui/src/panes/chat/showOnlyThis.ts`).

**Date:** 2026-10-24

**Alternatives considered:** tagging by label (two parts with the same label under different parents read the same, and a removed part read as present); sending node ids to the model (unambiguous, but the model repeats ids such as "p3" in replies, and `talk_prompt.py` keeps it to names); dropping turns about removed parts (they were said, and later replies may build on them).

**Why this choice:** A node's identity is its id (#52); the label is what people read. Looking the id up in the tree now keeps renames, removals, and repeated labels from misleading the model or the screen. Items 3-5 of `TODO.md` 71.

**Reversible?** Yes; nothing saved changes shape.

**Follow-up (same day):** A removed part can still be talked about on purpose. A message sent while its conversation is shown alone ("Show only this") carries `about_removed`; the turn is saved with the part's retired id, stays in its frame, and the model is told the user is asking about a part that was removed. Without that flag, a selection that is not in the tree still counts as none. Ids are never reused (#52), so a retired id keeps meaning that one part.

## 77. 2026-10-24 — The app sets the model's context and fits each prompt itself

**Decision:** Ollama is asked for a 32,768-token context (`CONTEXT_TOKENS`, sent as `num_ctx` by `send_chat()` in `model/client.py`). Before every send, `fit_to_budget()` (`model/brief/budget.py`) estimates the prompt's size from its characters, on the large side, and if it would pass `PROMPT_TOKENS` (the context less 2,048 for the reply) leaves out the oldest past turns in pairs and adds a line to the system text saying how many. The instructions, the project background, and the new message are never cut.

**Date:** 2026-10-24

**Alternatives considered:** Ollama's default context (4,096 tokens: measured, a 6,400-token prompt was read as 4,059 tokens, its oldest turns dropped without notice); a larger context such as 262,144 (the model's maximum, more memory for no current need); counting tokens with the model's tokenizer (exact, but another dependency; the estimate only needs to err on the large side).

**Why this choice:** What the model is sent must be what the app built, or say what is missing. 32,768 tokens costs about 0.6 GB more memory than 4,096 (5.4 to 6.0 GB, measured with `ollama ps`) and holds every current project several times over. `TODO.md` 71.7.

**Reversible?** Yes; both are constants in `model/client.py`.

**Follow-up (same day):** With the budget in place, two fixed caps went. The model gets every change saved in the project, not the last 10 (`changes_text()` in `project/status/build_status.py`), and the structure has no 400-line cap: it may use a third of the prompt (`STRUCTURE_TOKENS` in `model/brief/conversation.py`) and is cut past that with a note saying how many parts are shown. A prompt still over the budget without past turns is reported in the terminal, not sent silently.

## 78. 2026-10-24 — Node ids are random UUIDv4, minted in one place

**Decision:** A node's id is a random UUIDv4 in its standard written form, minted by `new_node_id()` in `backend/project/node/identity.py` and nowhere else, and shown to people as its first 8 characters (`short_id()`; `ui/src/panes/canvas/nodeId.ts` on the map; `/id`). The `p<N>` ids and their per-project counter (`plan.node_id_hi`) are gone. The 645 existing ids, in `app/data/` and `app/demo_seed/`, were replaced once by a one-off script: per project, each `p` id got one new id wherever it appeared (node ids, `focus_step_id` in `current.json` and `events.jsonl`, and `source.step_id` of saved trees), retired ids of removed nodes and of a deleted project included. It checked that every tree kept its shape and labels and every reference its node, and that the map, chat frames, and saved trees read the same before and after; `app/data/` was backed up first. What an id promises: `project/node/README.md`.

**Date:** 2026-10-24

**Alternatives considered:** `p<N>` (unique per project only, a counter to keep, and it shows order and count); UUIDv7 or ULID (unique, but their first characters are the creation time, so ids still show order); a short random id of our own (enough for this app, but a format no other system knows); converting only new nodes (two id shapes side by side for good).

**Why this choice:** An id should identify a node and say nothing else, and hold beyond this project and this app when data is shared. UUIDv4 is the common standard for that, built into Python (`uuid.uuid4()`) and browsers, so nothing new is invented or installed. Keeping it to one module makes the rule visible and the source of every id one function. #52 (id is identity), #76 (the chat follows ids).

**Reversible?** Only by converting back; the backup of `app/data/` from before the conversion is outside the repository.

## 79. 2026-10-24 — Enter sends a chat message; the chat no longer adds nodes

**Decision:** In the chat input, Enter sends and Shift+Enter adds a line (`ui/src/panes/chat/enterToSend.ts`); an Enter that ends composing a character (an input method) sends nothing. The shortcut that turned a multi-line message, sent with a node selected, into child nodes is removed from `sendMessage.ts`: everything typed in the chat is a message or a `/` command. Text becomes nodes through the map's Paste, which shows a preview first.

**Date:** 2026-10-24

**Alternatives considered:** keeping the shortcut (with Shift+Enter, an ordinary multi-line question would become nodes); turning only pasted text into nodes (less predictable, and the chat would still do two things).

**Why this choice:** Enter to send is what chat inputs do. One input, one job: what is written in the chat goes to the chat, so nothing becomes nodes by accident; the map's Paste already does the other job, with a preview.

**Reversible?** Yes; both are small UI changes.

## 80. 2026-10-24 — Every map edit saves a full change record

**Decision:** Each map edit's line in `events.jsonl` carries a `change` record beside its `feedback` sentence: what the edit actually did, by node id and with whole nodes (`backend/project/changes/records.py`). Four shapes: `add` (parent, place, every node added, which covers paste, folders, and saved trees), `remove` (parent, place, the whole removed branch), `move` (id, parent, from, to), `rename` (id, old, new label). All map edits save through one helper, `_save_map()` in `panes/canvas/edit_map.py`; `save_plan()` puts the record on the log line only, not in `current.json`. Lines saved before have no record.

**Date:** 2026-10-24

**Alternatives considered:** keeping copies of the whole tree for undo (a second store beside the log, a fixed number of steps, and nothing for the chat); recording only labels (cannot be reversed or replayed when labels repeat or change).

**Why this choice:** The log described each change ("Removed step under Actors: Client") but could not repeat or reverse it. With full records the log becomes the account of what happened: undo is a new record that reverses one, the tree can be rebuilt from the log, and the chat can be told exactly what changed. First step of `TODO.md` 54.

**Reversible?** Yes; records are an added field, and nothing reads them yet.

## 81. 2026-10-24 — All ids are made in backend/identity/, as a kind and a UUID

**Decision:** Every id the app makes comes from `backend/identity/ids.py` and nowhere else, as its kind and a random UUIDv4: `node_…` for map nodes, `change_…` for change records; projects and accounts follow (`TODO.md` 74). `kind_of()` reads an id's kind and `short_id()` gives the 8 characters people see. Node id minting moves here from `project/node/identity.py`. Each change record (#80) now carries its own `change_…` id; in `move` and `rename` records the node is named by `node_id`, so a record's `id` is always its own. `backend/identity/README.md` lists every kind, where it is made, kept, and read, and what an id promises.

**Date:** 2026-10-24

**Alternatives considered:** bare UUIDs (#78; an id alone does not say what it belongs to); minting each kind beside the code that uses it (the rule "ids are opaque and made in one place" would be spread over several folders).

**Why this choice:** Ids are a simulated layer of addresses: the app treats them as opaque strings and works the same whatever they look like, so their making belongs in one place apart from the rest of the system. A kind in front of each id shows on sight what it belongs to, in data files, logs, and debugging. Undo needs to name the change it reverses, hence a change id.

**Reversible?** Yes; ids are read as opaque strings, and older ids without a kind are still read.

## 82. 2026-10-24 — Project and account ids are kinds of id, projects listed by date

**Decision:** Projects and accounts get their ids from `backend/identity/` like nodes and changes: `new_project_id()` (`project_…`, also the project's folder name under `data/projects/`) and `new_account_id()` (`account_…`). The global `project_id` counter, the per-account `account_n` (shown as #1, #2), and the account counter are gone. Projects are listed by `created_at`; Directory, Archive, the logs picker, and the map's top row show the short id (`#3f9c2a71`, `ui/src/ids.ts`). The demo's start project is set by name (`DEMO_START_PROJECT`), since its id is no longer known in advance. The demo limits match project paths by any id (`api/demo/check.py`), not only digits.

**Date:** 2026-10-24

**Alternatives considered:** keeping `account_n` as a display number beside the id (a second counter to keep in step, and it shows order and count); converting the old data (it is rebuilt from scratch instead, `TODO.md` 54 step 2).

**Why this choice:** Same reasons as #78 and #81: an id identifies one thing and says nothing about order or count, and every id is made in one place. Order comes from the time a project was made, which is what the numbers stood for.

**Reversible?** Yes, but only with a conversion of saved data.

**Follow-up (same day):** Short ids are shown without `#` (`3f9c2a71`, `account 53af3cc1`): `#` reads as a number in a sequence, which these ids are not. Directory and Archive show when a project was made and last changed (`started_at`, `created_at`).

## 83. 2026-10-24 — The demo is built from a written history, and is also the local data

**Decision:** `app/demo_seed/` is no longer a copy of local data. `backend/seed/build.py` builds it from `backend/seed/story.py`, a day-by-day history of the three demo projects, by calling the app's own functions (create, paste, add, rename, move, remove, save tree, and the chat's save) with a clock set to each step's time; dates shift by whole weeks to the day it runs. Every map edit therefore has its change record (#80), and each project's log replays from empty to its `current.json`: `project/changes/replay.py` does this, and `tools/project_check.py` runs it on `data/` and `demo_seed/`. The final trees and saved trees are the same as before; the 9 chat turns keep their text and sit after the nodes they are about. `app/data/` was archived outside the repository and replaced by a copy of the build. Projects are listed by `started_at`, their first log line, since `created_at` is a project's latest save.

**Date:** 2026-10-24

**Alternatives considered:** converting the old data (its early lines say "Imported 90 nodes" but not which, so it cannot replay); a checkpoint line holding each old tree, with records after it (keeps old data, but its history starts in the middle); writing the data files directly (would not be the shape the app itself saves).

**Why this choice:** For the log to be the account of what happened (#80), it has to hold everything from the start. Building through the app's own edits makes the demo's history the same shape as one made by hand, and the replay check keeps it that way.

**Reversible?** The archive of the old `app/data/` can be put back, but it holds the older ids (#82).

## 84. 2026-10-24 — Undo and redo are new changes in the log, reaching back one visit

**Decision:** Undo reverses the latest map change not yet undone and saves the reverse as a new log line (`undone`, feedback "Undid: …") whose record names the change it reverses (`undoes`); redo saves the undone change again (`redone`, `redoes`). Repeated undos go one change further back; redo brings undone changes back in order until a new edit is made. Which change is next is read from the log as a stack (`project/changes/undo.py`), the tree changes the way replay applies a record (`apply_change()` in `changes/replay.py`), and the line is saved through the same `save_map_edit()` as every map edit (`panes/canvas/undo.py`). Undo and redo reach only changes after `since`, the log's last line number when the page opened the project; a reload or switching projects starts again. A remove record now holds `nodes` (a list), the same shape as add, so each is the other's reverse; the 6 stored remove records were converted. Removed nodes come back with their own ids and in their old place, so their chat reconnects. Routes `POST /api/projects/{id}/undo` and `/redo`; the project view carries `undo` (`log_lines`, `undo_line`, `redo_line`) for the page.

**Date:** 2026-10-24

**Alternatives considered:** undo that toggles (a second undo redoes, so only one step back); undo with no reach limit (the log goes back to the start, so old work, or in the demo the built history, could be taken down by repeated undo); erasing undone lines (the log would no longer be the account of what happened).

**Why this choice:** Repeated undo going further back is what Ctrl+Z does elsewhere, and the undo list of other programs lasts as long as the open document; here that is one visit of the page. Saving undo as a change keeps the log complete and replayable, and older changes stay there to be reversed on purpose later.

**Reversible?** Yes; undo lines are ordinary changes in the log.

**Follow-up (same day, the page):** Undo and redo are two drawn arrows right after × in the map's top bar, white when they can act and grey when not, and Ctrl+Z / Ctrl+Shift+Z (Cmd on a Mac) outside text fields (`ui/src/panes/canvas/undo.ts`). There is no notice after a remove, so the confirmation before a remove stays.

## 85. 2026-10-24 — The chat's model reads each change from its record

**Decision:** The list of changes the model gets (`changes_text()`, and a selected day's changes) describes each map edit from its change record, not its saved sentence: which nodes were added, removed, moved, or renamed, by name and with their path in the tree at that moment, never by id ("Imported 7 nodes under Civic Centre: Construction (Building (Structure, Envelope, Interior), Systems, Site)"; "Undo: …" for an undo). The log is replayed as the lines are read (`project/changes/describe.py`), so a path is where the node was then. One change lists up to 40 names and then says how many more. Logs in Settings keeps the short sentence saved with each line.

**Date:** 2026-10-24

**Alternatives considered:** longer saved sentences (would fix only new lines, and the Logs page would get long); ids in the lines (the model answers people, who know names).

**Why this choice:** "Imported 90 nodes" did not say which, so the model could not answer what changed. The record holds exactly what happened, so the description is complete and matches the tree. Last step of `TODO.md` 54.

**Reversible?** Yes; nothing saved changes.

## 86. 2026-10-24 — A node is called a node, in the code and in saved data

**Decision:** The planner-era word "step" is gone from the backend and from saved data. In code: `Step` is `Node`, `steps_of()` is `nodes_of()` (still the one place that knows where nodes sit on a record), `find_step()` is `find_node()`, `save_plan()` is `save_project()` and takes the list of nodes, and variables follow (`node`, `node_id`, `new_nodes`). In saved data: `current.json` holds the map as `nodes` (an empty map is `[]`), not `plan.progression.steps`; log lines and the page's chat request carry `focus_node_id`, not `focus_step_id`; saved trees name their source as `source.node_id`; Logs reads "Added node", "Removed node", "Moved node", "Renamed node". A one-off script outside the repository converted `app/data/` and `app/demo_seed/` (backed up first); every log still replays to its tree, and a fresh build of the demo matches the converted one apart from ids. Four `Node` methods nothing called (`add_child`, `walk`, `find`, `from_dict`) were removed. `backend/foundation/`, where a step is a step in time, keeps its names. First two steps of `TODO.md` 62.

**Date:** 2026-10-24

**Alternatives considered:** renaming only the code (saved files would still say `plan`, `progression`, and `steps`, so the old words would live on where code and files meet); code that reads both old and new keys (two shapes for good, when one conversion is enough).

**Why this choice:** The app has been a tree of nodes since the planner was dropped, and the old words made the code harder to read and to explain. Right after the rebuild (#83) the conversion was small and could be checked by replay.

**Reversible?** Only by renaming and converting back; the data from before the conversion is outside the repository.

**Follow-up (same day, the page):** The UI says node too: `stepId` is `nodeId`, `onAddStep` / `onRemoveStep` / `onStepClick` are `onAddNode` / `onRemoveNode` / `onNodeClick`, `labelForStepId` / `resolveStepId` and their `Live` forms follow, `isProgressionTree` is `isNodeTree`, and map rows carry `data-node-id` (read as `dataset.nodeId`). The empty map's hint reads "Add nodes with + — the map starts empty.", since the chat no longer adds nodes (#79). No stored browser setting changed name.

**Follow-up (same day, the chat's names):** "Talk" as a name for the chat is gone from the code: `model/brief/talk_prompt.py` is `chat_prompt.py`, the provider setting is `CHAT_PROVIDER` (in `app/fly.toml`), and the demo's chat limits are `CHAT_PER_SESSION`, `CHAT_PER_IP`, and `CHAT_PER_DAY` (`DEMO_CHAT_PER_DAY` to change the last). "Talk about this" and the model's instructions keep the ordinary verb.

**Follow-up (same day, Current state):** The panel the page calls Current state is called that in code too: `project/status/` is `project/current_state/` (`build_current_state()`, `current_state_text()`), the project view's field is `current_state`, and the page's `panes/chat/statusPanel/` and `status.css` are `panes/chat/currentState/` and `currentState.css`, with `current-state-*` ids and classes. "status" stays where it means a node's state (open or done) or an HTTP status, and the stored setting `projects.statusOpen` keeps its name so the panel remembers whether it was open. This completes `TODO.md` 62 except step 5.

## 87. 2026-10-24 — Ids are bare UUIDs; what an id belongs to is known from where it is kept

**Decision:** An id is a random UUIDv4 with nothing in front (`3f9c2a71-8b4e-…`), replacing #81's kind prefixes (`node_…`, `change_…`, `project_…`, `account_…`). What an id belongs to is known from where it is kept (a node's id in `nodes`, an account's in `accounts.json`, a project's as its folder), and a view that shows an id names its kind from where it was opened (`TODO.md` 75). `backend/identity/` still makes every id, and its functions say what they make (`new_node_id()`, `new_change_id()`, `new_project_id()`, `new_account_id()`); `kind_of()` is gone and `short_id()` is the first 8 characters. The map no longer checks a prefix to tell its project row from nodes: every row under the project's own is a node, so `ui/src/panes/canvas/nodeId.ts` and the checks that used it were removed. The saved data was converted once (1,980 ids in `app/data/` and `app/demo_seed/`, project folders renamed), backed up first; every log still replays, and a fresh build of the demo matches. Last step of `TODO.md` 62.

**Date:** 2026-10-24

**Alternatives considered:** keeping the prefixes (#81; easier to read in raw files, but the id would say something about itself).

**Why this choice:** An id should identify one thing and say nothing else (#78), and here that includes its kind: the kind belongs to where the id is kept and to the code that made it, not to the id. The code already knew the kind from context everywhere but two places, and those turned out not to need it.

**Reversible?** Only by converting back; the data with prefixes is outside the repository.

## 88. 2026-10-24 — Details pages replace the Logs tab

**Decision:** Each project and account has a details page in Settings (`settings/details.html`, `ui/src/settings/details/`), opened by a quiet "Details" action on its row in Directory or Archive. It shows what is about the system rather than for people: its kind (named from what the page was opened for, not read from the id, #87), its full id, its dates, and its log. A project's log is its own changes; an account's log is all its projects' changes together, each line naming its project. The log reads newest first and opens on the last 7 days, with Today, Last 30 days, and All to pick from. The Directory and Archive rows now show names and dates only. The Logs tab is gone, with its All activity feed, its one-project picker, and the `/api/log` route (`api/activity_log.py`); a project's log still comes from `/api/projects/{id}/timeline`. A log line with no text of its own reads as its kind ("Created"), not "Created · created". Node details are `TODO.md` 72. `TODO.md` 75.

**Date:** 2026-10-24

**Alternatives considered:** a popup over the row (too narrow for a log); keeping the Logs tab beside the pages (two ways to read one project's log); keeping All activity (it mixes every project in one list; the same view is now an account's log).

**Why this choice:** Ids, kinds, and logs are for inspecting the system, so they move out of the lists people read and into one place per thing. Everything is still visible, entered through the account or the project that holds it, and the time range keeps a long history short.

**Reversible?** Yes; nothing saved changes.

**Follow-up (same day):** A details page sits a level below its tab, so it shows no tabs, only a way back to the tab it was opened from ("‹ Directory" or "‹ Archive"). "Details" is the last action on every row, so it lines up down the list.

## 89. 2026-10-25 — A project is always held by an account; archived means laid away

**Decision:** Every project that exists has an account. `create_project()` refuses one without a live, unarchived account (`POST /api/projects` answers 404), and `set_project_user()` only sends a project to another account: there is no way to take it from its account (null answers 404). Archiving an account no longer detaches its projects; they stay held by it, out of the daily view, and come back with it. An account that still holds projects, archived or not, is not deleted for good (`holds_projects()`, 409); first each one is sent or deleted, or the account is restored. Archived means laid away, not a different holder: an archived project or account keeps its holder, can send and receive, and its content is locked until it is brought back. Sending changes the holder, never the archived state, so an archived project can go to an archived account. Settings → Archive lists an archived account's projects under it, with Send… and Delete; "Projects without an account" and "Assign N unowned" are gone. A project deleted for good no longer exists, so it needs no holder; whether it leaves a record is open (the account's own log, `TODO.md` 77). `TODO.md` 77, stage 1, part A.

**Date:** 2026-10-25

**Alternatives considered:** detaching projects when their account is archived (as before: a project with no holder); deleting an account together with its projects behind one confirmation (deletes more than asked for at once); Archive as an account of its own that archived things are sent to (loses who held them, so restoring needs a second record of the old holder, and an account cannot be sent anywhere).

**Why this choice:** "Nothing exists without a holder" is the rule the later stages of `TODO.md` 77 build on, and a holder is the one answer to who is responsible for a thing. Keeping archived as a mark on the thing, not a move, leaves the holder intact, so restore needs nothing else.

**Reversible?** Yes; saved data keeps its shape. No saved project lacked an account when this was made.

**Follow-up (same day):** Send… is on every project row in Settings → Directory too, so a project moves between live accounts without archiving one; both tabs use one action (`settings/sendTo.ts`).

## 90. 2026-10-25 — An account keeps its own log of what it has had

**Decision:** Each account has its own append-only log, `data/accounts/{id}/events.jsonl` (`storage/account_log_persistence.py`): one line when a project it holds is made, archived, restored, or deleted for good, and a line on both accounts when a project is sent (`project_sent`, `project_received`, each naming both). A line keeps ids only (`project_id`, `from_account`, `to_account`) and the project's name as it was; account names are made when shown, by `userLabel()` in the UI. The lines are written by `panes/create/account_log.py`, called from `lifecycle.py` and `project_account.py`; what happens inside a project stays in the project's log. `GET /api/accounts/{id}/log` reads it, and an account's details page shows it instead of the merged logs of the projects it holds now, so a deleted or sent project stays in it. The log starts empty: nothing is built up from the projects' logs. `demo_seed/` was rebuilt (`backend/seed/build.py`), so the demo account's log has its three projects from the start; `data/` was left as it was. Deleting an account for good erases its log. The JSON-lines reading is shared with the projects' logs (`storage/jsonl.py`). `TODO.md` 77, stage 1, part B.

**Date:** 2026-10-25

**Alternatives considered:** keeping the account page's merge of its current projects' logs (a deleted or sent project disappears from it); building the log up from the projects' logs (a deleted project's log is already gone, so it would have gaps, and it would describe what the account never recorded); keeping the log after the account is deleted, as a chain would (the log is the user's data, and this app is not a chain); account names saved in the lines (a rename would leave old names, and the name would be made in a second place).

**Why this choice:** An account answers for the things it holds (#89), so what it has held is its own record, not something put together from projects that may be gone. Ids only and one line per event keep it a plain table if the files become a database (`TODO.md` 67).

**Reversible?** Yes; the log is a separate file per account, and nothing else reads it.

## 91. 2026-10-26 — The chat covers the map instead of squeezing it

**Decision:** The three columns stay side by side at every window width; the stacked layout under 800 px is gone (four `@media` blocks). The map's floor is the width its top bar needs (`mapFloorPx()` in `shell/columnWidths.ts`), so its buttons are never clipped; with no map open it is 280 px. The sidebar keeps its width in pixels and leaves the map its floor beside the chat's minimum. The chat's width is stored as a share of the window (`projects.chatWidthShare`; the old pixel key is no longer read), so a narrower window shrinks chat and map together, and the half-of-workspace cap is gone. Chat width past the map's floor lies over the map (`shell/chatCurtain.ts`, `css/shell/chatCurtain.css`): when dragged, up to the sidebar's edge; in a window too narrow for all three, over the sidebar too. Both columns re-apply their limits after each render, since the map's top bar sets the floor. `TODO.md` 78.

**Date:** 2026-10-26

**Alternatives considered:** keeping the stacked layout (on a desktop, a narrow window became a different app); a top bar that hides buttons in a menu as the map narrows (more code, and buttons move); widths in pixels for the chat too (the map absorbed every change of the window alone).

**Why this choice:** The app is for a computer; phone widths are not a goal. The behavior follows Zed: the file panel stays put, the chat scales with the window and covers the editor when there is no room, so nothing is ever squeezed into a broken state.

**Reversible?** Yes; the widths live in the browser's storage, and the layout is CSS plus two small modules.

## 92. 2026-10-26 — The sidebar shows one account at a time

**Decision:** The sidebar's top button names the active account and opens an account switcher: a menu of every live account as equals, the active one marked with the pulsing dot, and "Manage accounts" (Settings → Directory). Under it is one flat list of that account's projects, newest first, always shown, with "+" under it; the open project is in full colour, bold, on a light tint, the others muted, and the account name in full colour above them. The menu lists accounts only; another account's project is opened by switching first. The account cards, their expand state, and the panel's open/closed toggle are gone. Log out shows in the sidebar's foot outside the demo too, where it does nothing. Files: `panes/create/accounts/` (`accountSwitcher.ts`, `projectList.ts`, `panel.ts`, `brandButton.ts`), `demo/logoutLink.ts`. `TODO.md` 80.

**Date:** 2026-10-26

**Alternatives considered:** keeping every account with its projects in one list (with several accounts, accounts and projects were the same kind of row and a click's effect was unclear); the switcher's menu listing each account's projects too (the same mix again, inside a menu).

**Why this choice:** One place for each thing: the account is chosen at the top, the project in the list. Accounts stay equals, none above the others. Slack and Notion switch workspaces the same way.

**Reversible?** Yes; nothing saved changes shape, and the switcher, the list, and the button are separate files.

## 93. 2026-12-13 — The wf-workflow way of working, kept at the root

**Decision:** The project takes in the newer version of its own way of working from the `wf-workflow` template: §10 of `global-standards/AI_COLLABORATION_GUIDE.md` (reviewing finished work) and the template's `CODE_STYLE_GUIDE.md`; `REVIEW.md` with `/review-step`; `COLLABORATION.md` § Working style; `TODO.md` with Priority, Done, and rules for how an item moves and is written; and the hook `tools/before_writing.py`, run before each Write and Edit (`.claude/settings.json`), which gives a write its folder readme and its writing or code guide. `CLAUDE.md` now always loads only `AI_COLLABORATION_GUIDE.md` of the standards. The files stay at the repository root, not in the template's `workflow/` folder. `TODO.md` 83.

**Date:** 2026-12-13

**Alternatives considered:** moving the workflow files into `workflow/` as the template does (216 references in 56 files, and `tools/project_check.py`, `tools/docs_check.py` and `/full-check` rewritten, for no change in how the work is done); copying the template in whole (it would overwrite this project's own conventions and decisions).

**Why this choice:** The template is a later form of this project's own files, so its content fits without its layout. Stellata (`STELLATA.md`, `STELLATA_DEFINITIONS.md`, `FORM.md`) and `_CODE_STRUCTURE.md` are left out: using them means architecture work and a Contents block in every source file, each a step of its own. The hook gives only documents that exist, so it works without them.

**Reversible?** Yes; the hook is one entry in `.claude/settings.json`, and the other changes are Markdown.

**Reopened:** the files' place, by #94 the same day; Stellata, by #95 on 2026-12-14; `_CODE_STRUCTURE.md`, by #104 on 2026-12-14.

## 94. 2026-12-13 — The way of working lives in `workflow/`

**Decision:** `COLLABORATION.md`, `CONVENTIONS.md`, `REVIEW.md`, `TODO.md`, `docs/`, `global-standards/` and `tools/` move from the root into `workflow/`, laid out as in the solidopals project and the `wf-workflow` template. The root keeps `app/`, `README.md`, `CLAUDE.md`, `.claude/` and the git files. Inside `workflow/`, a path to another workflow file is read from `workflow/`; a path to anything else from the root. The project brief is renamed `docs/00-brief.md`, the template's name. The checks run as `app/.venv/bin/python3 -m workflow.tools.project_check`. Replaces #93's choice to keep the files at the root. `TODO.md` 85.

**Date:** 2026-12-13

**Alternatives considered:** keeping the root layout (#93: fewer changes, but a root where the way of working and the application sit side by side, and paths that differ from every other project using the template).

**Why this choice:** One layout across projects: the template and the other projects can be compared and updated folder against folder, and the root shows the application and one folder for how it is worked on.

**Reversible?** Yes; a move with `git mv` and a path prefix, checked by `tools/docs_check.py`.

## 95. 2026-12-14 — Stellata taken in; a readme only where one is needed

**Decision:** `STELLATA.md`, `STELLATA_DEFINITIONS.md` and `FORM.md` from the `wf-workflow` template are in `global-standards/`, unchanged, and `CLAUDE.md` loads them. `docs/03-architecture.md` § 1 Form answers them for this project: the hall is `backend/project/`, the porticos are API, Storage and Model, the hall has no front, and each top-level part has its level relative to `app/backend/`. It describes the structure that exists; the places where the code does not fit are `TODO.md` 86 to 89. `FORM.md` § 2's readme in every folder that holds more than one part is not followed: a folder gets a readme only when it has something that neither its `__init__.py` docstring nor § 1 says, such as a concept's fields, rules and open questions. Today that is `project/node/` and `identity/`. Reopens #93's choice to leave Stellata out. `TODO.md` 84.

**Date:** 2026-12-14

**Alternatives considered:** a readme in each folder that holds more than one part, as `FORM.md` § 2 says (about ten files, most repeating § 1 and the docstrings); a readme for each of the four sixes, `project/`, `api/`, `storage/` and `model/` (their `__init__.py` docstrings already say what each holds and its rules); `project010-rust-core`'s full § 1, a heading for every word of the principle (rules already in § 4 and `CONVENTIONS.md`, written again).

**Why this choice:** The principle gives the project's parts names that can be checked, and one place to read them, at the cost of one section. A readme that repeats a docstring is one more file to keep in step with the code; one is written when it says something the code and § 1 do not.

**Reversible?** Yes; Markdown only.

## 96. 2026-12-14 — A readme in each folder that holds more than one part

**Decision:** Each folder that holds more than one part gets a readme as `FORM.md` § 2 says: what belongs in it and its rules, then the principle's word for it, what that word is relative to, what holds it and what it holds. `docs/03-architecture.md` § 1 keeps the top level. A readme is written with the Step that tidies its folder (`TODO.md` 86, 91, 96 and 98 name `project/accounts/`, `backend/project/`, `app/ui/` and `app/`), not all at once. Reopens #95's choice of a readme only where one is needed. `TODO.md` 90.

**Date:** 2026-12-14

**Alternatives considered:** #95's rule, a readme only where a folder has something its `__init__.py` docstring and § 1 do not say (fewer files, but the form of each folder a level down is then written nowhere, and the folders without Python, such as `app/` and `app/ui/`, have no docstring to carry it); every readme written now, before the folders are tidied (each would describe a layout about to change).

**Why this choice:** Going through the codebase a level deeper (`TODO.md` 90) showed that most misfits sit inside the sixes, where § 1 does not reach. A readme per folder puts the form where the folder is changed, and writing it with the tidying Step means it describes the layout that stays.

**Reversible?** Yes; Markdown only.

## 97. 2026-12-14 — `foundation/` moved to a branch and removed

**Decision:** `app/backend/foundation/` (time and math, about 1,850 lines with its tests) is kept on the branch `parked/foundation` and removed from the code, with its `exclude` entry in `app/pyproject.toml` and Parallel paths P1 and P2. Nothing in the app imported it. `TODO.md` 89.

**Date:** 2026-12-14

**Alternatives considered:** keeping it in the code as the parked home for a sense of time the chat may need (it serves no part of the hall, `docs/03-architecture.md` § 1, and is read and checked by every pass over the code); removing it with only git history to find it by (harder to bring back); putting it to use now (no feature needs it).

**Why this choice:** A part that serves none of the hall is not part of it (`global-standards/FORM.md` § 3). A named branch keeps the code whole and easy to bring back when a feature needs it, at no cost to the code that runs.

**Reversible?** Yes; the branch holds the folder as it was.

## 98. 2026-12-14 — The demo's sandbox is chosen by the API, in Storage

**Decision:** `api/demo/check.py` points Storage at a visitor's sandbox, and makes and removes sandboxes, by calling `storage/sandboxes.py` directly, not through the hall. It is the one place the API reaches Storage without the hall; accounts, the account log and project ids go through `backend/project/` (`project/accounts/`). The seed tools likewise call Storage only to set the folder they work on (`use_folder()`) and the build's clock. `TODO.md` 86.

**Date:** 2026-12-14

**Alternatives considered:** a hall function that the API calls to choose the sandbox (the hall would then name the demo, a setting); moving the choice into Storage itself, read from the request (Storage would then know about sessions, which are the API's).

**Why this choice:** The sandbox is the setting the hall runs in, not something the hall does. The center names no setting (`global-standards/FORM.md` § 3, The front), so the setting is chosen outside it: by the API, which knows the session, in Storage, which knows the folders.

**Reversible?** Yes; one import in `api/demo/check.py`.

## 99. 2026-12-14 — `GET /api/model` reads the setting from Model directly

**Decision:** `api/app.py` imports `MODEL_IN_USE`, `PROVIDER` and `TEMPERATURE` from `model/client.py` and returns them from `GET /api/model`, which the Settings page shows. It is the one place the API reads Model without the hall; the chat reaches Model only through the hall (`panes/chat/reply.py` calls `send_chat()`). `TODO.md` 87.

**Date:** 2026-12-14

**Alternatives considered:** a hall function that returns the provider, model and temperature for the API (the hall would then name the provider, a setting).

**Why this choice:** Which provider and model answer the chat is the setting the hall runs in, chosen by `CHAT_PROVIDER` (#70), not something the hall does. The center names no setting (`global-standards/FORM.md` § 3, The front), so the API reads it where it is chosen, as with the demo's sandbox (#98).

**Reversible?** Yes; one import in `api/app.py`.

## 100. 2026-12-14 — What the model is sent is built in the hall

**Decision:** `conversation.py` and `chat_prompt.py`, which build what the model is sent from the project, move from `model/brief/` into the hall (`project/chat/`). `budget.py`, which fits a prompt to the model's context, stays in Model. The hall builds the text, and Model fits and sends it, so the import runs from the hall to Model only, as with Storage. This changes where #42 put the brief; Model keeps the wire and the fit. `TODO.md` 92.

**Date:** 2026-12-14

**Alternatives considered:** keeping the brief in Model, with the hall handing it plain data (Model would still know what a node, a change and a day are, so Model would still read the hall); keeping it as it is (the hall and Model import each other).

**Why this choice:** What the model is sent is made of the project: its tree, its changes and its chat turns. That is the hall's work, held in no portico. A portico faces one thing outside (`docs/03-architecture.md` § 1), and Model's is the language model: which provider, how much fits, how it is sent.

**Reversible?** Yes; two files and their imports move back.

## 101. 2026-12-14 — One clock, in Storage

**Decision:** Every saved time and every "Today" in text is read from `storage/clock.py`: `now()` and `now_utc()`. A tool sets it with `use()`, a ContextVar as with the folder in `storage/sandboxes.py`; the seed build sets it to the story's time in one call, and the server never sets it. `current_state/` reads it in place of `datetime.now()`, and the build no longer swaps `now_utc` in every module that imported it. `TODO.md` 93.

**Date:** 2026-12-14

**Alternatives considered:** a clock in the hall (Storage stamps `created_at` and `saved_at` itself and cannot import the hall); the hall passing every time down to Storage (each save would take one more argument, for a setting); keeping the swap in the build (it reached into every module, and missed `current_state/`).

**Why this choice:** The time is the setting the hall runs in, as the folder is, not something the hall does. The center names no setting (`global-standards/FORM.md` § 3, The front), so the clock sits beside the folder in Storage, which the hall already imports, and is set from outside as the folder is (#98).

**Reversible?** Yes; one file, and the callers' imports.

## 102. 2026-12-14 — The folder on the server's machine is read by the API

**Decision:** The folder dialog (`choose.py`), the walk (`walk.py`) and what it leaves out (`rules.py`), with their test, move from `project/tree/add_folder/` to `api/folder/`. The route `/api/choose-folder` moves from `routes/tree.py` to `routes/setting.py`; its URL stays. The folder route walks the path in the API and hands the hall a forest of names and paths, which `import_map_folder()` takes as `import_map_outline()` takes its forest. The hall no longer reads the disk. `TODO.md` 95, 103.

**Date:** 2026-12-14

**Alternatives considered:** the dialog beside `app/server.py` (the API would import the file that imports it); the dialog in the browser (it gives names and relative paths, never an absolute path, so nodes would lose their path; a larger step, kept in `TODO.md` § Ideas); a fourth portico for the folders on the server's machine (a change to the architecture's parts for about 100 lines); the hall keeping the walk (the folder on disk would still reach the hall without a portico).

**Why this choice:** Which machine the server runs on, and what a dialog there can show, is the setting the hall runs in. The center names no setting (`global-standards/FORM.md` § 3, The front), so the dialog sits outside it, as the demo's sandbox (#98) and the provider (#99) do. The folder on disk lies outside the hall, and what lies outside reaches the hall only through a portico (A portico); the API already holds the dialog, so the walk sits beside it, and the hall gets plain data in a shape it already has.

**Reversible?** Yes; three files and a test move back, and `import_map_folder()` takes a path again.

## 103. 2026-12-14 — Which folders get a readme, and how long it is

**Decision:** A folder gets a readme when it holds more than one part (`global-standards/FORM.md` § 2), counted in parts, not files: a folder that is one part split into several files, such as `ui/src/panes/canvas/zoomAndPan/`, gets none. The readme is short: first what belongs in the folder and its rules, in plain words, then the principle's five fields, **Word**, **Relative to**, **Test**, **Held by** and **Holds**. A longer readme is written only for behaviour the code does not show. [[03-architecture]] § 1 lists every readme, so which ones should exist can be checked. `FORM.md` is not changed. `TODO.md` 104.

**Date:** 2026-12-14

**Alternatives considered:** a readme in every folder with more than one file (about fifteen more in `ui/src/` alone, most repeating `ui/README.md`); one readme for all of `ui/src/` (against `FORM.md` § 2); `project010-rust-core`'s `FORM.md`, whose role folders each have a card of the five fields (an older, rewritten version of the file: it differs from the `wf-workflow` template this project's copy matches, and would break the references to `FORM.md` § 2 and § 3).

**Why this choice:** It follows the readmes of `project010-rust-core`, a short card for each folder that holds parts and a long readme only where the code does not show the behaviour, within this project's own `FORM.md` § 2. Counting parts, not files, keeps a readme where a reader needs to know what goes where, and none where a first line already says it.

**Reversible?** Yes; readmes are added or removed, and the list in [[03-architecture]] § 1 follows.

## 104. 2026-12-14 — `_CODE_STRUCTURE.md` taken in

**Decision:** `global-standards/_CODE_STRUCTURE.md` from the `wf-workflow` template is in this project, unchanged. `CLAUDE.md` and `REVIEW.md` name it with `CODE_STYLE_GUIDE.md`, and `tools/before_writing.py` gives it before a write to source code. Every source file in `app/backend/` and `app/ui/src/` is to have a Contents block that matches its numbered sections. The check that `_CODE_STRUCTURE.md` § 4 asks for, and the files that do not yet follow it, are `TODO.md` 113. Reopens #93's choice to leave it out.

**Date:** 2026-12-14

**Alternatives considered:** leaving it out (#93: no work, but Contents blocks that are kept by hand and can drift from the code, as `TODO.md` 107 found).

**Why this choice:** The same standards as the template and the other projects that use it, and a structure in each file that a check can hold to the code.

**Reversible?** Yes; one Markdown file, and its name in `CLAUDE.md` and `REVIEW.md`.

## See also

- [[03-architecture]]
- [[02-product]]
