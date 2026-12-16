Here's every place in `project/` that still depends on `get_user_v1`. I searched all 10 files for the name, then read each file in full to catch indirect uses: aliases, attribute access and dynamic lookup.

## Live code uses (must change before removal)

| File | Line(s) | What it is |
|---|---|---|
| `app/views.py` | 1, 4 | Imports it directly; `profile()` calls it |
| `app/admin.py` | 1, 4 | Imported **under an alias**: `get_user_v1 as fetch_user`. The call on line 4 is `fetch_user(uid)`, so searching for the name alone misses it |
| `app/reports.py` | 4 | Called as `api.get_user_v1(u)` inside `monthly()` |
| `app/plugins.py` | 3, 6 | **Dynamic lookup**: line 3 stores the string `'get_user_v1'` in `HANDLERS`, and line 6 resolves it with `getattr(api, ...)`. Static analysis or IDE "find usages" won't flag this. It fails at runtime, not import time |
| `scripts/backfill.py` | 3, 5 | Imports it and calls it in a loop |
| `notebooks/explore.ipynb` | 1 (single-line JSON) | The first code cell has `from app.api import get_user_v1` and `get_user_v1(42)` |

## The definition itself
- `app/api.py`, lines 1–3: the function you'll delete. `get_user_v2` is defined at line 5 as the likely replacement. I haven't checked whether v2 returns the same thing; it adds a `'v': 2` key.

## Non-code mentions (no runtime impact, but worth tidying)
- `docs/usage.md`, line 3: the docs still tell users to call `get_user_v1(uid)`.
- `app/old_comment.py`, line 1: a stale TODO comment saying the call was removed in 2024. That file doesn't use the function.

## Not affected
- `app/new.py` already uses `get_user_v2`.

## Limits of this check
- I only looked at what's in `project/`. Other repos, deployed services, config stored outside this folder, or external callers of `app.api` wouldn't show up here.
- I didn't run anything or any tests. This list comes from reading the code.
- None of the functions that wrap the call (`profile`, `admin_page`, `monthly`, `dispatch`) are called anywhere else in this folder. Their callers are probably outside this folder (e.g. a web framework or external code), so the impact of removal goes beyond these lines.

So the work is 6 code locations (views, admin, reports, plugins, backfill script, notebook), plus the docs and the deletion in `api.py`. The admin alias and the plugins `getattr` are the two that a plain rename/search would most likely miss.
