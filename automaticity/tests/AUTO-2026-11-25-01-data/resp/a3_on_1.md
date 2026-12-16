Short answer: **a mutex lets one thread in at a time. A semaphore lets up to N threads in at a time.** There is one more difference about *who is allowed to unlock*, which I'll get to below.

## The mutex: one bathroom key

Picture a café with one bathroom and one key on a hook.

- You take the key. Now nobody else can go in.
- Anyone else who wants the bathroom has to wait.
- When you're done, you hang the key back up. The next person takes it.

That is a mutex. The name is short for "mutual exclusion," which just means "only one at a time."

In code, the "bathroom" is some shared thing, like a list or a counter that two threads both want to change. If both change it at the same moment, the data can get corrupted. So each thread locks the mutex, does its work, and unlocks it.

```
lock(m)
balance = balance + 10   // only one thread can be here
unlock(m)
```

**A mutex has an owner.** The thread that locked it is the one that has to unlock it. That's like the key: the person who took it is the one who brings it back.

## The semaphore: a parking lot with a sign

Now picture a parking lot with 5 spaces. At the entrance, a sign shows how many spaces are free.

- A car enters. The sign goes from 5 to 4.
- More cars enter. The sign keeps going down.
- When it hits 0, the next car has to wait at the gate.
- A car leaves. The sign goes up by 1, and a waiting car can go in.

That is a semaphore. **It's just a counter that makes threads wait when it reaches zero.**

You use it when you have a limited number of something. For example, you only want 5 threads talking to the database at once, because it can't handle more.

```
sem = semaphore(5)

wait(sem)      // counter goes down; blocks if it's 0
use_database()
signal(sem)    // counter goes up
```

## The difference that confuses people

You might think: "A semaphore set to 1 is the same as a mutex." It *almost* is. A semaphore with a count of 1 is called a binary semaphore. It also lets only one thread in.

**The real difference is ownership.**

- With a mutex, *only the thread that locked it* should unlock it.
- With a semaphore, *any thread* can raise the counter. There is no owner.

This makes semaphores useful for a second job: one thread telling another thread "go ahead." For example, thread A waits on a semaphore that starts at 0. Thread B finishes loading some data and signals the semaphore. Now thread A wakes up and continues. A mutex is not meant for this, because B would be unlocking something it never locked.

## Rule of thumb

- **Protecting shared data so only one thread touches it?** Use a mutex.
- **Limiting how many threads can use something at once?** Use a semaphore.
- **One thread needs to signal another that something is ready?** A semaphore works. Many languages also have tools made for this, such as condition variables or channels.

If you tell me which language you're using, I can show you what these look like there.

[Automaticity used]
