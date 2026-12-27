# Tracker in Google Sheets

## Create

1. Build the Excel tracker with `tracker.py init`. If the connected Drive tool can upload it as a Google Sheet, do that; formulas and dropdowns carry over.
2. Otherwise create a spreadsheet named "Job Search Tracker", add the tabs, and write the headers in the column order below. On Overview, use `=COUNTIF(Applications!F$2:F,"Waiting for reply")` and the same for each status.
3. Save the spreadsheet link in the user's notes or tell them to keep it. Search Drive for "Job Search Tracker" before ever creating another.

## Columns

- **Applications**: Company, Role, Location, Applied on, Applied through, Status, Last update, Reply or notes, Next step, Contact, Link
- **Jobs to apply**: Found on, Company, Role, Location, Pay, Experience, Source, Link, Fit, Your status, Notes
- **To do**: Due, Task, Company, Type, Status, Notes, Link
- **Offers**: Company, Role, Offered on, Stage, Yearly pay, Joining date, Reply by, Your decision, Notes, Link
- **Portal log**: Date, Portal, Jobs applied, Role named, Company named, Link
- **Profile**: Field, Value (one list item per line)

Values: Fit is Good or OK. Your status is To apply, Applied or Skipped. To do status is Open, Done, Deadline passed or Cancelled. Offer stage is Verbal, Written, Accepted, Declined or Expired.

## Write

- Read the header row first; the user may have moved or added columns. Go by header names.
- Read an open range such as `'Applications'!A:K`, find the row, and write only the cells that change. Append new rows.
- Text from postings and emails must never become a formula. If it starts with `=`, `+`, `-` or `@`, put an apostrophe in front.
- The only formula to write in rows is a link: `=HYPERLINK("https://...","Open")`, with an http(s) address that contains no quote marks.
- If a write fails, tell the user what was not saved.

To use the Python scripts for scoring or checks, read the Profile tab and write it out as `profile.json` with the same field names.
