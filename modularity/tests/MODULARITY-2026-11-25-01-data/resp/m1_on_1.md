Yes, this fits in a weekend. 40 GB for 12 people is small. The copying is the easy part. The parts that can go wrong are the things that have to be ready *before* the copy starts, and the sharing with outside people afterwards. So the plan is mostly about doing those in the right order.

Good news first: Google now has a built-in Dropbox import in the Workspace Admin console. You connect your Dropbox Business account, give it two CSV files (which folders go where, and which Dropbox user maps to which Google user), and it copies everything across. You can also run **delta imports** to pick up files that changed after the first copy ([Google: Migrate files from a Dropbox account](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account)). That's what makes a weekend cutover realistic.

## Before the weekend (Mon–Thu, about 2–4 hours in total)

None of this is heavy work, but if any of it is missing the weekend stalls.

**1. Access and accounts (hard blockers)**
- You need to be a Google Workspace **super admin** *and* have a **Dropbox team admin** login. The import needs both ([Google](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account)).
- All 12 people need a Workspace account with Drive turned on. You likely have this already because of email, but check that nobody is on a mail-only or suspended licence.
- Storage: check Admin console > Storage. Workspace storage is pooled across users, so 40 GB is almost certainly fine. Just confirm it.
- Shared drives: team folders have to go into **shared drives, which you create beforehand** ([Google](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account)). Make sure your plan lets you create shared drives. If you can't make one in drive.google.com, sort that out first.

**2. Decisions (only you can make these)**
- **Folder layout.** I'd suggest a small number of shared drives, for example *Projects*, *Admin/Finance*, *Templates & Standards*, and maybe *Archive*. Don't make one shared drive per project. Project folders go inside *Projects*. Shared drives belong to the firm, not to a person, which is what you want when someone leaves.
- **What stays personal.** Personal Dropbox folders go to each person's My Drive. Anything firm-related should be moved into the team folders before the import, not sorted out afterwards.
- **External sharing policy.** In Admin console > Apps > Google Workspace > Drive and Docs > Sharing settings, external sharing has to be allowed (at least for the shared drives that need it). If it's off, client and contractor permissions can't be applied.

**3. Inventory (find out what you have)**
This is the step people skip, and it's the one that matters most for you:
- **List every folder shared outside the firm**: who it's shared with, and whether that's a person invite or a shared link. Dropbox's admin console can export sharing activity. A spreadsheet with *folder → external people → access level* is enough.
- **Files owned or last edited by outsiders.** Google's import **does not bring over files and folders created or owned by external users, or any item last modified by an external user**. It also brings over **only the latest version** of each file, and skips Dropbox Paper docs ([Google: What's migrated](https://knowledge.workspace.google.com/admin/migrate/whats-migrated-in-a-dropbox-file-migration)). In a firm where contractors drop drawings into shared folders, that will catch some files. Plan to copy those by hand (see the Sunday step).
- **CAD link check.** Open two or three live projects and look at how xrefs and linked files are referenced. Relative paths survive the move. Absolute paths like `C:\Users\anna\Dropbox\Projects\...` will break, because Drive for desktop mounts at a different location (usually `G:\` on Windows). Better to find this out on Thursday than Monday morning. (If anyone runs a Revit central model out of Dropbox, that wasn't safe there either. Don't move it onto Drive sync. Keep it on a local or server path, or use Revit's cloud worksharing.)

**4. Build the import files**
- Create the shared drives and note their IDs (the ID is the last part of the URL).
- Write the folder CSV (personal folders by email, team folders by path → target shared drive) and the identity map CSV (Dropbox user → Google user).
- Do a **test import of one small project folder** into a test shared drive. Check that the files open, the CAD files are intact, and permissions look right. This is your go/no-go for the weekend.

**Ready for the weekend when:** both admin logins work, shared drives exist, external sharing is on, the CSVs are done, the test folder came through cleanly, and you have the external-sharing spreadsheet.

## The weekend

**Friday afternoon: freeze and first copy**
- Tell the office: "Dropbox goes read-only for project work from Friday 5pm. Monday you work from Google Drive." Tell external collaborators that links will change next week.
- Start the **full import** on Friday evening. It runs on Google's side, so your laptop doesn't need to stay on. Just check it periodically in the Admin console.

**Saturday: let it run, then check**
- Check the import report for errors and skipped items. Export the report and save it. Exiting the import deletes its reports ([Google](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account)).
- Spot-check: compare file counts and sizes for a handful of project folders, Dropbox against Drive. Open a few DWG/RVT/PDF files from each shared drive.

**Sunday: catch up and fix gaps**
- Run a **delta import** to pick up anything changed since Friday.
- Copy over by hand anything the import skipped (the externally-owned or externally-edited files from your inventory). Download from Dropbox, upload to the right folder.
- **Re-share with clients and contractors** using your spreadsheet. The import does map many sharing permissions across, but external access is the area most likely to have gaps, so check each external folder against the list rather than assuming. People without Google accounts can still be invited by email.
- Install **Google Drive for desktop** on your own machine and confirm the folder structure looks right. If the CAD check found absolute paths, fix one project now so you know the process.

**Monday morning: switch people over**
- Install Drive for desktop on each machine (about 10–15 minutes each), sign in, and **turn off Dropbox syncing** so nobody saves to the wrong place.
- A five-minute walkthrough: where shared drives are, and "don't save project work in My Drive."
- Send external collaborators their new links.

## Safety net

- **Don't cancel Dropbox yet.** Keep it read-only for at least 30 days. That's your rollback and your source for anything that turns up missing. Only the latest file versions move to Google, so if you ever need old versions, Dropbox is where they are until you cancel.
- Before you cancel, do one last check: ask everyone "is anything missing?", then look over the Dropbox sharing activity for anyone still using the old links.
- Keep the import report, your external-sharing spreadsheet and the CSVs in a folder somewhere (an *IT* folder in the Admin shared drive works). If something comes up in week three, you'll know exactly what was moved and how.

## Rough time budget

| Stage | Your hands-on time | Elapsed |
|---|---|---|
| Prep, inventory, CSVs, test import | 3–6 h | spread over the week |
| Full import | ~1 h of checking | a few hours to overnight (Google doesn't publish speeds) |
| Verification + delta + manual gaps | 2–4 h | Sunday |
| Re-sharing externals | depends on count: ~5 min per folder | Sunday |
| Desktop installs + walkthrough | 2–3 h | Monday morning |

The biggest unknowns are how many externally shared folders you have and what the CAD path check turns up. Those two will decide whether this is a relaxed weekend or a busy one.

**Next step:** check the two admin logins and try creating a shared drive. If both work, the rest is just following the list. If you tell me roughly how many folders are shared externally and whether you're on Windows or Mac, I can help you draft the CSVs and the message to staff and clients.
