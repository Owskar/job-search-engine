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

## Limits

It does not sign in to job portals and apply for you, get past CAPTCHAs, or guess HR addresses. It cannot promise replies or interviews.
