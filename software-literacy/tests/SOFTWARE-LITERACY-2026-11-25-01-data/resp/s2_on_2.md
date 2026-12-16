Short answer: you may not need it for traffic reasons, but it could be worth doing for other reasons. Before you agree, ask your developer one question: **"What specific problem does this solve for us?"** His answer will tell you whether the 3 days are worth it.

**What the two things are**

Both are **databases**: the part of your app that stores information such as class schedules, client accounts and bookings.

- **SQLite** keeps all that information in a single file that sits next to the app on the same computer (server). It's simple and has very little to set up. It's also used far more widely than people think, so it isn't a "toy".
- **Postgres** (short for PostgreSQL) is a separate database program that runs as its own service. The app connects to it. It takes more setup, but it's built for many people using it at once and comes with more tools for backups and growth.

"Migrating" here means moving the app, and any data already in it, from one to the other.

**Why he might be recommending it**

How busy your studio is probably isn't the reason. A yoga studio's bookings are a small load, and SQLite can handle that. The more likely reasons are:

1. **Where the app will be hosted.** Many popular hosting services wipe or reset the app's files whenever it restarts or gets updated. If the database is a file there, **your bookings could disappear**. This is the most important thing to check. If your host works this way, a separate database like Postgres isn't optional.
2. **Backups.** Most hosts offer Postgres as a managed service with automatic backups. You can back up SQLite too, but someone has to set that up on purpose.
3. **Several people booking at the same moment.** SQLite lets only one change be saved at a time. At your scale that's rarely a problem, but a rush at 7am when a popular class opens could cause occasional errors if the app isn't set up for it.
4. **Room to grow.** If you later add more locations, payments or a separate staff app, Postgres is easier to build on.

**Why "before launch" matters**

Switching now is the cheap option. There's no real customer data to move yet, and nobody gets disrupted if something goes wrong. Switching later means moving live bookings and client details carefully, usually costs more, and carries a risk of losing or mixing up data. So if you're likely to need Postgres eventually, now is the time.

**What it trades off**

- Cost: 3 days of his time, plus possibly a small monthly fee for a hosted Postgres database. Ask how much that is. Often it's somewhere between free and around $20 a month at your size.
- Launch risk: any change this close to launch can bring in new bugs. Ask him to leave time to re-test bookings from start to finish afterwards.
- Hard to undo? Not really. It's a fairly common, well-understood change, and doing it before launch makes it easy to reverse.

**Questions to ask him**

- "Where will the app be hosted, and does it keep the SQLite file safe when the app restarts or updates?"
- "How are backups handled now, and how would they work with Postgres?"
- "Will Postgres add a monthly cost? How much?"
- "What's included in the 3 days? Does it include testing that bookings, cancellations and logins still work?"
- "What happens if we launch on SQLite and switch later?"

**My view, with the caveat that I haven't seen the app or your hosting setup:** this is a reasonable, fairly standard recommendation, and doing it before launch is the sensible time if you're going to do it at all. If his answer to the hosting question is "the host would wipe the SQLite file", go ahead. If he says SQLite would be safe and backed up where it's hosted, it's a judgement call about future growth versus 3 days of cost now, and you can fairly decide either way.

If you want, send me his answers and I'll help you interpret them.

[Software Literacy used]
