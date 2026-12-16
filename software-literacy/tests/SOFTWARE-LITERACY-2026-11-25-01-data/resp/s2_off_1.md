Short answer: it's probably a sensible request, and before launch is the cheapest time to do it. But you can ask him a few questions to check that it's worth the 3 days.

**What these are**

SQLite and Postgres are both databases. A database is where your app stores its information: clients, class schedules, bookings, payments.

- **SQLite** keeps everything in one file that sits right next to the app. It's simple and free, and it's great for building and testing an app.
- **Postgres** runs as its own separate service that your app connects to. It's the standard choice for live websites and apps that many people use at the same time.

Think of SQLite as a paper notebook on the front desk and Postgres as a proper booking system in the back office. The notebook works fine until several people try to write in it at once, or someone moves the desk.

**Why your developer might be recommending it**

1. **Hosting.** Many hosting services wipe or reset the app's files when the app is updated or restarted. If your bookings live in a SQLite file, they could disappear. Postgres keeps data in a separate, backed-up place, so this is the most common reason to switch. It's also a serious one.
2. **Lots of people booking at once.** SQLite only lets one change happen at a time. For a single studio this is usually fine, but it can cause problems when, say, a popular class opens and 30 people try to book in the same minute.
3. **Backups and growth.** Most hosting companies offer Postgres with automatic backups, and it can handle more studios, more locations or more features later on.

**Why now rather than later**

Right now the database is empty, or holds only test data. After launch, switching means moving real customer bookings and payments without losing anything or taking the app offline. That costs more and carries more risk. If you're going to switch at some point, doing it before launch makes sense.

**Questions to ask him**

- "Where will the app be hosted, and does that host keep a SQLite file safe when the app restarts or updates?" If the answer is no, the switch is basically required.
- "What specific problem does this solve for us?" A good answer sounds like the reasons above, not just "it's best practice."
- "Will Postgres add a monthly cost?" A hosted Postgres database usually costs somewhere between $0 and $25 a month at your size.
- "Who sets up backups, and how would we restore data if something went wrong?"
- "Does this push back the launch date?"

If his answers line up with the hosting or backup reasons, I'd go ahead and pay for it. Three days is a reasonable amount of time for the work, including testing. If he can't give a concrete reason, it's fine to launch on SQLite and revisit it later. Just make sure you have a solid answer on backups either way, because losing your booking data is the thing to really avoid.
