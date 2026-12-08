# Revised project plan (midpoint, December 2026)

## 1. Where I planned to be and where I am

My proposal planned one-week sprints from 12 October. By the midpoint (Sprint 9), I planned to have all the Must-have logging features done and a first version of the shareable portfolio.

| Original sprint | Planned | Actual status on 8 Dec |
|---|---|---|
| S1 (12–18 Oct) | Repo, CI and Django setup; ethics application | Setup and CI done 4 Nov (Sprint 0). Ethics forms filled in 15 Nov, now with my supervisor |
| S2 (19–25 Oct) | User stories, wireframes, MoSCoW backlog | Done 7–8 Dec (#6, #7, #10) |
| S3 (26 Oct–1 Nov) | Data model, sign up and login, staging | Sign up and login done 3 Dec (#4). Data model done (#9). Staging not started (#20) |
| S4 (2–8 Nov) | Quick logging, server timestamps, edit history | Logging and server timestamps done 3 Dec (#5). Edit history not started (#15) |
| S5 (9–15 Nov) | Survey, tags, evidence upload | Not started. Survey waits for ethics approval |
| S6 (16–22 Nov) | Dashboard and activity timeline | Designed (wireframe), not built (#19) |
| S7 (23–29 Nov) | AI-use notes, daily reminders | Not started (#18) |
| S8 (30 Nov–6 Dec) | Portfolio v1 | Designed (wireframe), not built (#21, #22) |
| S9 (7–11 Dec) | Midpoint document and demo | On track |

In short, I have finished the setup, accounts and basic logging (3 of the 10 Must-have user stories), plus the requirements, design and decision records. I am about 4 sprints behind the original plan.

## 2. Why I am behind

1. Workload from the other modules. My Secure Application Programming project (60% of that module) and my Cloud project (100% of that module) are due about 12 days apart (the Secure App report was due on 4th December and the Cloud project is due on 16th December). In my original risk assessment I'd rated that as Medium likelihood and Medium impact and my mitigation was to "start the midpoint work early". That wasn't quite enough. I had completely underestimated the amount of time those two projects would take in those same few weeks.
2. Ethics took longer than I'd hoped. I'd planned to submit the ethics application in October, but in the end I completed the forms in November and they're now with my supervisor for review prior to the 18th December deadline. This also pushes the classmate survey to January.
3. Learning curve. This is my first full Django project. Getting it set up properly (Docker, PostgreSQL, CI with security checks) took longer than one sprint, but from that point on every change is automatically tested.
4. Not all of the time was lost to Footprint. My Secure App project directly informed Footprint's security plan (decision record 005) so the security work later in the project will be much quicker and better planned.

## 3. What I changed

5. Catch up period. After my CAs I have a 2-3 week break which I'll use to catch up on the core logging features I missed. I also have an exam on 6th January so I've planned a lighter week around that.
6. Scope using MoSCoW. All the Must-haves are in, including the AI assistant. The AI work is now 3 weeks rather than 4 and I'll build the simplest working version first. Daily reminders (Should) are now going into March. The study timer is a Could-have and there is no calendar (decision record 006).
7. Logging target. Changed from "under 30 seconds" to "under 3 minutes" (no timer in the app). I'll time the users during user testing.
8. Survey. Will be late January (after ethics approval).
9. Buffer. I kept the 2 week buffer in April as this midpoint showed that I needed it.
10. Process Portfolio. I update the portfolio on OneDrive at the end of every sprint, with the evidence from that sprint and a new row in the AI Use Log.

## 4. Revised sprint plan

| Dates | Sprint | Focus | Issues |
|---|---|---|---|
| 14–20 Dec | S10 | Viva (14 Dec), Cloud project due (16 Dec), submit ethics (18 Dec). Light week: edit history only | #15 |
| 21–27 Dec | S11 | Staging deployment, tags | #20, #16 |
| 28 Dec–3 Jan | S12 | Evidence upload, AI-use note | #17, #18 |
| 4–10 Jan | S13 | Exam (6 Jan). Light week: dashboard and activity timeline after the exam | #19 |
| 11–24 Jan | S14–15 | Portfolio v1: share link, privacy settings, public page; account deletion | #21, #22 |
| 25 Jan–14 Feb | S16–18 | Ask My Portfolio: embeddings, search, answers with citations. Survey (after ethics approval) | #23, #24, #27 |
| 15–28 Feb | S19–20 | Security sprints 1 and 2 (the 10 essentials from the security plan), ZAP scan, AI accuracy test | #25, #26 |
| 1–14 Mar | S21–22 | User trials with classmates | #27 |
| 15–28 Mar | S23–24 | Fixes from feedback; Should and Could features (reminders, study timer) | |
| 29 Mar–11 Apr | S25–26 | Performance testing, polish, buffer | |
| 12 Apr–2 May | S27–29 | Technical report, poster, portfolio | |
| 3–11 May | S30 | Final checks and submission (11 May) | |

## 5. Updated risks

| Risk | Likelihood / Impact | How I will manage it |
|---|---|---|
| Workload from other modules | High / High (was Medium / Medium) | Check every module's deadlines at the start of each sprint and plan lighter Footprint sprints around them (e.g. S10 for the Cloud project and S13 for my exam) |
| Catch-up over the break slips | Medium / High | Must-haves first; if a sprint slips, move a Should or Could item, not a Must |
| Ethics approval is late | Medium / Medium | Survey and trials are not needed for the core build; they can move by two weeks without affecting it |
| AI work takes longer than 3 weeks | Medium / High | Build the simplest version first (search plus citations), then improve. April buffer as backup |
