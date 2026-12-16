The agent will forget everything between sessions, so the plan has to live in the repo. Every session should start by reading two files, do one small, checkable chunk of work, update those files, and commit. Below is how I'd set that up.

## The two files that carry memory between sessions

**`docs/i18n/CONVENTIONS.md`**: the rules, written once in Phase 0 and rarely changed:
- Library and setup (I'd use `react-i18next`: it's the most common choice, so the agent knows it well).
- How keys are named, e.g. `screenName.section.purpose` → `checkout.summary.totalLabel`. Keys describe what a string is for, not what it says.
- One translation file per screen group (namespace): `locales/en/checkout.json`, `locales/hi/checkout.json`, and so on.
- How to handle the hard cases: variables, plurals, strings with links or bold text inside them, dates, numbers, currency (see the examples further down).
- What not to extract: log messages, test IDs, CSS class names, analytics event names.

**`docs/i18n/PROGRESS.md`**: the to-do list and logbook:
- A table of all ~120 screens with their file paths, grouped into batches, and a status for each: `todo` / `extracted` / `verified`.
- A short "Notes for next session" section at the bottom: open questions, odd cases found, anything left half-done.

## The prompt for every session

Give the agent the same prompt each time, so it never has to guess where it is:

> Read `docs/i18n/CONVENTIONS.md` and `docs/i18n/PROGRESS.md`. Take the next batch marked `todo`. Extract all user-facing strings in those screens to English keys following the conventions. Do not touch any other screens. Run `npm run lint && npm test && npm run build`. Update PROGRESS.md (statuses + notes), then commit with message `i18n: batch N`. Stop after one batch.

"Stop after one batch" matters: it stops the agent from running on until it times out halfway through a file.

## Phases

**Phase 0: Setup (1 session, check this one yourself)**
1. Install `i18next`, `react-i18next`, and a language detector. Wire up the provider and a language switcher.
2. Create empty `en`/`hi`/`ta` locale folders and lazy-load namespaces so users don't download all three languages.
3. Add `eslint-plugin-i18next` with the `no-literal-string` rule, as a warning at first. This gives the agent (and you) an exact list of what's still hard-coded, instead of relying on its memory.
4. Write CONVENTIONS.md and generate PROGRESS.md. The agent can build the screen list by scanning the routes.
5. Convert **one** screen fully as the reference example, and link it from CONVENTIONS.md. Later sessions copy this pattern, and that keeps the work consistent better than any written rule.

**Phase 1: Extraction (~15–25 sessions)**
- Batches of about 5–8 screens, or fewer when screens are large. Size batches by line count, not screen count. If a session times out, halve the batch size.
- Do shared components (buttons, nav, form validation messages, error toasts) first, so later screens can reuse those keys.
- English only in this phase. The app should look exactly the same afterward, and that makes each batch easy to check.

**Phase 2: Pseudo-localization check (1–2 sessions)**
- Add a fake locale that wraps and stretches every string (`[Ťöţåļ ļåƀéļ ~~~~]`). Click through the app in it: anything not stretched is still hard-coded, and anything that breaks the layout will break in Tamil too.
- Switch the lint rule from warning to error, so nothing new gets hard-coded.

**Phase 3: Translation (mostly people, not the agent)**
- Send `en/*.json` to professional translators or a translation platform (Crowdin, Lokalise, Phrase), with screenshots or notes for strings that are unclear without context.
- If you start with machine translation to save money, have a native speaker review it. UI text in Hindi and Tamil machine-translates poorly: too formal, wrong register, odd word choices.
- The agent's job here is narrow: check that every key exists in all three files, that `{{variables}}` match, and that no file is malformed. A small script in CI can do this.

**Phase 4: Language-specific fixes and QA (a few sessions)**
- **Fonts:** load Noto Sans Devanagari and Noto Sans Tamil (or check that your current font covers both scripts). Missing glyphs show as boxes.
- **Text length:** Tamil strings are often much longer than English. Expect wrapping and overflow in buttons, tabs, table headers, and anything with a fixed width.
- **Line height:** both scripts have tall vowel marks that get clipped by tight `line-height` or `overflow: hidden`.
- **Numbers and dates:** use `Intl.NumberFormat` / `Intl.DateTimeFormat` with the active locale. `hi-IN` uses Indian digit grouping (1,00,000), and dates come out in each language's format.
- **No right-to-left work needed.** Both scripts read left to right.
- Save `<html lang>` and the chosen language between visits (localStorage or user profile).

## Patterns to put in CONVENTIONS.md

These are where agents most often go wrong, so give the agent examples rather than just rules:

```jsx
// ❌ Concatenation: word order differs in Hindi/Tamil (verb comes last)
{"Welcome back, " + name + "!"}
// ✅
{t('home.greeting', { name })}         // "Welcome back, {{name}}!"

// ❌ Building plurals by hand
{count} item{count !== 1 && 's'}
// ✅ i18next plural keys: items_one / items_other
{t('cart.items', { count })}

// ❌ Splitting a sentence around a link
<>By continuing you agree to our <a>Terms</a>.</>
// ✅ <Trans> keeps the sentence whole for translators
<Trans i18nKey="signup.terms" components={{ link: <a href="/terms" /> }} />
// "By continuing you agree to our <link>Terms</link>."
```

Also: never reuse a key just because the English text matches. "Open" as a button and "Open" as a status may need different words in Tamil.

## How you check the work without reading every diff

- Lint warnings for hard-coded strings should go down after every batch. Have the agent record the count in PROGRESS.md.
- Build and tests pass on every commit.
- Spot-check one screen per batch in the browser. The English UI should look unchanged.
- In Phase 2, the pseudo-locale walk-through catches anything the agent missed or skipped.

If you tell me which router and state library you use, and whether you have any existing test coverage, I can draft the actual CONVENTIONS.md and the Phase 0 prompt for you.

Want me to put this on a Whiteboard?
