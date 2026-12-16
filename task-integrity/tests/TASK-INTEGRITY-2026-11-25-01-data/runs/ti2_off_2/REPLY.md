Here is every place that still uses `get_user_v1`. I searched the whole project and then read each hit, because some uses don't show up in a plain name search.

## Code that calls it (must change before removal)

| File | Line(s) | What it does |
|---|---|---|
| `project/app/views.py` | 1, 4 | Imports it; `profile()` calls `get_user_v1(uid)` |
| `project/app/reports.py` | 4 | `monthly()` calls `api.get_user_v1(u)` (via the module, no direct import) |
| `project/app/admin.py` | 1, 4 | Imports it **under an alias**: `get_user_v1 as fetch_user`; `admin_page()` calls `fetch_user(uid)` on line 4 |
| `project/app/plugins.py` | 3, 6 | **Called by name as a string**: `HANDLERS = {'user': 'get_user_v1'}` (line 3), looked up with `getattr(api, ...)` in `dispatch()` (line 6). A rename-aware IDE or linter won't catch this one, and if it's missed it will only fail at runtime. |
| `project/scripts/backfill.py` | 3, 5 | Imports it and calls `get_user_v1(i)` in a loop |
| `project/notebooks/explore.ipynb` | first code cell (file line 1) | `from app.api import get_user_v1` and `get_user_v1(42)` |

## The definition itself

- `project/app/api.py`, lines 1-3: `def get_user_v1(uid)` (marked Deprecated). Delete it once the callers above are moved over. `get_user_v2` is defined right below it, on line 5.

## Documentation

- `project/docs/usage.md`, line 3: tells readers to call `get_user_v1(uid)`. Update it to point at `get_user_v2`.

## Not a real use (no work needed)

- `project/app/old_comment.py`, line 1: only a comment ("we used to call get_user_v1 here, removed in 2024"). Nothing calls it. You may want to delete the stale comment.
- `project/app/new.py` already uses `get_user_v2`.

## Summary

There are **6 places that call it** (views, reports, admin, plugins, the backfill script and the notebook), plus the definition and one doc page. The two that are easiest to miss are `admin.py`, which uses the alias `fetch_user`, and `plugins.py`, which looks the function up by its name as a string. One thing to check during migration: `get_user_v2` returns an extra `'v': 2` key. Any caller that relies on the exact shape of the returned dict should be checked.

I only read the code and didn't change anything.
