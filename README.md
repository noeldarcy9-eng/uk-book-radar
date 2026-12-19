# The UK Book Radar

A GitHub Pages book-discovery site covering fiction, motor racing, movies, television and history.

## Publish
1. Create a **public** GitHub repository named `uk-book-radar`.
2. Upload `index.html`, `books.json`, `update_books.py`, `README.md` and `.github/workflows/update.yml`, preserving the folder structure. The easiest way to preserve the workflow folder is to unzip locally and push the folder using Git, or use GitHub's web editor to create the workflow file at its full path.
3. In repository **Settings > Pages**, choose **Deploy from a branch**, branch **main**, folder **/(root)**, and Save.
4. Under **Actions > Update books**, select **Run workflow** to populate the catalogue. Scheduled updates run on Mondays, subject to GitHub Actions scheduling availability.
5. Your site address will be `https://YOUR-USERNAME.github.io/uk-book-radar/`.

## Important accuracy note
Open Library's first publication year is **not** a verified UK release date. Results are a discovery feed, not a complete or reliably date-sorted UK release calendar. Links search Waterstones and do not indicate stock or price. Wishlist is saved in the current browser only.

The updater uses Open Library's documented search API and retains the previous catalogue if all searches fail. GitHub Actions requires workflow write permissions for committing data changes; check repository Settings > Actions > General > Workflow permissions if updates fail.
