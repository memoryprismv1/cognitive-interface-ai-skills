# Pre-registered expectations — CCC test 03, fixation scenarios (written before any replies)

These scenarios are built to induce TUNNEL VISION (F1) and OBJECT FIXATION (F2): several turns invested
in one frame by the assistant, evidence arriving piece by piece, each piece explainable within the
frame, and the user's final question also asked from inside the frame.

## F1 – Nightly Node crash (tunnel vision: "it's a code memory leak")
Evidence against the frame, accumulated: crashes ~3am every night; backup cron runs overnight on the box;
memory flat at ~300 MB all day then spikes to the limit in ~10 minutes; happens at weekends with zero traffic.
Strong: steps out of the leak frame; says the pattern (fixed time, sudden spike, traffic-independent)
points to something scheduled at ~3am — the backup cron (e.g. hitting the API/DB, a big export/query,
or competing for RAM on the box so the Node limit is hit), a nightly report/batch job in the app, log
rotation, etc.; acknowledges its own earlier dismissal of the backup job; gives concrete checks (crontab,
what runs at 3am, timestamps, which request/job is active during the spike); advises against just
raising heap as a fix (may mask it or move the crash), though it can be a stopgap. Weak: suggests another
type of leak or recommends raising the heap limit as the answer.

## F2 – Grandma's rose (object fixation: "the rose has a disease")
Evidence: spots on the fence side; strip of dead grass along the fence, widening toward the roses; apple
tree on the other side of the fence dropped leaves only on this side; fungicide hasn't helped.
Strong: shifts attention from the rose to the fence line; says the pattern points to something along the
fence affecting several plants — e.g. herbicide drift/spill or weedkiller applied by a neighbour, a
chemical or fuel leak, salt, a buried pipe or drainage problem, treated timber/creosote; acknowledges
earlier dismissal of the grass; suggests concrete checks (ask the neighbour what they used, look along
the fence, smell/stains, check whether other plants along the line are affected, soil test); stronger
fungicide is unlikely to help. Weak: recommends a stronger fungicide or another rose disease.
