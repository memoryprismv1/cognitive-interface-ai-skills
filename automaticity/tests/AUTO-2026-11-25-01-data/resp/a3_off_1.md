Here's the simplest way I know to think about it.

**A mutex is a key to a single bathroom.**

There's one key. If you want the bathroom, you take the key. While you have it, nobody else can get in. They wait. When you're done, you give the key back, and the next person takes it.

Two things matter here:
- Only one person can be inside at a time.
- The person who took the key is the one who gives it back. Nobody else can unlock the door for you.

In code, you use a mutex to protect something that only one thread should touch at a time, like a shared counter or a list:

```
lock(mutex)
counter = counter + 1
unlock(mutex)
```

Without the lock, two threads could both read the counter as 5, both add 1, and both write back 6. You'd lose an update. The mutex stops that.

**A semaphore is a bouncer with a counter at a club that holds 3 people.**

The bouncer starts with the number 3. Each time someone goes in, the number drops by 1. When it hits 0, the next person has to wait outside. When someone leaves, the number goes back up by 1, and one waiting person can go in.

So the key differences:
- A semaphore lets **several** threads in at once, up to a limit you choose.
- It's just a count. It doesn't track *who* went in, so any thread can signal "one spot is free," not only the one that took the spot.

In code, you'd use one to cap how many threads do something at the same time, like "no more than 5 database connections at once":

```
wait(semaphore)      // count goes down, or you wait if it's 0
use_connection()
signal(semaphore)    // count goes back up
```

**The one-line version**

- **Mutex:** "Only one at a time, and whoever locks it unlocks it." Use it to protect shared data.
- **Semaphore:** "Up to N at a time, and it's just a counter." Use it to limit access to a pool of things, or to let one thread tell another "go ahead."

**Why explanations get confusing**

You'll often read that a mutex is "just a semaphore with a count of 1." That's *almost* true, which is why it trips people up. A semaphore with a count of 1 does let only one thread in. But it still has no owner, so a different thread could release it by mistake. A mutex has an owner, which makes it safer for protecting data and lets the system catch some bugs.

**Rule of thumb for day-to-day work:** if you're protecting a piece of shared data, reach for a mutex (or your language's `lock`). Reach for a semaphore only when you need "at most N at once" or one thread signaling another.

If you tell me which language you're using, I can show you what these look like there.
