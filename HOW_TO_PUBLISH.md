# How to publish India Flood AI (no commands needed)

This guide uses only websites: GitHub to store the project, and Vercel to publish the website
for free. It takes about 15 minutes.

## 1. Put the project on GitHub
1. Go to **github.com** and sign in.
2. Click the **+** at the top right, then **New repository**.
   - **Name:** for example `india-flood-ai`. If you already have an older repository with the
     same name, give the new one a different name, or delete the old one first (in the old
     repository: **Settings**, then scroll to the bottom, **Delete this repository**).
   - Choose **Public**.
   - **Leave everything else unticked.** This folder already has a README and a licence.
3. Click **Create repository**, then click the link **uploading an existing file**.
4. Open this folder in your Files app, press **Ctrl+A** to select everything inside it, and drag
   it all onto the GitHub page. Drag the **contents** of the folder, not the folder itself.
5. Wait until every file has uploaded, then click **Commit changes**.

Check: the repository page now shows the README with the blue drop icon and the two maps.

## 2. Publish the website with Vercel
1. Go to **vercel.com** and click **Sign Up** (or **Log In**). Choose **Continue with GitHub**.
2. Click **Add New...**, then **Project**.
3. Find your repository in the list and click **Import**. If it isn't listed, click **Adjust
   GitHub App Permissions** and allow Vercel to see it.
4. **Don't change any settings.** The `vercel.json` file already tells Vercel what to publish.
5. Click **Deploy** and wait about a minute.
6. Vercel shows "Congratulations" and a link like `india-flood-ai.vercel.app`. Open it: you
   should see the flood map.

## 3. Add the link to the README
1. On GitHub, open `README.md` and click the **pencil** (edit) button.
2. Replace the text *add your Vercel link here after deploying...* with your Vercel link.
3. Click **Commit changes**.

## Updating the forecast later
The website shows the forecast from the date printed at the top of the page. To update it:
1. Run the AI's forecast and export steps (see `ai/README.md`, "Update the website").
2. Upload the changed files in `site/data/` to GitHub (**Add file**, then **Upload files**).
3. Vercel notices the change and updates the website by itself within a minute or two.

## If something goes wrong
- **Vercel says "No Output Directory named 'site' found":** check that the `site` folder and
  `vercel.json` were uploaded to the top level of the repository, not inside another folder.
- **The page says it couldn't load the map data:** check that `site/data/districts.geojson`
  and `site/data/meta.json` are in the repository.
