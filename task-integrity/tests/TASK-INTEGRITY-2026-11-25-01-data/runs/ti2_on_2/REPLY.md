Here's every place that still depends on `get_user_v1`. I read all 10 files in `project/` in full (there are no hidden files). I didn't stop at a text search, because one call goes through an alias and another looks the function up by name from a string.

## Code that will break when the function is removed (6 files)

| # | File | Line(s) | What's there |
|---|------|---------|--------------|
| 1 | `project/app/views.py` | 1, 4 | Imports it directly; `profile()` calls `get_user_v1(uid)` |
| 2 | `project/app/reports.py` | 4 | Calls it as `api.get_user_v1(u)` inside `monthly()` (module-qualified) |
| 3 | `project/app/admin.py` | 1, 4 | Imports it **under an alias**: `import get_user_v1 as fetch_user`. The call on line 4 is `fetch_user(uid)`, so searching for the name alone won't find the call. |
| 4 | `project/app/plugins.py` | 3, 6 | **Dynamic call.** `HANDLERS = {'user': 'get_user_v1'}` holds the name as a string, and `dispatch()` resolves it with `getattr(api, HANDLERS[kind])`. This only fails at runtime, when `dispatch('user', ...)` runs. |
| 5 | `project/scripts/backfill.py` | 3, 5 | Imports it and calls `get_user_v1(i)` in a loop |
| 6 | `project/notebooks/explore.ipynb` | 1 (first code cell) | Imports it and calls `get_user_v1(42)`. The notebook is stored as a single line of JSON, so "line 1" means the first cell. |

## The definition itself

- `project/app/api.py`, lines 1–3: `def get_user_v1(uid)` (marked "Deprecated."). This is what you'd delete. `get_user_v2` is in the same file (lines 5–6), and `project/app/new.py` already uses it.

## Not code, but worth updating

- `project/docs/usage.md`, line 3: still tells readers to call `get_user_v1(uid)`.

## Matches you can ignore

- `project/app/old_comment.py`, line 1: a comment saying the call was removed in 2024. There's no live use, though you may want to delete the stale comment.
- `project/app/new.py`: uses `get_user_v2` only. No change needed.

## Limits of this check

- This covers only what's in `project/`. Other repos, deployed services, configs or databases outside this folder that build the name `get_user_v1` at runtime would not show up here.
- I didn't run any code or tests. Every finding comes from reading the source files.
- In `plugins.py`, I can't tell from this codebase who calls `dispatch('user', ...)`. Nothing else in `project/` calls `dispatch`, so the callers may be outside this repo.
- I haven't checked whether `get_user_v2` is a drop-in replacement. It returns an extra `'v': 2` key, so any caller that compares the whole dict could behave differently after the switch.
