# Testing

## 1. How I test

Every pull request and every push to `main` runs my GitHub Actions pipeline. I only merge when it passes. The pipeline:

1. Checks code style with ruff (lint and format).
2. Scans my code for security problems with bandit.
3. Checks my dependencies for known vulnerabilities with pip-audit.
4. Runs Django's system checks and checks for missing migrations.
5. Runs all the automated tests against a real PostgreSQL database, with `DEBUG` turned off.

Latest run on `main`: 9 tests, all passed (8 December 2026). Evidence: https://github.com/NoMaRu123/Footprint/actions/runs/48061846863

## 2. Automated tests so far

| ID | Requirement | What the test does | Expected result | Result |
|---|---|---|---|---|
| T01 | Setup | Opens the home page | Page loads (200) and shows "Footprint" | Pass |
| T02 | Setup (HTMX) | Calls the ping view that HTMX uses | Returns a small HTML fragment, not a full page | Pass |
| T03 | US01 | Signs up with a username and a strong password | Account is created, user is logged in and sees "Hi, alex" | Pass |
| T04 | US01 | Logs in, then logs out | Login works; after logout the page shows "Log in" again | Pass |
| T05 | US01 | Logs in with the wrong password | Login is refused and the user is not logged in | Pass |
| T06 | US02, US03 | Opens My log without logging in | Redirected to the login page | Pass |
| T07 | US02 | Adds an entry with a title, what I did and 45 minutes | Entry is saved, belongs to the logged-in user, minutes = 45 | Pass |
| T08 | US03 | Two users each have an entry; one opens My log | Sees their own entry only, never the other user's | Pass |
| T09 | US02 | Submits an entry with an empty title | Form shows an error and nothing is saved | Pass |

Test files: `core/tests/test_views.py` (T01, T02), `accounts/tests.py` (T03 to T05), `logbook/tests.py` (T06 to T09).

## 3. Tests still to come

| ID | Requirement | Planned test | When |
|---|---|---|---|
| T10 | US04 | Editing an entry keeps the original time and stores each edit with its own time | S10 |
| T11 | US03 | Opening another user's entry by its ID returns 404 | S10 |
| T12 | US05 | Only allowed file types and sizes can be uploaded; private files can't be reached by URL | S12 |
| T13 | US08, US09 | The public link shows public entries only, never private ones or personal details | S14–15 |
| T14 | US10 | Every AI answer cites real entries, and it says it doesn't know when there is no evidence (about 50 test questions) | S16–20 |
| SEC | Security plan | One test per security control, e.g. stored XSS is escaped, POST without a CSRF token gets 403, the 6th failed login is locked | S19–20 |
| ZAP | Security plan | OWASP ZAP scan of the staging site | S19–20 |
| UT | US02, usability | User trials with 5–10 classmates: I time how long a log entry takes (target under 3 minutes) and they fill in a SUS questionnaire | S21–22 |

## 4. What I've learned so far

The access test (T08) checks that entries are always loaded through the logged-in user, never from an ID in the request, so one of the most common security holes is covered from the start. Running the tests against PostgreSQL in CI, while I use SQLite on my laptop, means a difference between the two databases would show up before I merge.
