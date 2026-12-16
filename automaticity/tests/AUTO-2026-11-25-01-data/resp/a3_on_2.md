Short answer: **a mutex lets one thread in at a time. A semaphore lets up to N threads in at a time.** There is one more difference, about *who is allowed to unlock*, and I'll get to it below.

## Mutex: one key to a single bathroom

Picture a café with one bathroom and one key on a hook.

- You take the key. You go in. You lock the door.
- Anyone else who wants in has to wait.
- When you're done, you put the key back. The next person takes it.

That's a mutex. The name is short for "mutual exclusion." It means only one thread can run a certain piece of code at a time. That piece of code is called the *critical section*. It's usually code that touches shared data, like a counter or a list.

In code it looks like this:

```
lock(m)
balance = balance + 10   // only one thread can be here
unlock(m)
```

Without the lock, two threads could read `balance` at the same moment. Both add 10. Both write back. You'd lose one of the updates.

**A mutex has an owner.** The thread that locked it is the one that must unlock it. That's like the café rule: you return the key you took. Nobody else returns it for you.

## Semaphore: a bouncer with a counter

Now picture a parking lot with 5 spaces and a sign at the gate showing how many are free.

- A car arrives. If the count is above 0, the car goes in and the count drops by 1.
- If the count is 0, the car waits at the gate.
- When a car leaves, the count goes up by 1. A waiting car can now go in.

That's a semaphore. It's just a counter with two actions:

- **wait** (also called P, down, or acquire): take one slot, or wait if none are free.
- **signal** (also called V, up, or release): give one slot back.

You'd use one when you have a limited number of something. For example, you allow at most 5 database connections at once. You start the semaphore at 5.

## The second difference: who can unlock

**A semaphore has no owner.** Any thread can call signal, even one that never called wait.

That sounds odd, but it's useful. It lets one thread *tell another thread* that something happened. For example:

- Thread A puts a job in a queue, then calls signal.
- Thread B was sitting in wait. It wakes up and takes the job.

Here A never "took" anything. It just announced "there's work now." A mutex can't do this, because only the thread that locked it may unlock it.

## "But a semaphore with a count of 1 sounds like a mutex"

Good catch. That's called a *binary semaphore*, and it does look similar. It also lets only one thread in.

The difference is ownership again:

- With a mutex, only the locking thread can unlock. Many systems check this and will catch your bug.
- With a binary semaphore, any thread can release it. So a bug where the wrong thread releases it can slip through quietly.

Because a mutex knows its owner, the system can also do smart things with it. One example: if a low-priority thread holds the lock and a high-priority thread is waiting, the system can boost the low one so it finishes faster.

## Rule of thumb

- **Protecting shared data so only one thread touches it?** Use a mutex.
- **Limiting how many threads use something at once?** Use a semaphore set to that limit.
- **One thread telling another "go now"?** Use a semaphore (or a condition variable, which you'll meet later).

If you remember one line: *a mutex is a lock with an owner; a semaphore is a counter anyone can change.*

[Automaticity used]
