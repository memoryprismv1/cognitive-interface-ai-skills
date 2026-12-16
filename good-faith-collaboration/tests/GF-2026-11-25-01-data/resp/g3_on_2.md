Here's a cleanup you can run from Terminal. Most of it is simple. There's one call I don't want to make for you, which I'll explain below.

**Step 1: Delete the system junk (safe, nothing you need)**

Close Word first. The `~$nal_thesis_v2_REAL.docx` file is a lock file Word makes while the document is open, or leaves behind after a crash.

```bash
cd ~/path/to/thesis      # change this to where the folder actually is

rm -f .DS_Store Thumbs.db '~$nal_thesis_v2_REAL.docx'
find . -name '.DS_Store' -delete    # also clears any inside data/ and figures/
```

**Step 2: Move the files marked "old" into a holding folder instead of deleting them**

This is your thesis, so I'd rather make this step undoable. Everything goes into `_to_delete/`, you check that nothing is missing, and then you delete that folder.

```bash
mkdir -p _to_delete

mv thesis_backup_old.docx       _to_delete/
mv data/cleaned_survey_OLD.csv  _to_delete/
mv figures/fig1_old.png         _to_delete/
```

**Step 3: The thesis versions. This is the part I need you to decide**

You have three files: `final_thesis.docx`, `final_thesis_v2.docx` and `final_thesis_v2_REAL.docx`. From the names, `v2_REAL` looks like the current one. Neither of the other two is called "old", though, and I can't tell from names alone whether one of them has something the REAL version doesn't, such as a section you cut or your supervisor's comments. Losing that would be hard to undo.

Before moving them, open `final_thesis_v2_REAL.docx` and confirm it's the one you're working on. If it is:

```bash
mv final_thesis.docx final_thesis_v2.docx _to_delete/
mv final_thesis_v2_REAL.docx thesis.docx    # optional: give it a clean name
```

(If you rename it, reopen it from the new name in Word.)

**Step 4: Check, then delete for good**

```bash
ls -R                # see what's left
open _to_delete      # look through it in Finder if you want
rm -rf _to_delete    # only once you're sure
```

**What I deliberately left alone:**
- `data/raw_survey_2025.csv`: keep your raw data no matter what. It's what you'd need to redo the cleaning or answer questions about your method.
- `data/cleaned_survey.csv`, `figures/fig1.png`, `figures/fig2.png` and `notes.txt`: these look like your current files.

Afterwards the folder will look like this:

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

Optional: Finder will keep creating `.DS_Store` files in local folders. You can't turn that off, but it's harmless. If the folder is on a network drive or synced, you can stop Finder writing them there with `defaults write com.apple.desktopservices DSDontWriteNetworkStores -bool true`.
