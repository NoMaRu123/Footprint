# 005: Follow a security plan based on my Secure App module

Date: December 2026
Status: Accepted

## Context
Footprint holds personal data, and a public portfolio link is visible to anyone. In my Secure Application Programming module I wrote a list of secure coding practices for a Node and Java app. I wanted to use what I learned, but only the parts that matter for Footprint.

## Options I looked at
- Apply every practice from the module list
- Rely on Django's defaults only
- Check the list against Django and add only the essential practices that are missing

## Decision
I checked each practice against Django. Some are already covered, such as SQL injection, XSS, CSRF and password hashing, and I will prove these with tests. I picked 10 essential additions, including production settings, a 15-character password minimum, lockout after failed logins (django-axes), security logging, a Content Security Policy and custom error pages. They are planned as two short security sprints. The full plan is in `docs/security-audit.md` (to be added).

## Consequences
- Security work is focused and fits into two sprints instead of spreading across the whole project.
- Each control gets a test, which gives me evidence for the final report.
- Some items, such as account deletion and password reset, wait until the related features exist. Account deletion must be done before the user trials, because the ethics forms promise that participants can withdraw.
