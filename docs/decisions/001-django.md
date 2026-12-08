# 001: Use Django as the web framework

Date: October 2026
Status: Accepted

## Context
I wanted to build Footprint in Python, because it is the language I am most comfortable with. The app needs user accounts, a database, forms and an admin area. It also needs strong security, because it stores personal learning records.

## Options I looked at
- Django
- Flask
- FastAPI with a separate front end

## Decision
I chose Django (version 5). It already comes with login and sessions, an ORM for the database, forms, an admin panel and built-in protection against CSRF, XSS and SQL injection.

## Consequences
- I can spend my time on the features that make Footprint different, not on rebuilding login and security.
- Django has a set way of doing things, so I had to learn its structure (apps, models, views, templates) first.
- Flask would have been lighter, but I would have had to choose and connect many extra libraries myself, which adds more places for mistakes.
