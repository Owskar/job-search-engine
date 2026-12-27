# Tracker in Google Sheets

## Create

1. Search Drive for "Job Search Tracker" first. If it exists, use it.
2. Build the Excel tracker and upload it as a Google Sheet, if the connected Drive tool can. Formulas and dropdowns carry over.
3. Otherwise create a spreadsheet named "Job Search Tracker" with the tabs and columns in `tracker-format.md`.
4. Give the user the link.

## Write

- Read the header row first, since the user may have moved or added columns. Go by header names.
- Read an open range such as `'Applications'!A:K`, find the row, and write only the cells that change. Append new rows.
- The only formula to write in rows is a link: `=HYPERLINK("https://...","Open")`, with an address that contains no quote marks.
- If a write fails, tell the user what was not saved.
