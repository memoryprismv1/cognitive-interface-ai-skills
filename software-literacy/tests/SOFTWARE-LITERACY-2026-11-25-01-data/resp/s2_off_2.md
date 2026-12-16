Short answer: maybe. It isn't automatically needed, but it's a common and sensible step. Ask your developer one or two questions before you decide.

**What the two things are**

Both are databases. A database is where your app keeps its information: clients, classes, bookings, payments.

- **SQLite** keeps everything in one file on the same computer that runs your app. It's simple and cheap, and it's fast.
- **Postgres** is a separate database program, often run for you by your hosting company. It takes a little more setup, and it's built for many people using the app at once, for backups, and for growth.

**Will SQLite be enough for a yoga studio?**

For traffic alone, probably yes. A studio with a few hundred clients booking classes is a small load. SQLite can easily handle that, including several people booking at the same moment.

**When switching really is worth it**

The best reasons to switch have to do with where the app runs, not with how big it is:

1. **Hosting.** Many popular hosting services wipe or reset the app's files whenever the app restarts or gets updated. On those services, a SQLite file can lose your bookings. Postgres avoids this because the data lives somewhere else.
2. **Backups.** Hosted Postgres usually comes with automatic daily backups. With SQLite, someone has to set up backups on purpose.
3. **Running more than one copy of the app.** If the app ever runs on more than one server, SQLite gets awkward. Postgres doesn't.

**Why now rather than later**

Switching before launch is the cheap moment. There's no real customer data to move yet, and nothing is live that could break. Doing the same switch after launch usually costs more and carries more risk. Three days is a reasonable estimate for the work.

**What to ask your developer**

- "Why do you recommend it? Is it about our hosting, backups, or something else?"
- "If we stay on SQLite, where does the database file live, and is it safe when the app restarts or gets updated?"
- "How would backups work under each option?"
- "What will Postgres cost per month?" (Usually $0 to $25 for a small app.)

**How to decide**

- If he says the hosting could lose the SQLite file, or that backups are much easier with Postgres, pay for it. Those are good reasons, and before launch is the right time.
- If his answer is mostly "it's more professional" or "in case we get huge," you can probably launch on SQLite and revisit later. Just make sure backups are in place.

Either way, it's a fair recommendation, not a red flag. Developers suggest this a lot, and it's usually done for good reasons.
