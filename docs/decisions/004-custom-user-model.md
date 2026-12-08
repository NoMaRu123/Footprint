# 004: Use a custom user model from the start

Date: December 2026 (Sprint 2)
Status: Accepted

## Context
Django has a built-in User model. Later, Footprint users will need extra fields, such as a public portfolio name and a bio. Django's own documentation recommends setting up a custom user model at the start of a project, because changing it later is very difficult once the database has data in it.

## Options I looked at
- Keep Django's built-in User and add a separate Profile table later
- Create my own User model now, based on AbstractUser

## Decision
I created `accounts.User`, based on `AbstractUser`. For now it is the same as the built-in user.

## Consequences
- I can add fields later with a normal migration.
- It had to be set up before the first migration of the app's own tables, which is why it was done in Sprint 2, before any real data existed.
