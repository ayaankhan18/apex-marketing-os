# Dashboard

One place to check pipeline status instead of opening `memory/`, `freshness/`, and `improvement/` separately. Updated after every run that touches any of those files.

## Posts pending founder review
*(pulled from `brands/<brand_slug>/memory/published_posts.md` where Status = draft or needs-revision)*

*(empty — populates as posts are made)*

## Posts due for a freshness check
*(pulled from `freshness/README.md` where a post's review window has passed based on its last-reviewed date and sensitivity tier)*

*(empty — populates once posts exist)*

## Standing feedback not yet resolved
*(pulled from `improvement/README.md` / `brands/<brand_slug>/memory/feedback_log.jsonl` — recurring corrections not yet promoted into a permanent rule)*

*(empty — populates as feedback is logged)*

## Quick counts
- Total posts: 0 (draft: 0 / needs-revision: 0 / founder-approved: 0 / published: 0)
- Posts overdue for freshness review: 0
- Open feedback items: 0

## How this stays current

Every stage that writes to `brands/<brand_slug>/memory/published_posts.md`, `freshness/README.md`, or `brands/<brand_slug>/memory/feedback_log.jsonl` also updates this file's relevant section in the same pass — see `skills/apex-blog/writing/output-spec.md`'s "After generating" step and `improvement/README.md`. Don't let this file go stale; if it hasn't been touched in the same run as one of those three, refresh it before ending the response.

## Expandability
New trackable thing later (e.g. repurposed-content status) → add a new section here, pulling from wherever that thing is actually logged. Don't duplicate data — this file only summarizes, the source files above remain the source of truth.
