Yes, a weekend is realistic for 40 GB and 12 people. The good news is that Google now has a built-in Dropbox migration tool in the Admin console. It [came out of beta and became generally available in January 2026](https://workspaceupdates.googleblog.com/2026/01/migrate-files-dropbox-to-google-drive.html), so you don't have to download and re-upload everything by hand. Most of the real work is the prep you do this week, so here's the plan in that order.

## First: three things to check today

1. **Your Workspace plan.** The migration tool works on Business Starter, Standard and Plus, and most other paid plans ([list here](https://workspaceupdates.googleblog.com/2026/01/migrate-files-dropbox-to-google-drive.html)). Make sure your plan includes **shared drives** too, because Dropbox team folders move into those.
2. **Storage.** 40 GB plus everyone's email has to fit inside your pooled Workspace storage. You can see this under Admin console > Storage.
3. **Your CAD files.** This one matters most for an architecture firm. AutoCAD xrefs and linked Revit files often point to a full file path like `C:\Users\Anna\Dropbox\Projects\...`. After the move that path becomes something like `G:\Shared drives\Projects\...`, and the links will break. Also, if anyone is running Revit central models out of Dropbox, they shouldn't do that on Google Drive either. Tell me what software you use and I can help you plan for it.

## What the tool will and won't carry over

From [Google's "What's imported" page](https://knowledge.workspace.google.com/admin/migrate/whats-imported-from-dropbox):

**It carries over:**
- Personal folders, which go to each person's My Drive.
- Team folders, which go to shared drives.
- Viewer and editor permissions.
- "Anyone with the link" links.

**It does NOT carry over:**
- **Version history.** Only the latest version of each file comes across.
- **Files created or owned by external people, or last modified by one.** This is the big one for you: drawings a contractor or client uploaded or edited may get skipped. Check these by hand afterwards.
- **Dropbox Paper docs.**
- **Files with download blocked.**

So before Saturday, write down which folders are shared with clients and contractors, and who has access to each one. You'll use that list to check things on Sunday.

## This week (about 2–3 hours)

1. **Tell the team.** Say Dropbox is frozen from Friday 6pm and Google Drive is live on Monday. Ask everyone to save and close their work, and not to rely on files that only exist on their own computer.
2. **Turn on external sharing** in Workspace so clients can still get in: Admin console > Apps > Google Workspace > Drive and Docs > Sharing settings. It's often off by default.
3. **Plan your shared drives.** Keep it simple. For example, one shared drive called "Projects", or one shared drive per big client or project if their access needs to be very different. Make the shared drives now.
4. **Build the two CSV files** the tool needs ([step-by-step instructions](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en)):
   - A **folder list**: each Dropbox personal folder (by the person's email) or team folder (by its path), and where it should go.
   - An **identity map**: each Dropbox email mapped to its Google email. Add an entry for every staff member, or their permissions won't come across. If you use Dropbox groups, create matching Google Groups first.
   You'll need Dropbox admin access to export the member list and the team folder report.
5. **Make a backup.** Google says the tool [isn't built for legal compliance](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en). Firms often have to keep project records, so download a copy of everything to an external drive. 40 GB is small enough for that.

## Friday evening

1. Send a "Dropbox is now read-only" reminder.
2. Start the migration: Admin console > Data > Data import & export > Data migration, then choose Dropbox. Sign in as the Dropbox team admin, upload the two CSVs, and start it. 40 GB should be done overnight or sooner, but this depends on file count more than size.

## Saturday

1. Look at the migration report for errors and skipped files.
2. Spot-check: open a few project folders in Drive and compare file counts with Dropbox. Open some drawings, PDFs and spreadsheets.
3. Using your list from earlier, check the client and contractor folders. Re-add any external people who are missing, and find any files they owned that got skipped. Copy those across by hand.
4. **Save the reports.** When you exit the migration, the setup and reports [are deleted](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en).

## Sunday

1. Run a **delta migration** to pick up anything that changed since Friday ([the tool supports this](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en)). Don't change the identity map before running it.
2. Set up **Google Drive for desktop** on each computer, or write a one-page guide if you can't get to every machine. For CAD work, mark active project folders as **"Available offline"** so the big files open quickly.
3. Fix the CAD file paths if needed (see point 3 at the top).
4. Exit the migration once you're happy.

## Monday

- Be around in the morning for "where's my file?" questions. Expect a handful.
- Send clients and contractors a short note saying the files have moved and they'll get a Google sharing invite. Their old Dropbox links will stop working once Dropbox closes.

## Afterwards

- Keep Dropbox **read-only for about 30 days** as a safety net, then cancel it. Check your renewal date so you don't pay for another year.
- Uninstall the Dropbox app from each computer, so people don't keep saving to the old place by habit.

Two questions so I can tighten this up: **Which CAD/BIM software do you use** (AutoCAD, Revit, ArchiCAD, Vectorworks)? And **is most of your work in team folders or in people's personal Dropbox folders?**

Want me to put this on a Whiteboard?
