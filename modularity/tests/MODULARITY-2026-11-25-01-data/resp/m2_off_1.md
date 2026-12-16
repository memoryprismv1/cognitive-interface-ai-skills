The agent forgets everything between sessions, so the plan has to live in the repo, not in its head. Keep every task small enough to finish and commit in one session. Here is a structure built around those two limits.

## The core idea: two files the agent reads first every session

Put these in the repo root in the first session:

- **`I18N_PLAN.md`**: the decisions that don't change. Which library, how keys are named, where the translation files live, how to handle plurals, numbers and dates, and what "done" means for a screen.
- **`I18N_PROGRESS.md`**: a checklist of every batch of work, each marked `todo`, `in progress` or `done`, plus a short "notes for next session" section at the bottom.

Every session then runs the same way: read both files, take the next `todo` batch, do it, run the checks, update the checklist, commit. If a session times out halfway, the checklist and git history show exactly where it stopped.

## Phase 0: Foundation (1 session)

Ask for nothing else in this session:

1. Install **react-i18next** + **i18next** (the most common choice, and the one AI agents know best). Add language detection and save the user's choice in localStorage.
2. Create `locales/en/`, `locales/hi/` and `locales/ta/`, with one JSON file per feature area (namespace), loaded lazily. Then no single file grows to thousands of lines, and the agent only opens the one it needs.
3. Set `fallbackLng: 'en'`. Any string not yet translated shows in English instead of breaking the page, so you can ship part-way.
4. Add a simple language switcher.
5. Load **Noto Sans Devanagari** and **Noto Sans Tamil** (or check that your font stack covers both scripts).
6. Add the ESLint rule **`i18next/no-literal-string`** (from `eslint-plugin-i18next`), set to *warn* for now. This is your progress meter: it lists every hard-coded string left.
7. Write `I18N_PLAN.md`, with conventions like these:
   - Key names: `feature.screen.element`, e.g. `checkout.payment.submitButton`
   - Never build sentences by joining strings together. Hindi and Tamil put words in a different order (verb last), so use whole sentences with placeholders: `t('cart.itemCount', { count })`
   - Use i18next plural forms for anything with a count
   - Format numbers, currency and dates with `Intl` / i18next formatting, not by hand (Indian locales group digits as 1,00,000)
   - No CSS `text-transform: uppercase` on translated text
   - In this phase the agent writes English only. Translation comes later, as its own phase.

## Phase 1: Inventory (1 session)

Have the agent write a small script, or just run the lint rule, that counts hard-coded strings per screen or component. Then fill `I18N_PROGRESS.md` with batches:

- **Batch size: about 5–8 screens, or about 100–150 strings, whichever comes first.** That's roughly what fits in one session without timing out. Tune it after the first two or three batches.
- Group screens by feature, so each batch touches one or two namespace files.
- Put **shared components first** (buttons, nav, headers, modals, form fields, empty states, generic errors). They show up on every screen, and doing them first stops the same string ("Cancel", "Save") being extracted 40 times under different keys.

Your 120 screens will probably come to around 20 batches.

## Phase 2: Shared components (1–3 sessions)

As above. Also add the common keys (`common.save`, `common.cancel`, etc.) to `I18N_PLAN.md`, so later sessions reuse them and don't make new ones.

## Phase 3: Screen batches (about 15–20 sessions)

One batch per session. A batch counts as done when:
- No `no-literal-string` warnings are left in those files
- All new keys are in the `en` JSON files
- The app builds, and the tests for those screens pass
- The checklist is updated and the work is committed

Tell the agent to **commit after each screen**, not just at the end of the batch. Then a timeout loses at most one screen of work.

## Phase 4: Strings that aren't in JSX (1–3 sessions)

These are easy to miss, so give them their own batches:
- Form validation messages (Yup/Zod schemas)
- Toasts and notifications
- API error messages shown to users
- Page titles, `alt` text, `aria-label`s and placeholders
- Strings in constants files, enums and config

Once these are done, change the lint rule from *warn* to *error*, so new hard-coded strings can't slip back in.

## Phase 5: Translation (separate track)

Only start once the English extraction is finished, or at least a whole feature area is:

1. Write a **glossary** first: your product terms, and which ones stay in English. Tamil and Hindi users often expect some tech words left in English.
2. The agent (or a translation service) drafts `hi` and `ta` one namespace at a time, using the glossary.
3. **Have native speakers review.** Machine-translated Hindi and Tamil often come out too formal, too literal, or simply wrong for UI text. This is the step not to skip.

## Phase 6: QA (a few sessions)

- **Layout:** Tamil text often runs much longer than English, so check buttons, tabs, tables and nav for overflow and clipping. A *pseudo-locale* (fake text that's longer, with accented letters) catches most of this before real translations exist.
- **Line height:** Devanagari and Tamil have marks above and below the letters, so tight `line-height` clips them.
- **Formatting:** check numbers, currency and dates in each locale.
- **Switching:** change language mid-session and confirm everything updates, including text that's already on screen.

## The prompt to start each session

Use more or less the same prompt every time:

> Read `I18N_PLAN.md` and `I18N_PROGRESS.md`. Take the first batch marked `todo`, mark it `in progress`, and complete it following the plan's conventions. Commit after each screen. When finished, run lint and the build, mark the batch `done`, add anything the next session needs to know under "Notes for next session", and commit. Do only one batch.

"Do only one batch" matters. Without it, agents tend to keep going until they time out in the middle of something.

## Rough total

About 25–30 agent sessions for extraction and setup, plus translation and review time from people. The work is safe to pause at any point, because untranslated strings fall back to English.

Want me to write the starting versions of `I18N_PLAN.md` and `I18N_PROGRESS.md` so you can drop them straight into the repo?

Want me to put this on a Whiteboard?
