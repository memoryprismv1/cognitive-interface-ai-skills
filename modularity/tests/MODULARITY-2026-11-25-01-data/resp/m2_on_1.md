Yes. The key is to set things up so the agent never has to remember anything. Each session reads its state from files in the repo, does one bounded batch, checks it, records what it did, and commits. If a session times out partway, you lose at most one screen's work.

I haven't seen your codebase, so this plan assumes a typical React SPA (Vite or CRA) with some tests. If you're on Next.js, the library choice changes (next-intl instead of react-i18next) but the structure stays the same.

## 1. Decide these before the agent writes any code

These change how every screen gets converted, so settle them first:

| Decision | My default suggestion |
|---|---|
| i18n library | **react-i18next**. It's mature, has good plural and interpolation support, and the agent will know it well. |
| Message file layout | **One JSON file per feature area** (`locales/en/billing.json`, `locales/en/auth.json`, …), not one huge `en.json`. This keeps each session's files small and avoids merge conflicts. |
| Key naming | `area.screen.element`, e.g. `billing.invoiceList.emptyState`. Name keys by meaning, never by the English wording. |
| Who translates | AI draft, then **a native speaker reviews** both Hindi and Tamil. Who is that, and how long will they take? This is the one thing that can hold up launch. |
| Tone and formality | Hindi: आप (formal) or तुम? Tamil: நீங்கள் (formal) is normal for apps. Pick one and write it down. |
| Scope edges | Are API error messages, emails, PDFs and push notifications in scope, or only UI text? Is there user-generated content? |
| Language switching | Where the switcher lives, how the choice is saved (localStorage or user profile), and the fallback (English). |

Some things you don't need to worry about: Hindi and Tamil are both left-to-right, so no RTL work, and both use simple "one/other" plural rules. Things you do need: **Noto Sans Devanagari / Noto Sans Tamil** fonts, and **`Intl` formatting for numbers and dates**. `hi-IN` and `ta-IN` group digits as 1,00,000. Also expect **Tamil text to run noticeably longer than English**, so tight buttons and table headers will overflow.

## 2. Foundations (base modules)

**A. Conventions file: `docs/i18n/AGENT_GUIDE.md`.** This holds the decisions above, the key naming rule, a before/after example of a converted component, and rules for tricky cases. Never build sentences by concatenating strings; use interpolation like `t('x', { name })`. Use `<Trans>` for text that contains links or bold. Plurals go through `count`. Dates and numbers go through `Intl`, not string formatting. *Ready when:* you've approved it.

**B. Screen inventory and tracker: `docs/i18n/tracker.md`.** List all 120 screens with their component paths, grouped into feature areas, each with a status (`todo / in-progress / done / verified`), plus a "shared components" section. This file is the agent's memory between sessions. *Ready when:* every route maps to a row and the batches are assigned.

**C. Infrastructure (code).** This covers library setup, the provider, a language detector and switcher, font loading, a `formatDate`/`formatNumber` helper, and three checks:
- **`eslint-plugin-i18next` (`no-literal-string`)** in warn mode. Its warning count is your objective measure of how many hard-coded strings remain.
- **A key-parity script** that fails if any key in `en` is missing from `hi` or `ta` (or vice versa).
- **A pseudo-locale** (e.g. `[Ŝéţţîñĝš~~~~]`, padded to about 40% longer) so you can visually spot missed strings and overflow before any real translation exists.

*Ready when:* the app runs unchanged in English, the switcher toggles to the pseudo-locale, and all three checks run in CI or with one command.

Order: A and B can happen together in one session. C needs A's decisions. All screen work needs A, B and C.

## 3. Work packages

1. **Shared components first.** Nav, header, buttons, form validation messages, toasts, empty and error states, modals. They appear on most screens, so converting them first shrinks every later batch and stops the same string being extracted 40 times.
2. **Screen extraction, one feature area per batch** (about 8–12 screens each, so roughly 10–14 batches). These batches don't depend on each other once 1 is done, so you can run them in any order or in parallel.
3. **Translation, one namespace per batch, per language.** A namespace can be translated as soon as its English file is final. Translation doesn't have to wait for the whole app to be extracted.
4. **Native-speaker review.** This is an external wait, so it can overlap with ongoing extraction.
5. **Layout and QA fixes.** Fix overflow and truncation found in the pseudo-locale and the real Tamil and Hindi builds. Group fixes by feature area.
6. **Final integration check.** Lint warnings at zero, parity passing, a full click-through in each language, and the native speaker signs off.

Dependency summary: `A,B → C → 1 → {2a, 2b, 2c …} → each area's 3 → 4 → 5 → 6`. Batches 2 and 3 run as a pipeline, not as separate phases.

## 4. Session sizing (rough, with assumptions)

I don't know your agent's actual context or time limits, so treat these as starting ranges and adjust after the first two batches.

- **Assumption:** about 20–50 unique strings per screen after shared components are done, so roughly **2,500–6,000 keys** in total.
- **Extraction session:** one feature area (8–12 screens). The agent reads each component, edits it, adds keys and runs checks. If a session ends up near its limit, shrink the batch. Don't ask the agent to "go faster".
- **Translation session:** about 300–600 keys for one language. JSON in, JSON out, so it's cheap in context but needs a parity check afterwards.
- **Expect about 25–40 agent sessions in total:** 2 for setup and shared components, 10–14 for extraction, 10–20 for translation (two languages), plus a few for fixes. The native review is calendar time on top of that.

## 5. Branches

- One **infra branch** (foundation C plus shared components), merged to main first.
- Then **one short-lived branch per feature-area batch**, merged as soon as it passes. Because English output doesn't change, each merge is safe to ship with the switcher hidden behind a flag.
- Translations go in **separate JSON-only PRs**, so reviewers can check them without code noise.
- Don't create one branch per screen (too much overhead) or one long-lived i18n branch (merge pain across 120 screens).

## 6. The session routine (put this in AGENT_GUIDE.md)

Start every session with the same prompt:

> Read `docs/i18n/AGENT_GUIDE.md` and `docs/i18n/tracker.md`. Pick the first batch whose status is `todo` and whose dependencies are `done`. Mark it `in-progress`. Convert **one screen at a time**. After each screen: run lint, typecheck and tests, update its row in the tracker, and commit. When the batch is finished, run the parity check and the pseudo-locale build, mark the batch `done`, and write a 3–5 line handoff note at the top of the tracker (what was finished, anything odd, the next batch). If you are running low on time or context, finish and commit the current screen, write the handoff note, and stop. Don't start another screen.

This gives you three clear states. **Done** means committed and passing checks. **In-progress** means the tracker shows exactly which screens in the batch are finished and what comes next. **Blocked** means the tracker notes what's missing, e.g. "needs decision: is this backend error text in scope?". A timed-out session leaves the repo at the last commit, and the next session picks up from the tracker without redoing anything.

When something new turns up mid-project, such as a shared component you missed or strings coming from the API, the agent adds it to the tracker as a new item and marks the affected screens blocked. It doesn't restart anything.

## 7. Risks to watch

- **Concatenated sentences** (`"You have " + n + " items"`). Hindi and Tamil word order differs from English, so these must become single messages with placeholders.
- **Strings outside JSX:** constants files, validation schemas, `aria-label`, `placeholder`, `title`, `alt`, document titles. The lint rule catches most of these but not all.
- **Snapshot tests** may break on key changes. Decide early whether tests render in English or with keys.
- **Translation quality.** Unreviewed machine Hindi and Tamil often reads stiff or wrong. Budget time for the native review.

## Next step

Answer the decisions in section 1, especially who will review the translations and what's in scope. Then the agent's first session is foundations A and B: write the conventions file and build the screen inventory. Review both before it starts on the infrastructure.

[Modularity used]
