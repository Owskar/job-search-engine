# Job Search Engine

Finds jobs that match your profile, writes a tailored email for each, sends it to the address the employer published, and tracks everything in one sheet.

## Install

In Claude Code:

```
/plugin marketplace add Owskar/job-search-engine
/plugin install job-search-engine@owskar
```

## Start

Attach your resume and say **"Set up my job search"**. Then say **"Find jobs for me"**.

## What it does

| Say | Skill |
|---|---|
| "Set up my job search" | job-setup: profile from your resume, preferences, tracker |
| "Find jobs matching my profile" | find-jobs: searches, verifies and scores openings |
| "Apply to the good ones" | apply-by-email: finds the published HR address, writes, checks and sends |
| "Tailor my resume for this job" | tailor-resume: truthful edits in your own format |
| "Did anyone reply?" | check-replies: replies, tests, deadlines, follow-up drafts |
| "How is my job search going?" | job-tracker: Excel or Google Sheets |
| "Prepare me for my interview" | interview-prep: questions, mock interview, offer comparison |
| "Run this every day at 9 AM" | daily-job-run: the full loop, on a schedule |

## Connect

- **Email** (Gmail or Outlook) to send applications and read replies. If your connector can only save drafts, you press send.
- **Google Sheets and Drive** (optional) for a live tracker. Without them you get an Excel file.
- **Calendar** and a **job board** connector (optional).

The plugin contains no accounts, keys or personal data. Each person uses their own.

## How sending works

- **Review mode** is the default: you see each email before it goes.
- **Auto mode** is your choice: matching applications go out without asking, 5 a day unless you change it, 10 at most. Replies, follow-ups and offers always wait for you.
- It emails only addresses that employers published for applications. Other jobs go on a list with links for you to apply.
- It never contacts your current employer and never claims skills you don't have.

## Data and privacy

This plugin is a set of written instructions. It has no server, analytics or tracking, and its author receives none of your data.

**Reads:** your resume, job postings, your job tracker, and job-related email in the account you choose. Your calendar too, if you connect it.

**Stores:** your job profile (name, contact details, experience, preferences), your applications, and the contact addresses employers published. These are kept in your own tracker, in Google Sheets or an Excel file you control. Delete the tracker to remove them. Sent emails and drafts stay in your mailbox.

**Sends:**

| Where | What | When |
|---|---|---|
| Employers, through your email account | Your application email, contact details and resume | After you approve it, or automatically if you turn on auto mode |
| Your email, spreadsheet, file storage and calendar services | Drafts, tracker updates, interview events | While the plugin is working for you |
| Web search and job sites | Job titles, skills, locations and company names. Not your name, contact details or resume | When searching for jobs or researching a company |

The plugin does not bundle any connectors. It uses the ones you have connected, and each service handles data under its own terms. Claude handles your conversations under Anthropic's terms.

Full policy: [PRIVACY.md](PRIVACY.md).

It is told never to store passwords, government ID numbers or bank details. It is meant for adults looking for work, not for anyone under 18.

## Troubleshooting

- **Emails are saved but not sent:** your email connector may only save drafts. Open the draft and press send.
- **It cannot find your tracker:** connect Google Sheets, or attach the Excel file again.
- **Few jobs found:** add nearby cities or remote work, or more job titles.
- **A scheduled run did nothing:** check that email and the tracker are still connected.

## Help

Questions and bugs: [open an issue](https://github.com/Owskar/job-search-engine/issues), without personal details. Security problems: see [SECURITY.md](SECURITY.md).

## Limits

It does not sign in to job portals and apply for you, get past CAPTCHAs, or guess HR addresses. It cannot promise replies or interviews.
