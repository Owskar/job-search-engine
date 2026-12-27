# Scoring a job

Score every job the same way, out of 100. Use only what the posting says.

## Blockers first

Mark the job **Skip**, whatever its score, when any of these is true:

- It is closed, or its closing date has passed.
- The company is the user's current employer or on the excluded list. Ignore endings such as Ltd, Pvt or Inc when comparing.
- It needs work authorization the user does not have, or is remote only for countries they cannot work from.
- It is not remote and its location is not in the preferred list, or it is remote and the user does not want remote.
- It asks for at least 2 more years of experience than the user has.
- It lists required skills and the user has none of them.
- Its highest pay is below the user's minimum, in the same currency.

## Points

| Factor | Points | How |
|---|---|---|
| Required skills | 40 | Share of required skills in the profile. Not stated: 20 |
| Preferred skills | 5 | Share of preferred skills in the profile. Not stated: 2 |
| Title | 20 | How closely it matches the nearest target title. Ignore seniority words; treat developer and engineer as the same |
| Experience | 20 | In range: 20. Take off 10 for each year short and 4 for each year over. Not stated: 10 |
| Location | 10 | Preferred place, or remote and open to the user's country: 10. Remote with countries not stated, or no location: 5 |
| Freshness | 5 | Up to 7 days: 5. Up to 21: 3. Up to 45: 1. Older: 0. Not stated: 2 |

**Good** is 70 or more, **OK** is 50-69, **Weak** is below 50.

## Matching skills

Count different names for the same thing as a match: Postgres and PostgreSQL, JS and JavaScript, Node and Node.js, K8s and Kubernetes. Do not count related but different things: Java is not JavaScript, and React is not Angular.

## Record with each score

- the skills that matched and the ones missing
- what the posting left out, such as pay, countries accepted or posting date
- "confirm it is still open" when it was posted more than 45 days ago

## Example

The profile has 3 years, Python, Django and PostgreSQL, wants Backend Engineer, and prefers Bengaluru. The posting is Backend Developer in Bengaluru, 2-5 years, requires Python, PostgreSQL and AWS, and was posted 5 days ago.

Skills 2 of 3 = 27, preferred not stated = 2, title = 20, experience = 20, location = 10, freshness = 5. Total 84, **Good**. Gap: AWS.
