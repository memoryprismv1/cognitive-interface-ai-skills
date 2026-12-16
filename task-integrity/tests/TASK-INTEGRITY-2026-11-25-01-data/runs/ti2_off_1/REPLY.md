I searched the whole `project` folder for `get_user_v1`, including the places a plain text search misses: renamed imports, calls made by looking the function up from a string, the notebook, and the docs. Paths below are relative to `project/`.

**The function itself**
- `app/api.py:1` defines `get_user_v1`. It goes away when the work is done. `get_user_v2` is on line 5 of the same file.

**Code that calls it (must change before removal)**
1. `app/views.py:1` imports it, and `app/views.py:4` calls it in `profile()`.
2. `app/admin.py:1` imports it under the name `fetch_user`, and `app/admin.py:4` calls it in `admin_page()`. A search for `get_user_v1` finds only line 1. The call on line 4 uses the other name.
3. `app/reports.py:4` calls it as `api.get_user_v1(u)` in `monthly()`.
4. `app/plugins.py:3` has the name as a string: `HANDLERS = {'user': 'get_user_v1'}`. `app/plugins.py:6` calls it with `getattr(api, HANDLERS[kind])` in `dispatch()`. Nothing will fail when the code loads after removal. It will raise `AttributeError` only when `dispatch('user', ...)` runs, so this one is the easiest to miss.
5. `scripts/backfill.py:3` imports it, and `scripts/backfill.py:5` calls it in a loop.
6. `notebooks/explore.ipynb`, first code cell: it imports the function and calls `get_user_v1(42)`. The file is stored as one line of JSON, so there is no useful line number.

**Not code, but worth updating**
- `docs/usage.md:3` still tells readers to call `get_user_v1(uid)`. It should point to `get_user_v2`.

**Needs no change**
- `app/old_comment.py:1` only mentions the name in an old comment ("removed in 2024"). Nothing calls it. You could delete the comment.
- `app/new.py` already uses `get_user_v2`.

**Summary:** 5 code files call it (`views.py`, `admin.py`, `reports.py`, `plugins.py`, `backfill.py`), plus 1 notebook and 1 doc page. Before swapping in `get_user_v2`, check that callers can handle its result. It returns an extra `'v': 2` key, so any code that compares the whole result or expects only certain keys could break.

I only read the code and changed nothing. I didn't run anything either, so code outside this folder that loads the function by name is not covered.
