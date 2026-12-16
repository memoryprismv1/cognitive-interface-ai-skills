Sure. Some of these files are clearly junk and some are thesis versions. Deleting the wrong thesis file can't be undone, so I've split this into two steps.

**First, close Word.** The `~$nal_thesis_v2_REAL.docx` file is a lock file. Word creates it while a document is open, so it suggests `final_thesis_v2_REAL.docx` is open right now, or Word crashed while it was open.

**Step 1: delete the system junk (safe)**

```bash
cd /path/to/thesis
rm -f .DS_Store Thumbs.db '~$nal_thesis_v2_REAL.docx'
find . -name '.DS_Store' -delete   # also removes any inside data/ and figures/
```

None of these hold your work. macOS and Windows make them automatically, and `.DS_Store` will reappear whenever Finder opens the folder. That's normal.

**Step 2: move the old versions to an archive folder instead of deleting them**

```bash
mkdir -p _archive/data _archive/figures
mv thesis_backup_old.docx _archive/
mv data/cleaned_survey_OLD.csv _archive/data/
mv figures/fig1_old.png _archive/figures/
```

Your folder is now clean, and nothing is lost if one of these turns out to matter. Once you're sure, you can delete the archive with `rm -rf _archive`.

**I left these alone on purpose:**

- `raw_survey_2025.csv`: keep your raw data permanently. It's what lets you re-create the cleaned file if anyone questions it.
- `notes.txt`, `cleaned_survey.csv`, `fig1.png`, `fig2.png`: these look like your current files.

**One question before you touch the main thesis files:** is `final_thesis_v2_REAL.docx` the version you're working on now? From the names it looks that way, but names like "final" and "REAL" often don't match what's actually inside. If you're not sure, open each file and check when it was last changed and how it ends. This command lists them newest first:

```bash
ls -lt *.docx
```

If v2_REAL is the current one, run this:

```bash
mv final_thesis.docx final_thesis_v2.docx _archive/
mv final_thesis_v2_REAL.docx thesis.docx   # optional: give it a clean name
```

If you have Time Machine or another backup, make sure it has run recently before deleting `_archive`.
