# 007: Keep the Django ORM instead of switching to SQLAlchemy

Date: 8 December 2026
Status: Accepted

## Context
My supervisor mentioned SQLAlchemy as something that could be good for the project. SQLAlchemy is a popular Python library for working with databases in Python code instead of raw SQL. Footprint already uses Django's own ORM for this, so I looked at whether switching would be worth it.

## Options I looked at
- Keep the Django ORM
- Switch fully to SQLAlchemy
- Use both, SQLAlchemy for some parts and the Django ORM for the rest

## Decision
I'm keeping the Django ORM. SQLAlchemy is more flexible for very complex queries, works with any framework and has strong async support, so it's a good tool to know. But Django's login, admin panel, forms and migrations are all built on its own ORM, and I would lose that if I switched. Footprint's data is simple (users, entries, tags and evidence), which the Django ORM handles well. The pgvector extension I plan to use for the AI search also works with Django, so that isn't a reason to switch either.

## Consequences
- No rewrite of Sprints 1 and 2, which would have cost around two sprints when I'm already behind.
- One way of talking to the database, which is easier to test and keep secure.
- If I ever moved Footprint from Django to Flask or FastAPI, SQLAlchemy would be the natural choice, and I would revisit this decision then.
