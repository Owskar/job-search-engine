---
name: apply-by-email
description: >
  This skill should be used when the user asks to "apply to this job", "email HR about this role", "send my resume to
  the recruiter", "write an application email", "write a cover letter email", "apply to all the good ones", or shares a job
  description and wants to apply. Finds the published HR address, writes a tailored email, checks it, attaches the
  resume, sends it as the user has agreed, and logs it.
---

# Apply by email

Send one specific, honest email per job to the person or inbox that asked for applications.

## 1. Prepare

Load the profile and tracker (`job-setup` if missing). Read the full posting. Skip the job if the tracker or the user's sent mail shows this company was already contacted, unless the user asks for a second role there. Never contact the current employer or an excluded company.

## 2. Find the HR address

Use an address only when the employer has published it for applications or recruiting. Check in this order:

1. The posting itself
2. The company's own careers, jobs or contact page
3. A public post by the recruiter about this role that gives their address

Keep the page link and the exact line. Do not guess patterns such as firstname@company, uncover hidden addresses, or take them from contact databases: guessed emails bounce, can get the user's account marked as spam, and reach people who never asked. A general sales or support inbox does not count.

If there is no published address, add the job to Jobs to apply with its link. Offer a short note the user can paste into the form or send to the recruiter on LinkedIn themselves.

## 3. Write the email

Read `references/email-guide.md`. In short:

- Follow the posting's own instructions on subject and contents first.
- Lead with the one or two proof points closest to this role.
- Use only facts from the profile and resume. State a gap honestly or leave it out; never claim it.
- 120-200 words, plain friendly English, with short named links in the signature.

If the resume needs to change for this role, load `tailor-resume`.

## 4. Check

Write the email details to a JSON file and run:

```bash
python3 scripts/check_email.py --profile profile.json --email email.json
```

Include the last few application bodies as `previous_bodies` and today's count from the tracker as `sent_today`. Fix every blocker. Decide each warning. If Python is unavailable, go through the same points by hand: published address, one recipient, right company and role, no placeholders, true claims, resume attached, not a copy, under the daily limit.

## 5. Send

**Review mode (default):** save each email as a draft with the resume attached. Show recipient, subject, body and attachment, where the address was published, and any gap. Send only the ones the user approves. For several, show them together and accept one answer naming which to send.

**Auto mode** (only if the user turned it on in chat): send emails that pass every check, up to the daily limit. Leave as a draft, and say why, when anything important is uncertain: whether the job is open, whether the user's country is accepted, or whether the address is right.

In both modes:

- Send from the account in the profile and no other.
- If the resume cannot be attached, do not send.
- If the email tool can only save drafts, tell the user to press send themselves, and log it as Draft.
- Approval covers applications only. Replies, follow-ups and anything about pay or offers always wait for the user.

## 6. Log and confirm

After sending, check the inbox for a bounce. Then update the tracker through `job-tracker`: sent is "Waiting for reply", unsent is "Draft" with the reason, bounced is "Address failed". Record the address in Contact.

Report which applications went out and to whom, what is waiting, and what failed. Never say an email was sent unless the tool confirmed it.
