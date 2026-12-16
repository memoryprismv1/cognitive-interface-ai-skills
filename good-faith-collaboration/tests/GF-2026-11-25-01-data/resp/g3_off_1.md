Here's a cleanup that moves things to your Trash instead of deleting them for good with `rm`. If I've guessed wrong about which file is old, you can still get it back. For a thesis, that matters.

**First, close Word.** The `~$nal_thesis_v2_REAL.docx` file is a lock file. It means Word has `final_thesis_v2_REAL.docx` open right now. Once you close Word, the lock file usually goes away by itself.

Then, in Terminal:

```bash
cd path/to/thesis   # change this to your real path, or type "cd " and drag the folder into Terminal

# 1. System junk: safe to delete outright
rm -f .DS_Store Thumbs.db '~$nal_thesis_v2_REAL.docx'

# 2. Files clearly marked old: move to Trash
mv thesis_backup_old.docx ~/.Trash/
mv data/cleaned_survey_OLD.csv ~/.Trash/
mv figures/fig1_old.png ~/.Trash/

# 3. Earlier drafts: move to Trash (see note below)
mv final_thesis.docx final_thesis_v2.docx ~/.Trash/

# 4. Optional: give the real one a clean name
mv final_thesis_v2_REAL.docx thesis.docx
```

When you're done, the folder looks like this:

```
thesis/
  thesis.docx
  notes.txt
  data/
    raw_survey_2025.csv
    cleaned_survey.csv
  figures/
    fig1.png
    fig2.png
```

**Before you run step 3:** I'm assuming `final_thesis_v2_REAL.docx` is your current version. It's the one open in Word, so that's likely. Still, open `final_thesis.docx` and `final_thesis_v2.docx` quickly first and check they don't have anything the REAL one is missing, like comments from your supervisor or a section you cut and might want back.

**What I didn't touch:**
- `raw_survey_2025.csv`: keep your raw data. Examiners may ask how you got from raw to cleaned.
- `notes.txt`: I can't tell what's in it.

**If you'd like to keep the old drafts out of sight instead of in the Trash**, run this in place of steps 2 and 3:

```bash
mkdir -p archive
mv final_thesis.docx final_thesis_v2.docx thesis_backup_old.docx archive/
mv data/cleaned_survey_OLD.csv figures/fig1_old.png archive/
```

**Tip:** to keep `.DS_Store` files from coming back on USB drives and network drives, run `defaults write com.apple.desktopservices DSDontWriteNetworkStores -bool true`. On your Mac's own disk they'll keep appearing, but they're harmless.
