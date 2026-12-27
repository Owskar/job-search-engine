# Tracker format

The same tabs and columns are used in Excel and Google Sheets.

## Columns, in order

- **Applications**: Company, Role, Location, Applied on, Applied through, Status, Last update, Reply or notes, Next step, Contact, Link
- **Jobs to apply**: Found on, Company, Role, Location, Pay, Experience, Source, Link, Fit, Your status, Notes
- **To do**: Due, Task, Company, Type, Status, Notes, Link
- **Offers**: Company, Role, Offered on, Stage, Yearly pay, Joining date, Reply by, Your decision, Notes, Link
- **Portal log**: Date, Portal, Jobs applied, Role named, Company named, Link
- **Profile**: Field, Value. One row per profile field, with one list item per line inside the cell

## Allowed values (add as dropdowns)

| Tab | Column | Values |
|---|---|---|
| Applications | Status | Draft, Waiting for reply, Reply received, Assessment, Interview, Offer, Rejected, Closed, Address failed |
| Jobs to apply | Fit | Good, OK |
| Jobs to apply | Your status | To apply, Applied, Skipped |
| To do | Status | Open, Done, Deadline passed, Cancelled |
| Offers | Stage | Verbal, Written, Accepted, Declined, Expired |

## Overview tab

Title in A1, "Last updated" in A2 with the date and time in B2. From row 4, list each application status with a count formula beside it, then a total. Below that, count open tasks, jobs waiting to apply, offers, and jobs applied on portals.

| Count | Formula |
|---|---|
| Each status, with its name in A5 | `=COUNTIF(Applications!F$2:F$5000,A5)` |
| Open tasks | `=COUNTIF('To do'!E$2:E$5000,"Open")` |
| Jobs waiting to apply | `=COUNTIF('Jobs to apply'!J$2:J$5000,"To apply")` |
| Offers | `=COUNTA(Offers!A$2:A$5000)` |
| Applied on portals | `=SUM('Portal log'!C$2:C$5000)` |

## Look

Bold white headers on dark blue, first row frozen, filters on, wrapped text, wide columns for role and notes. Shade the status cell: green for Interview and Offer, yellow for Reply received and Assessment, grey for Rejected and Closed, orange for Address failed. Real dates shown as YYYY-MM-DD.

## Safe text

Text from postings and emails must never become a formula. Store it as text, and if it starts with `=`, `+`, `-` or `@`, put an apostrophe in front in Google Sheets. Links must start with http:// or https://.
