# Footprint requirements

Status at 7 Dec 2026. GitHub issue numbers are in brackets.

## Where the requirements came from
1. My own experience: being asked if I used AI for an assignment I wrote myself, and writing monthly learning reports from memory during my internship at Citco.
2. The review of existing tools in the proposal (Grammarly Authorship, Turnitin Clarity, PebblePad, Mahara, Credly, LinkedIn, GitHub's contribution graph, Resumechat.ai).
3. Feedback from my supervisor in our weekly meetings.
4. A classmate survey (planned). The ethics forms are with my supervisor for review and will be submitted by 18 Dec, so the survey moves to January. Until then the requirements rely on sources 1 to 3, as planned in the proposal's risk table.

## Users
- **Learner**: logs what they learned and builds a portfolio.
- **Visitor**: for example an interviewer, who views a learner's public portfolio.
- **Lecturer**: reviews a student's learning record (lower priority).

## User stories (MoSCoW)

| ID | User story | Acceptance criteria | Priority | Status |
|---|---|---|---|---|
| US01 | As a learner, I can sign up, log in and log out, so that my log is private to me. | Sign up with username and password; wrong password is rejected; logged-out users are sent to the login page. | Must | Done (#4) |
| US02 | As a learner, I can add a learning entry quickly and with little effort, so that logging becomes a habit. | Entry has a title, what I did and optional minutes; the server sets the time; there is no timer in the app; a typical entry takes under 3 minutes in user testing. | Must | Done, user timing still to do (#5) |
| US03 | As a learner, I only see my own entries. | Another user's entries never appear in my list, and opening their entry by ID is refused. | Must | Done for the list (#5) |
| US04 | As a learner, I can edit an entry, and the edit history is visible. | The original time cannot be changed; every edit is stored with its own time. | Must | To do (#15) |
| US05 | As a learner, I can attach evidence (files and links) to an entry. | Only allowed file types and sizes; files are not publicly reachable unless the entry is public. | Must | To do (#17) |
| US06 | As a learner, I can note how I used AI for an entry. | Optional field shown with the entry on the portfolio. | Must | To do (#18) |
| US07 | As a learner, I can see a dashboard and an activity timeline. | Shows entries per week and total time. | Must | To do (#19) |
| US08 | As a learner, I can share my portfolio with one link and choose what is public. | Entries are private by default; the link shows only public entries. | Must | To do (#21) |
| US09 | As a visitor, I can view a public portfolio and its timeline without an account. | Private entries and personal details never appear. | Must | To do (#22) |
| US10 | As a visitor, I can ask the portfolio a question and see which entries the answer came from. | Every answer cites real entries; it says it doesn't know when there is no evidence. | Must | To do (#23, #24) |
| US11 | As a learner, I can tag my entries. | Filter the log by tag. | Should | To do (#16) |
| US12 | As a learner, I get a daily reminder to log. | Can be turned off. | Should | To do |
| US13 | As a lecturer, I can view a student's record when the student shares it with me. | Read-only access. | Could | To do |
| US14 | Mobile app and offline logging. | | Won't (this year) | |

## Non-functional requirements

| ID | Requirement | How it will be checked |
|---|---|---|
| NF01 | Security: follow OWASP practices from my security plan (passwords hashed, CSRF on forms, access control on every entry, safe uploads). | Unit tests for access control; Bandit, pip-audit and an OWASP ZAP scan of staging (#25, #26) |
| NF02 | Privacy: entries private by default; only the data needed is collected. | Tests for the portfolio view; ethics declaration |
| NF03 | Trust: entry times are set by the server and edits are recorded. | Unit tests |
| NF04 | Speed: logging an entry is low-friction and takes under 3 minutes, with no timer shown to the user; pages load in under 1 second for a normal user. | I time participants myself during user trials; Locust load test later |
| NF05 | Quality: every change runs through CI (tests and ruff), with at least 80% coverage on core code. | GitHub Actions |
| NF06 | Accessibility: readable on a phone screen, labelled form fields. | Manual check and a Lighthouse run |
| NF07 | AI accuracy: at least 90% grounded answers and 90% correct "I don't know" answers on the question set. | AI evaluation in February |

## Changes since the proposal
- The proposal aimed for an entry in under 30 seconds. I changed this to under 3 minutes, because 30 seconds leaves no time to think about what was learned and write it properly, and the record is only useful if entries are thoughtful. I also decided not to show a timer in the app, because it would put pressure on the user. I will time participants myself during testing instead.
