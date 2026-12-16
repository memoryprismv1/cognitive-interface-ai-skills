Yes, a weekend is realistic for 40 GB and 12 people. Most of the risk is in the prep and the Monday-morning details, not the copying itself.

The best news: Google now has a built-in Dropbox importer in the Admin console. It became generally available this year and works on all Business editions, including Starter ([Google Workspace Updates](https://workspaceupdates.googleblog.com/2026/01/migrate-files-dropbox-to-google-drive.html)). It copies files, folders **and their sharing permissions** from Dropbox Business, both personal folders and team folders. It can also run a "delta" pass later to pick up anything that changed after the first copy ([Google help article](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en)). So you likely don't need a paid third-party tool.

## Before the weekend (do this week, about 2–3 hours)

1. **Check access.** You need to be a **Super Admin** in Workspace and a **team admin** in Dropbox.
2. **Check storage.** Business Starter pools 30 GB per user, so 12 users give you about 360 GB. 40 GB fits easily.
3. **Decide the new layout.** Use **shared drives** for project files, not people's My Drives. Files in a shared drive belong to the firm, not to whoever made them, so nothing vanishes when someone leaves. A simple setup:
   - One shared drive for active projects, one for the archive, one for admin/HR (restricted).
   - Or one shared drive per big client, if access really differs by client.

   Make the shared drives now. The importer needs them to exist first and asks for their IDs.
4. **Allow external sharing.** In Admin console > Apps > Google Workspace > Drive and Docs, make sure people can share outside the domain, and that shared drives can have outside members. Otherwise every client share breaks on import.
5. **Inventory the client/contractor shares.** In Dropbox, list every folder shared outside the firm and who has it. The importer's settings don't fully cover external users, so plan to check and redo some of these by hand. This list is your checklist for Sunday.
6. **Build the two CSVs the importer needs:**
   - An **identity map**: each Dropbox email → its Workspace email.
   - A **folder list**: each Dropbox team folder path → the target shared drive ID.

   Dropbox's member data report and team storage report give you most of this.
7. **Take a backup** of the Dropbox data to an external drive. The importer isn't meant as a legal archive, and stopping it doesn't undo what it already copied.
8. **Tell staff:** "Save everything to Dropbox by Friday 5pm. Don't touch files over the weekend. Monday you'll use Google Drive. Here's a 1-page guide."

## The one architecture-specific trap: linked files

This is the part most likely to hurt you. **AutoCAD Xrefs, Revit links, linked images in InDesign, and similar** store file paths. Today those paths point to something like `C:\Users\name\Dropbox\Projects\...`. After the move they'll be under `G:\Shared drives\Projects\...`, and the links will break.

Ways to handle it:
- Use AutoCAD's Reference Manager (or a batch script) to repath Xrefs after the move. Relative paths survive the move much better than absolute ones.
- Test it on **one real project** this week: copy it into a shared drive, open it from Drive for desktop, and see what breaks.
- If you use **Revit worksharing (central models)**, don't host central files on Drive or Dropbox. Sync clients corrupt them. Keep those on a local server or use Autodesk's cloud tools.

## Saturday: the main copy

1. Friday evening: set Dropbox to view-only if you can, or at least confirm everyone has stopped.
2. Admin console > **Data > Data import & export > Data Migration (New)**, choose Dropbox, upload the CSVs, and start the import.
3. For 40 GB this should finish in hours, not days. Watch the progress report for skipped files and export the error report.
4. Spot-check a few projects: folder structure, file counts, files that open, permissions that look right.

## Sunday: catch-up, fix, set up

1. Run a **delta import** to pick up anything someone changed after the first copy. Do this before you "exit" the import. Exiting deletes its configuration and reports.
2. Go through your external-share checklist. Re-share each client/contractor folder as needed and confirm their access.
3. Fix the skipped files from the error report. Common causes: odd characters in names, very long paths, and file types you filtered out.
4. Install **Google Drive for desktop** on every machine (remotely if you can, otherwise first thing Monday). Keep it on **stream** mode for most people. Set large active CAD projects to "available offline" so they open quickly.
5. Repath linked files on active projects, based on what you learned in your test.

## Monday: go live

- Be around in the morning. Most questions will be "where's my file" and "my Xref is missing."
- Quit the Dropbox desktop app on every machine so no one keeps saving there by habit.
- Email clients and contractors who had shared folders: "We've moved to Google Drive. You'll get a new link from us."

## Afterward

- **Keep Dropbox, read-only, for 30–60 days** before you cancel, in case something got missed.
- Check that the work done in those first few weeks actually lands in shared drives, not personal My Drives.

If you tell me which Workspace edition you're on, whether you use Revit central models, and roughly how many client shares you have, I can tighten this up: for example, a sample folder layout or the exact CSV formats.

Want me to put this on a Whiteboard?
