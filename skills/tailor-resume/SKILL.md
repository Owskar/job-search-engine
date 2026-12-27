---
name: tailor-resume
description: >
  This skill should be used when the user asks to "tailor my resume for this job", "update my resume for this JD",
  "make my resume ATS friendly", "why is my resume not getting shortlisted", "check my resume against this job", or "improve my
  CV". Compares the resume with a job description and edits it truthfully in its original format.
---

# Tailor resume

Make the user's real experience easy to see for one role. Never invent it.

## 1. Compare

List the posting's requirements, must-haves first. Mark each one:

- **Shown**: already clear in the resume
- **Hidden**: true, but missing or badly worded
- **Missing**: no evidence

Show this as a short table. Ask about Missing must-haves in one message: "Have you used X anywhere, even in a project?" Add one only if the user confirms it and says where.

## 2. Edit

- Work on a copy and keep the original format: LaTeX stays LaTeX, Word stays Word. Load the matching document skill if there is one.
- Rewrite the summary for this role in 2-3 lines.
- Move the most relevant bullets and skills up; cut what does not help.
- Use the posting's own term where it is the same thing ("PostgreSQL" for "Postgres").
- Shape bullets as action, what, result. Use only numbers the user gave. If one would help, ask for it.
- Keep titles, employers, dates and degrees exactly as they are.

## 3. Keep it readable by software and people

One column, standard headings, real text rather than images, no key facts in headers or footers, usual fonts, one page under about 8 years of experience and two at most above. Do not hide keywords in white text or stuff them.

Do not promise an "ATS score". Systems differ, and any number would be made up. Report matched and missing requirements instead.

## 4. Check and deliver

Extract the text from the final PDF to confirm it reads in order and nothing is cut off. Look at the rendered page. Save as `Name_Role_Company_Resume` in the original format plus PDF, leaving the main resume untouched. List what changed and what is still missing for this role.

If the new version should be the default, update `resume_file` in the profile.
