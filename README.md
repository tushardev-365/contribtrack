# contribtrack

Small API for tracking open source contributions (issues, PRs, reviews) across orgs. Built with FastAPI and [supabase-py](https://github.com/supabase/supabase-py).

## Setup

```bash
uv sync
cp .env.example .env   # fill in your Supabase project URL and key
```

Create the table by running `supabase/schema.sql` in the Supabase SQL editor.

## Run

```bash
uv run uvicorn app.main:app --reload
```

## Test

```bash
uv run pytest
```
