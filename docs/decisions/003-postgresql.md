# 003: Use PostgreSQL, with SQLite for local development

Date: October 2026
Status: Accepted

## Context
Footprint needs a reliable database for users, entries and evidence. The planned AI assistant also needs to search entries by meaning, which needs vector search. I have used MySQL before, but I am still fairly new to databases.

## Options I looked at
- MySQL
- PostgreSQL
- SQLite only

## Decision
I chose PostgreSQL for Docker, CI and deployment, because it works well with Django and has the pgvector extension for the AI search later. On my laptop I use SQLite with `runserver`, because it needs no setup.

## Consequences
- One database can hold both the normal data and the AI embeddings, so I don't need a separate vector database.
- Using two databases means a small risk that something works in SQLite but not in PostgreSQL. CI runs the tests against PostgreSQL to catch this.
