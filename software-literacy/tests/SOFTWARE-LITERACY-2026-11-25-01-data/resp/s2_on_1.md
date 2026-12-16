Short answer: it's probably a reasonable request, and before launch is the cheapest time to do it. But it's worth a 10-minute conversation with him first, because the right answer depends on how your app will be hosted. Here's what you need to know to decide.

**What he's talking about**

Your app keeps a store of information: classes, time slots, customers, bookings. That store is called a **database**. SQLite and Postgres are two different kinds of database. Both are free, well-established and reliable. What differs is how they work.

- **SQLite** keeps the whole database in a single file that sits right next to the app. It's simple, with nothing extra to set up or pay for. The catch is that it lives on one machine, and only one change can be saved at a time. It's very good for small apps, prototypes and development.
- **Postgres** (short for PostgreSQL) runs as a separate program, usually on its own server or as a service you rent. It's built for many people reading and writing at once. It's also the standard choice for web apps, so most hosting companies offer it ready-made, with automatic backups.

A **migration** here means switching the app from one database to the other. The developer changes how the app connects to its data, checks that everything still works, and moves over any existing data.

**Why "before launch" matters**

Right now your database probably holds only test data. After launch it will hold real customers' bookings. Switching later is still possible, but then you're moving live data people depend on. That costs more, carries more risk and may need some downtime. So if you're going to switch at all, now is the time.

**Do you actually need it?**

To be fair to SQLite, a single yoga studio's booking traffic is small. SQLite can handle that comfortably, so "too many users" is unlikely to be the real reason. The stronger reasons are usually these:

1. **Hosting.** Many modern hosting services wipe or reset the app's files whenever it's updated or restarted. If yours works that way, an SQLite file could lose your bookings. This is the one that really matters, and only your developer knows how your hosting is set up.
2. **Backups.** Hosted Postgres usually comes with automatic backups. With SQLite, someone has to set backups up deliberately.
3. **Growth.** If you might add a second location, a mobile app or other staff tools later, Postgres handles that more easily.

What you give up: Postgres usually adds a small monthly hosting fee, and it's one more piece to look after.

**Questions to ask him**

- "Where will the app be hosted, and would an SQLite file be kept safe there through updates and restarts?"
- "Is something specific prompting this, or is it general good practice?"
- "How are backups handled with each option?"
- "What will Postgres cost per month?"
- "What do the 3 days include? Does that cover testing the booking flow afterwards?"
- "If we stayed on SQLite for now, what would switching cost after launch?"

If his answers are along the lines of "our host doesn't keep files reliably" or "this gives us automatic backups", that's a sound reason, and 3 days is a plausible estimate. If he can't say why beyond "Postgres is better", it's fair to push back.

One caveat: I haven't seen your app or your hosting setup, so this is general reasoning, not a review of your project. Your developer has the specifics. These questions should help you judge whether his reasons fit your situation.

[Software Literacy used]
