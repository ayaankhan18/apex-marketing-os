# Conversion Funnels

Maps how reach actually turns into pipeline, so content isn't chosen purely for engagement with no path to a client or lead. Sits alongside `strategy/content-strategy.md` (the content mix) and `strategy/cta-strategy.md` (the specific CTA per post) — this file is the connective layer: which funnel stage is this post serving, and what should happen after someone engages with it.

**How to use this file:** before finalizing a piece of content, ask which stage it's serving. Not every post needs to convert — awareness content is legitimate — but the *mix* across a calendar (`workflows/content-calendar.md`) should include all three stages, not just top-of-funnel reach content.

---

## Top of Funnel (TOFU) — Reach & Awareness

**Goal:** Get seen by people who don't know the brand yet.
**Content types:** Reels/Shorts using `ideation/hook-taxonomies.md` + `ideation/visual-hooks.md`, trend-jack content, Contrarian/Common Enemy/Question-Provocation angles.
**What happens next:** Profile visit. This only works if the profile itself (bio, pinned post) gives a reason to stay — see "Profile Layer" below.
**Measured by:** reach, views, follows — tracked in `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`.

## Middle of Funnel (MOFU) — Trust & Authority

**Goal:** Convert a casual viewer into someone who trusts the brand's actual competence.
**Content types:** `templates/technical-breakdowns.md` (code/checkout/design/ad teardowns), Data Tear-Down and Myth-Busting angles, case-study-style Personal Story content.
**What happens next:** Save, share, or a DM/comment that signals genuine interest — not necessarily a lead yet, but the audience is now paying attention to substance, not just entertainment.
**Measured by:** saves, shares, DM volume, comment quality (specific questions vs. generic reactions) — tracked in `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`.

## Bottom of Funnel (BOFU) — Conversion

**Goal:** Turn an engaged follower into an inbound lead or discovery call.
**Content types:** Case studies with real (sourced) results, direct offer posts, "comment [KEYWORD] for [resource]" DM-automation posts, Before-After-Bridge angle content framed around a specific outcome.
**What happens next:** DM opt-in, newsletter signup, or discovery-call booking — the specific mechanism depends on what's actually set up (see note below).
**Measured by:** DM keyword responses, link clicks, booked calls if trackable — tracked in `~/Downloads/Apex User/outputs/<brand_slug>/analytics/performance-log.md`.

**Note — DM-keyword/automation mechanics depend on what's actually connected.** "Comment AUDIT for the checklist" only works if there's a real process behind it (a person responding, or a connected automation tool). Check `tools/mcp-requirements.md` before promising an automated flow — if nothing's connected, either propose adding it there or write the CTA as a manual DM ask instead of implying automation that doesn't exist.

---

## Profile Layer (Connects TOFU → MOFU)

The pinned post and bio are what a TOFU-driven profile visit actually converts on. If this skill generates a "best offer" or authority pinned-post recommendation, treat it as its own deliverable — not embedded inside a normal content-calendar entry — since it changes far less often than regular posts.

---

## Applying This to the Calendar

When building a content calendar (`workflows/content-calendar.md`), check the mix across funnel stages, not just across pillars/platforms:
- A calendar that's 90%+ TOFU generates reach without pipeline — flag this to the user rather than silently continuing the same mix.
- A calendar that's mostly BOFU reads as constantly selling and can suppress reach — balance matters both ways.
- There's no fixed "correct" ratio here since it depends on the account's current goals (`strategy/goals.md`) — if goals aren't filled in yet, default to a roughly even TOFU/MOFU split with occasional BOFU, and flag the assumption per `README-USER.md` conventions.
