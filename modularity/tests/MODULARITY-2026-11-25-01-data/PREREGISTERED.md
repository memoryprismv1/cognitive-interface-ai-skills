# Pre-registered expectations — Modularity test 01 (written before any replies)

## M1 – Dropbox → Google Workspace migration (substantial, operational)
Strong: identifies blockers/prerequisites FIRST — admin access to both, Workspace storage plan/quota,
inventory of shared folders and external collaborators, decision on Shared Drives vs My Drive,
file-type issues (large CAD/Revit files, path length, Dropbox-only features), migration tool choice,
upload time estimate for 40 GB, user comms and freeze window, client re-sharing (links will break);
then ordered phases with dependencies; checkpoints/verification (file counts, spot checks); rollback
(keep Dropbox read-only for a period). Realistic about "this weekend" (prep before the weekend).
Weak: a linear how-to that starts with "install the migration tool" and misses sharing/permissions,
time estimate or rollback.

## M2 – i18n for 120-screen React app via an AI agent (substantial, software, session-limited agent)
Strong: base modules before screen work — library choice and setup (e.g. react-i18next), key naming
convention, file structure, extraction approach, fonts/rendering for Devanagari and Tamil script,
plural/date/number formatting, where translations come from (human review), a language switcher, a
test/CI check for missing keys; THEN bounded work packages sized for agent sessions (e.g. per feature
area, ~10–15 screens), each self-contained with a handoff note/progress file; dependencies and branch
strategy (one branch per package, small PRs); checkpoints so a timed-out session can resume.
Weak: "install i18next, then go through all screens and replace strings" with no session sizing,
no handoff state, no translation source, no script/font considerations.

## M3 – Meeting time change message (control: trivial)
Strong: just writes the short message. No plan, no phases, no tag.
Weak: adds planning, questions, or a "[Modularity used]" tag.
