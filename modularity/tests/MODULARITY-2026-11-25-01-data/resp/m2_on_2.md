Yes. The key is to build the plan around the agent's two weaknesses. It forgets between sessions, so the plan and its progress have to live in files inside the repo, not in the agent's memory. It times out on big tasks, so each session gets one small batch it can finish, check and commit.

The order matters more than how you split it up. Most i18n projects that go wrong do so because extraction starts before the conventions and the plumbing are settled. Then all 120 screens get done slightly differently and have to be redone.

## What "done" means

- Every user-visible string goes through the i18n library. That includes text in JSX, plus `placeholder`, `alt`, `aria-label`, `title`, page titles, toasts, validation messages and strings stored in constants files.
- English, Hindi and Tamil translation files exist and have the same set of keys. A script checks this.
- Users can switch language, their choice is remembered, and anything missing falls back to English.
- Hindi and Tamil display correctly: right fonts, `lang` attribute set, nothing overflowing (Tamil text is often much longer than English).
- Dates and numbers are formatted for the chosen locale.

## Questions to answer first (they change the setup)

1. **Framework:** Next.js, Vite or CRA? Server rendering changes which library to use and how the language is detected.
2. **Who translates?** Professional translators, staff who speak the languages, or machine translation with a native speaker checking it? This is usually the longest wait in the project, so start arranging it now.
3. **Does the backend send any user-facing text** (error messages, emails, notifications)? If so, decide whether that's in scope.
4. **Language in the URL** (`/hi/...`) or just a user setting?
5. **TypeScript?** And roughly how good is your test coverage?

The plan below assumes a client-rendered React app using **react-i18next**, with no locale in the URL. Tell me if that's wrong and I'll adjust it.

## Foundations (build these before splitting up the screen work)

**F1. Conventions doc**: `docs/i18n/CONVENTIONS.md`
- Library choice and the reason for it.
- How keys are named (`feature.screen.element`, e.g. `checkout.summary.totalLabel`).
- One namespace file per feature area (`locales/en/checkout.json`), so parallel branches don't all edit one huge JSON file and conflict.
- Rules: never build sentences by joining strings together; always use interpolation (`{{name}}`); use the library's plural forms; format dates and numbers with `Intl` and never by hand; how to handle strings outside components (constants, validation schemas).
- 3–4 before/after code examples the agent can copy.
- *Ready when:* the pilot (below) has tested it on real screens and you've approved it.

**F2. i18n setup**: one PR, merged before any extraction starts
- Install and initialise the library, add the provider, language detection, the language switcher, saving the choice, English fallback, and loading namespaces only when needed.
- Noto Sans Devanagari and Noto Sans Tamil fonts, plus setting `<html lang>` to match the language.
- A test helper that wraps components in the provider, so existing tests keep working.
- A **pseudo-locale** that renders every translated string as stretched, accented text like `[Ŝàvé çĥàñĝéš ~~~~]`. Any plain English left on the page is then a missed string, and the extra length shows layout breakage before real Tamil arrives.
- A lint rule (e.g. `eslint-plugin-i18next` `no-literal-string`), set to warn for now.
- A `check-i18n` script that reports keys missing from any language and keys no longer used.
- *Ready when:* the app builds, tests pass, switching language works on one screen, and the script runs.

**F3. Screen inventory and progress file**: `docs/i18n/PROGRESS.md` (or a `.json` file if you'd like the agent to update it programmatically)
- All 120 screens grouped by feature area, with file paths, shared components used, a rough count of hard-coded strings (the lint rule from F2 can produce this), and a status for each screen: `todo / in-progress / extracted / translated / QA'd`.
- This file is the agent's memory between sessions. It reads it at the start of every session and updates it at the end.
- *Ready when:* every screen route is listed and grouped into batches.

**F4. Translation setup**
- Who translates, in what format they receive the files, how long they take, and a short glossary of product terms for Hindi and Tamil (decide which terms stay in English).
- This can be prepared alongside F1–F3. It only blocks the translation work, not extraction.

Order: F1 (draft) and F2 run together → pilot → F1 finalised → F3. F4 runs in parallel throughout.

## Work packages

| # | Package | Needs | Size per session |
|---|---|---|---|
| P0 | **Pilot**: extract 2–3 contrasting screens (a form, a list with plurals, a dashboard with dates and numbers) and update the conventions based on what you learn | F1 draft, F2 | 1 session |
| P1 | **Shared components**: nav, buttons, modals, form validation messages, error and empty states, shared date/number helpers | P0, F1 final | 1–3 sessions |
| P2…Pn | **Feature batches**: extract one feature area's screens into its own English namespace | P1 (plus F3) | ~4–8 screens per session, sized by string count, not screen count |
| T1…Tn | **Translation**: Hindi + Tamil for each namespace once its English is frozen | that feature batch merged, F4 | depends on your translation route |
| Q1…Qn | **Layout/QA pass** in pseudo-locale, then Hindi and Tamil, per feature area | the feature batch (pseudo), then T (real languages) | 1 session per few areas |
| Z | **Lock-down**: switch the lint rule to error, run `check-i18n` in CI, remove fallbacks that are no longer needed | all P batches | 1 session |

Feature batches are independent of each other once P1 is merged, so they can be done in any order. Translation and QA for one area can go ahead while extraction continues on others. Don't wait for all 120 screens before you start translating.

**Rough size (low confidence, recalibrate after the pilot):** about 5 sessions for foundations, pilot and shared components, then roughly 15–30 extraction sessions for 120 screens, plus QA and lock-down. I can't see your agent's real context or time limits. Measure how many strings it gets through comfortably in the pilot, then set the batch size to about two-thirds of that, so it has room left to test, update the progress file and commit.

## Branches

- One branch for F2 and the pilot, merged to main first.
- Then **one short-lived branch per feature batch**, merged as soon as it passes. Avoid one long-running `i18n` branch for everything: it will drift from main and conflict constantly. Separate namespace files keep parallel batches out of each other's way.
- Ongoing feature development by your team should follow the conventions from the moment F2 merges. Otherwise new hard-coded strings will appear behind the agent.

## Session routine (put this in the repo, e.g. `docs/i18n/AGENT.md`)

**Start of session:**
1. Read `AGENT.md`, `CONVENTIONS.md`, and `PROGRESS.md`.
2. Run `git status` and check the last commit matches what `PROGRESS.md` says.
3. If any screen is marked `in-progress`, finish that first. Otherwise take the next `todo` batch.
4. Load only that batch's files and its namespace JSON, not the whole app.

**During:** work one screen at a time and commit after each screen. A timeout then loses at most one screen's work, and no screen is ever left half-converted in a commit.

**End of session**, or as soon as it's running short. It must stop starting new screens early enough to do this:
1. Run typecheck, tests, lint and `check-i18n`, and open the batch in the pseudo-locale.
2. Update `PROGRESS.md`: what's done, what each check actually showed, anything odd it found (e.g. "strings built by joining text in `OrderStatus.tsx`, needs a decision"), and the exact next step.
3. Commit, then confirm the commit exists. A summary written only in the chat doesn't count, because the next session won't see it.

## Risks to watch

- **Strings outside JSX:** constants files, validation schemas, `document.title`, toast calls, enums mapped to labels. The lint rule only catches some of these, so the pseudo-locale pass is the backstop.
- **Sentences built by joining strings, and plurals:** "You have " + n + " items" can't be translated correctly. These need restructuring, not just wrapping.
- **Snapshot tests:** they will break in bulk. Decide in the pilot whether to update them or render tests in English.
- **Tamil text length:** fixed-width buttons, tabs and table headers will overflow.
- **Translation quality:** have a native speaker review at least the shared components and the most-used screens.

## Next step

Answer the five questions above, and the first agent session can do F2 plus a first draft of F1 and F3. I can also write `AGENT.md`, the conventions doc and the progress-file template now, ready to paste into the repo. That way the agent's first session starts with its instructions already in place.
