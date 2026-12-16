A weekend is realistic for 40 GB and 12 people. But most of what decides whether Monday goes smoothly happens **this week, before Saturday**. Here's a plan built that way.

## The approach: use Google's built-in Dropbox import

Google now has a proper Dropbox migration tool in the Admin console. It [became generally available in January 2026](https://workspaceupdates.googleblog.com/2026/01/migrate-files-dropbox-to-google-drive.html) and works on Business Starter, Standard and Plus. It's under **Data > Data Import & export > Data Migration (New)**. It copies [files, folders and their permissions from a Dropbox business account](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en). Team folders go into a shared drive you pick, and personal folders are matched to people by email address. It can also run "delta" imports afterwards, which copy only new or changed files.

It runs from Dropbox's servers to Google's, so your office upload speed doesn't matter. Because it copies rather than moves, Dropbox stays intact the whole time. That's your safety net.

## This week: get these ready first

**1. Check your access (about 30 minutes).** This is the one hard blocker.
- You need to be a Workspace **super admin**, and a Dropbox **team admin** has to help.
- Each person whose files you import needs a Workspace licence with Drive turned on. You already have those for email, but check.
- Storage: 40 GB fits easily on any plan, since storage is pooled across all your users.

**2. Take stock of Dropbox (1–2 hours).**
- From the Dropbox admin console, export the member data report and the team storage report. The import needs them to build its two mapping CSVs: one listing the folders to import, and one matching Dropbox people to Google email addresses.
- Make a list of every folder shared outside the firm, and who it's shared with. **This list matters most.** Google's mapping [doesn't cover external users](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en), so expect to re-share those folders yourself.

**3. Decide the new layout (about 30 minutes).** For a firm your size I'd keep it simple:
- a **Projects** shared drive that everyone can access;
- an **Office/Admin** shared drive that only you and the partners can access;
- a separate shared drive for anything else that needs tighter access.

Create the drives now. Shared drives belong to the firm, not a person, so files don't disappear when someone leaves.

**4. Test your CAD files. This is the biggest risk, and it's specific to architecture firms.** Linked files in AutoCAD, and links in Revit, often store full paths like `C:\Users\you\Dropbox (Firm)\...`. On Google Drive for desktop that becomes something like `G:\Shared drives\Projects\...`, so links can break.
- Also, Revit central (workshared) models shouldn't live on *any* synced cloud folder, Dropbox or Google.
- Pick one real, active project and copy it in. Open it on a workstation through Drive for desktop and check that links still resolve.
- Get every machine to use the same drive letter. Set active project folders to "available offline" so large files open quickly.
- If links break, you'll know this week instead of Monday morning. You can then plan to re-path them, or use relative paths.

**5. Do a trial import (1–2 hours, plus waiting).** Import one small team folder for real. This checks that your CSVs are right. It also shows you exactly how permissions and external shares come across before you commit everything.

**6. Tell people (about 30 minutes).**
- **Staff:** stop saving to Dropbox at a set time on Friday. On Monday, here's where everything lives.
- **Clients and contractors:** old Dropbox links will stop working, and they'll get a new Google invite. Check the Admin console sharing settings so external sharing is allowed on shared drives.

## The weekend

**Friday evening.** Make Dropbox read-only, or just tell people to stop saving at the set time, then start the full import. Google doesn't publish a transfer speed. For 40 GB I'd guess anywhere from a few hours to overnight, so starting Friday leaves room to spare.

**Saturday (1–3 hours of your time, mostly checking in).**
- Read the import report, especially the skipped-file count, and fix whatever it flags.
- Compare file counts and sizes between Dropbox and Drive for your biggest project folders.
- Run a delta import to catch anything saved after the full import started.

**Sunday (3–6 hours).**
- Re-share the external folders from your list.
- Open a handful of real files of each type: DWG, RVT, PDF, Office files.
- Install Drive for desktop on as many machines as you can reach, about 15–20 minutes each. If you can't get to all 12, do the rest first thing Monday.

**Checkpoint before Monday.** If the import is incomplete or the CAD links are a mess on Sunday night, **don't switch over**. Let staff keep working in Dropbox on Monday, fix the problem, and run a delta import later. Nothing is lost, because nothing was moved.

## After the move
- Keep Dropbox read-only for about 30 days, and don't cancel it until your renewal date. Use the last few days to export a final backup copy.
- **What won't come across, or isn't confirmed:**
  - Dropbox shared links
  - File requests
  - Paper docs (export these separately)
  - Comments
  - Dropbox's file locking

  Google's docs don't say whether version history migrates, so assume it doesn't.

  The locking point matters: if two people open the same DWG at once on Drive, they can create a conflicting copy. Agree a "tell people before you open it" habit for shared drawings.

**Your total time:** roughly 4–7 hours this week, a part-time Saturday, and a solid Sunday. That's assuming the CAD test goes fine. If it doesn't, re-pathing links is the part most likely to grow.

Three answers would sharpen this plan:
1. Which Workspace plan you're on.
2. Which CAD software you use, and whether anyone works on shared Revit central models.
3. Whether your Dropbox is mainly team folders or people's personal folders.
