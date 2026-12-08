# 002: Use HTMX instead of a separate JavaScript front end

Date: October 2026
Status: Accepted

## Context
Some parts of the app should update without a full page reload, for example adding an entry or filtering the log. I am one person with a fixed deadline, and I am stronger on the back end than the front end.

## Options I looked at
- A separate React app talking to a Django REST API
- Django templates with HTMX
- Plain Django templates with full page reloads

## Decision
I chose Django templates with HTMX. HTMX lets a button or form swap part of the page with HTML that Django sends back, so I don't need a separate JavaScript app.

## Consequences
- One codebase and one language for most of the work, which is faster for me to build and test.
- Security stays simpler: Django's CSRF protection and template escaping still apply.
- If I build a mobile app later, I will need to add an API at that point.
