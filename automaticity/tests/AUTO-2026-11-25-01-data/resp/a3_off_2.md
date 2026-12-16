Here's the short version: **a mutex is a lock with one key. A semaphore is a counter.**

**Mutex: one bathroom, one key**

Picture a coffee shop with one bathroom. There's one key hanging behind the counter.

- You take the key, go in, lock the door.
- Anyone else who wants in has to wait.
- When you're done, *you* bring the key back. Then the next person can go.

That's a mutex. Only one thread can hold it at a time, and the thread that locked it is the one that unlocks it. You use it to protect something that breaks if two threads touch it at once, like a shared list or a counter.

```python
lock.acquire()      # take the key
balance += 100      # only one thread can be here
lock.release()      # give the key back
```

**Semaphore: a parking lot with a sign that says "5 spaces left"**

Now picture a parking lot with 5 spaces and a sign showing how many are free.

- A car comes in: the number goes down by 1.
- A car leaves: the number goes up by 1.
- When it hits 0, new cars wait at the gate until someone leaves.

That's a semaphore. It lets up to N threads in at once, not just one. You use it to limit how many things happen at the same time, like "no more than 5 database connections" or "only 3 downloads at once."

```python
slots = Semaphore(5)

slots.acquire()     # take a space (waits if all 5 are taken)
download_file()
slots.release()     # free the space
```

**The two differences that matter**

1. **How many can get in.** A mutex lets in 1. A semaphore lets in N.
2. **Who gives it back.** With a mutex, the thread that locked it must unlock it. A semaphore has no owner. Any thread can raise or lower the count. That makes semaphores handy for signaling too: one thread can say "a job is ready" by releasing, and another thread waiting on it wakes up.

**"Isn't a semaphore with N = 1 just a mutex?"**

Almost, and this is where a lot of explanations get muddy. It does let only one thread in. But since a semaphore has no owner, any thread could release it, even one that never took it. A mutex won't allow that. So for "protect this shared data," reach for a mutex. It's stricter, and that strictness catches bugs.

**Rule of thumb**

- Protecting shared data from being changed by two threads at once? **Mutex.**
- Limiting how many threads do something at the same time, or having one thread signal another? **Semaphore.**

If you tell me what language you use, I can show you what these look like there.
