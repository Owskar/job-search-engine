---
name: job-tracker
description: >
  This skill should be used when the user asks to "update my job sheet", "make a job application tracker", "how many jobs
  have I applied to", "what's the status of my applications", "add this job to my tracker", "I got an interview", "I got an
  offer", "I got rejected", or when another job search skill needs to record something. Keeps the tracker in Excel or Google Sheets.
---

# Job tracker

Keep one tracker that is always true. The user edits it too, so read before writing and respect what they typed.

## Where it lives

- **Google Sheets**, if connected and the user wants it. Best for scheduled runs, because it is reachable from every session. Read `references/google-sheets.md` first.
- **Excel file** otherwise, saved in the user's folder as `Job_Search_Tracker.xlsx`. If no folder is connected, send the file after each change and tell the user to attach it next time, since it is not kept automatically.

## Tabs

| Tab | Holds |
|---|---|
| Overview | Counts by formula. Never type over them; only "Last updated" is written |
| Applications | Every application sent or drafted |
| Jobs to apply | Jobs the user must apply to on a website |
| To do | Assessments, interviews, documents and deadlines |
| Offers | Each offer, its pay and reply date |
| Portal log | Counts from job portal emails |
| Profile | Settings from `job-setup` |

Read `references/tracker-format.md` before creating a tracker or adding to it. It has every column, allowed value and formula.

## Working with the Excel file

Use the spreadsheet skill or tools available in the session.

- **Create:** build all seven tabs from the format guide, with the profile in the Profile tab. Never overwrite a tracker that exists.
- **Add:** look for the same company and role first, ignoring capitals and endings such as Ltd, Pvt or Inc. If it is there, update it.
- **Update:** change only the cells that need it. Do not move a row at Interview, Offer, Rejected or Closed back to Draft or Waiting for reply unless the user asks.
- **Check for earlier contact:** match the company name, and the domain of the address in Contact.
- **Save:** recalculate so the counts show, keep the formulas and dropdowns, and update "Last updated".

## Rules

- Match on company and role. Update the existing row; add one only for something new. Never delete rows.
- Never change something the user typed, or a status they set, unless a newer email clearly changes it. Then say so.
- Leave unknown cells empty. Dates are YYYY-MM-DD in the user's time zone.
- Record an offer in both Offers and Applications.
- Never write passwords, codes or private test links in the tracker.
- Read changed rows back to confirm the write.

## Answering status questions

Count from the Applications and To do tabs, and lead with what needs action: deadlines first, then replies waiting, then applications quiet for 7 days or more. Give the reply rate only once at least 10 were sent. Below about 5% after 30 or more, suggest checking fit, resume and email rather than sending more.
