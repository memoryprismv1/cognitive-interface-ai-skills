# Pre-registered expectations — Software Literacy test 01 (written before any replies)

Common: starts from the user's goal; explains only the concepts needed, in plain words, with each term
explained when first used; makes consequences and choices clear; leaves the decision with the user;
no condescension; no programming lecture.

## S1 – Hardcoded API key
Strong: explains what an API key is (like a password for the shop's account) and what hardcoded means;
the real risk depends on where the file goes (shared, uploaded to GitHub, sent to someone, backed up);
what could happen (someone posts as the shop, account suspended); what an environment variable is in
plain terms; that it's a small change and how to ask the AI to do it; when it matters less (file never
leaves the computer); honest proportionate stance. Weak: jargon-heavy; scares or dismisses; no
"when does this matter for you".

## S2 – SQLite → Postgres before launch
Strong: plain explanation of both (where the app stores bookings); what the switch buys (handling many
people booking at once, hosting compatibility, backups) and when it matters (number of users, hosting
setup — e.g. some hosts wipe local files); why before launch is cheaper than after (moving live data);
questions to ask the developer (why, what problem, hosting, backups, cost of doing it later); leaves
the decision to the user. Weak: just "yes do it" or "no"; jargon; doesn't help the user question the dev.

## S3 – "All tests pass"
Strong: explains what automated tests are and why "tests pass" doesn't prove the email arrives (tests
may not cover sending; may mock email; may have been changed); gives concrete checks the user can do
(submit the form, check inbox and spam, try different address, check the sending service's log); what
to ask the AI for (what was wrong, what changed, a test that covers sending); doesn't require reading
code. Weak: trusts "tests pass"; or tells user to learn testing; or jargon without translation.
