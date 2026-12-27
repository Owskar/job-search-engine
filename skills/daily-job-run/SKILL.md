---
name: daily-job-run
description: >
  This skill should be used when the user asks to "run my job search", "do today's job search", "run this every day",
  "automate my job applications", "schedule my job search at 9 AM", or "stop the daily job search". Runs the full loop of
  checking replies, finding jobs, applying and updating the tracker, once or on a schedule.
---

# Daily job run

## Run once

1. Load profile and tracker. Without them, run `job-setup`.
2. `check-replies` first. A waiting interview matters more than new applications.
3. Finish drafts the user approved earlier.
4. `find-jobs`, about 25 web calls at most.
5. `apply-by-email` for the best matches, up to what is left of the daily limit. Fewer good ones are better than reaching the limit.
6. `job-tracker` for everything that changed.
7. Report briefly: urgent items, applications sent and to whom, drafts waiting for a yes, and the tracker link. Do not repeat the sheet.

## Put it on a schedule

A scheduled run starts fresh: it does not see this conversation, and may not have this plugin or files on the computer. So:

1. Confirm the tracker is somewhere a scheduled run can reach, normally Google Sheets. With an Excel file on the user's computer, explain that the run works only while that computer is on and connected.
2. Look at existing scheduled tasks and update a matching one instead of adding a second. Two would email companies twice.
3. Fill in `references/daily-prompt.md` with real profile facts, and leave no placeholder behind.
4. Show the user the time, daily limit and what will be sent without asking. Create the task after their yes.

In review mode, the scheduled run only saves drafts and lists them. Include the auto-send lines only if the user turned on auto mode in chat, and put the date they did so in the prompt.

If this session has no scheduling tool, say so and offer to run it whenever they ask.

## Pause

When the user accepts an offer or asks to stop, turn off the scheduled task, list open threads, and offer drafts to withdraw politely from active processes.
