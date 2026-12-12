---
id: PRM-COD-001
name: MERN to Next.js Full-Stack Migration Engine (v1)
description: "Production-grade migration framework for auditing and converting MongoDB, Express, React, and Node codebases into a unified Next.js App Router application with zero downtime."
category: coding
structure_type: raw_prompt
components_detected:
  - prompt_body
target_platform: universal
access: admin_only
author: founder
hash: 78d4076857be
immutable: true
---

# MERN to Next.js Full-Stack Migration Engine (v1)

> **Sovereign Founder IP.** Read-only to AI. Copy to task sandbox before execution.

---
## Master Prompt Body

### MERN → Next.js Full-Stack Migration: Audit & Build Prompt

```jsx
# MERN → Next.js Full-Stack Migration: Audit & Build Prompt

The full codebase (MongoDB + Express + React + Node) is provided in the
attached folder — treat everything in it as the current, live state of the
site/app. Do not assume or infer file structure, schema, or routes; read the
actual folder before starting the audit.

**Migration target:** a single, unified Next.js app (App Router) where the
Express/Node backend logic is migrated into Next.js Route Handlers
(`app/api/**/route.ts`) and server logic (Server Actions, Server Components),
not kept as a separate service — build this the way an experienced full-stack
engineer would, production-grade, not a quick port.

---

## STEP 0 — Preconditions (answer by reading the folder, not by asking)

**Frontend (React side)**
- Vite or CRA? (changes env prefix: `VITE_*` vs `REACT_APP_*`, and tooling)
- TypeScript or JavaScript?
- Package manager (npm/yarn/pnpm — check lockfile) and Node version in use
- CSS approach in use (Tailwind config, CSS Modules, styled-components, etc.)
- State management in use (Redux, Context, Zustand, React Query, etc.) —
  note what moves to Server Components vs. what stays client-side

**Backend (Express/Node side)**
- Locate and list every Express route file and its mounted path/prefix
- Identify the Mongo connection setup (Mongoose or native driver?), and
  where the connection is instantiated/pooled
- List every Mongoose schema/model, with fields, relations (refs), and
  indexes
- Identify all middleware in use (auth guards, CORS, rate limiting, file
  upload/multer, error handlers, logging) — each needs an equivalent in
  Next.js
- **Auth**: inspect the actual implementation and confirm which of the
  following it is before proposing a migration path — do not assume:
  - Custom JWT (cookie or localStorage/Authorization header?)
  - Session-based (`express-session` + store — Mongo/Redis?)
  - Third-party (Auth0/Firebase/Clerk/etc.)
  - Migrate the *equivalent* pattern into Next.js idiomatically (e.g. custom
    JWT → HTTP-only cookies + middleware.ts route protection; sessions →
    a Next-compatible session store; third-party → its official Next.js
    SDK/App Router integration). Flag if the existing pattern is insecure
    (e.g. JWT in localStorage) and recommend fixing it as part of the
    migration, but confirm with me before changing auth *behavior*.
- File uploads: where are files stored today (local disk, S3, Cloudinary)?
  Local disk storage will not work on Vercel — flag this explicitly.
- Any cron jobs / scheduled tasks / background workers in the Node backend
  — these need a Vercel-compatible equivalent (Vercel Cron, external queue).
- Any WebSocket / real-time (Socket.io) usage — flag as a hard
  incompatibility with standard Vercel serverless functions, needs a
  separate solution (e.g. Pusher, Ably, or a dedicated Node host).
- How blog/resources/admin-panel content is currently fetched (REST calls
  from React to Express, GraphQL, or direct DB client) — locate the actual
  fetching code, not the intended architecture.

Only ask me if something is genuinely ambiguous after inspecting the
folder — otherwise proceed straight into Step 1 using what you found.

---

## STEP 1 — FULL AUDIT (written summary before touching code)

- List every route/page currently in the app (React Router config or file
  structure).
- List every Express API endpoint: method, path, middleware chain,
  request/response shape, and the Mongo model(s) it touches.
- List every component, flagged presentational vs. stateful/side-effecting
  (useEffect, API calls, localStorage, WebSocket, browser APIs).
- List every Mongoose model/schema with fields, types, validation, and refs.
- List all external dependencies (frontend and backend); flag Next.js
  compatible vs. needs-replacing (Vite-only plugins, Express-only
  middleware, Node-only libraries not edge/serverless-safe).
- List all `VITE_*`/`REACT_APP_*`/backend `.env` vars; note Next.js
  renaming (`NEXT_PUBLIC_*` for client-exposed vars, plain names for
  server-only secrets) and which need re-adding in Vercel project settings
  — flag any secret currently exposed to the client that shouldn't be.
- Flag browser-only API usage (`window`, `document`, `localStorage`)
  outside event handlers — these need `"use client"` boundaries or SSR
  guards.
- List current SEO elements per page (meta tags, titles, OG tags).
- Confirm current sitemap/robots setup in `/public` and how each is
  generated (static file, build script, cron).
- **Additional audit items commonly missed:**
  - Third-party scripts: analytics (GA/GTM), chat widgets, consent/cookie
    banners
  - Contact/lead form submission target — actual endpoint, and what happens
    server-side (email send, DB write, CRM webhook)
  - Auth-gated or role-gated routes/pages, and how gating is enforced today
    (client-side redirect only vs. actual server-side check — flag if it's
    currently client-side only, since that's a security gap worth fixing)
  - CORS configuration — becomes irrelevant once frontend+backend are
    unified, but flag if any *other* consumer relies on the current API
  - Rate limiting / abuse protection on public endpoints (contact forms,
    auth)
  - URLs that won't map 1:1 into App Router conventions (dynamic segments,
    trailing slashes, case sensitivity) — flag where redirects are needed
  - External image hosting domains in use (for `next/image`
    `remotePatterns`)
  - Database connection pattern under serverless (Mongoose connection
    reuse/caching is required to avoid connection exhaustion on Vercel —
    confirm current setup doesn't already break in a serverless context)
- Capture a performance baseline on the current live site (Lighthouse /
  Core Web Vitals) so Step 4 has something concrete to compare against.

---

## STEP 2 — MIGRATION PLAN (present before coding, wait for approval)

- Map every existing page route to its Next.js `app/` route — 1:1, nothing
  added or removed. Call out routes needing redirects rather than clean
  renames.
- Map every Express endpoint to a Next.js Route Handler or Server Action —
  specify which of the two per endpoint, and why (mutations from forms →
  Server Actions where practical; endpoints consumed by client-side fetch/
  polling → Route Handlers).
- Identify Server vs. Client Components (state, forms, browser APIs,
  real-time → Client).
- Propose the Mongoose/MongoDB connection strategy for the serverless
  environment (cached global connection pattern).
- Propose the auth migration plan for the confirmed auth type from Step 0,
  including how protected routes/pages/API handlers enforce it
  server-side (middleware.ts + per-route checks, not just client redirects).
- Propose folder structure for pages, blog, resources, and `app/api/`
  organization mirroring current Express route grouping.
- Propose Metadata API usage per route, replacing manual `<head>` tags.
- Propose sitemap generation: static files vs. dynamic `app/sitemap.ts`
  reading from MongoDB directly (via the migrated data layer) for
  blog/resources.
- Propose caching/revalidation strategy for DB-backed pages (ISR interval
  vs. on-demand revalidation triggered from the admin panel on
  publish/update).
- Propose a solution for anything flagged as Vercel-incompatible in Step 0
  (file uploads → object storage service; WebSockets → managed real-time
  service; cron jobs → Vercel Cron or external scheduler).
- Flag anything requiring actual backend/schema changes, not just a
  frontend rewrite.
- List realistic things that could break, needing manual testing
  post-migration (auth sessions, form submissions, file uploads, admin
  panel writes reflecting on the site).
- Confirm Vercel project setup steps needed on your end (env vars, build
  settings, MongoDB Atlas IP allowlist for Vercel's dynamic IPs, domain
  connection).
- Define what "visually/behaviorally identical" means for verification
  (side-by-side manual review vs. screenshot diffing) — pick one method now.
- Note a rollback plan: how to revert to the current live deployment
  quickly if cutover surfaces a problem.

---

## STEP 3 — BUILD, IN THIS ORDER

1. Scaffold the new Next.js app on a new branch (empty shell, correct
   config, TypeScript/JS and CSS setup matching Step 0 findings).
2. Set up the MongoDB/Mongoose connection layer for serverless (cached
   connection, models directory) — verify it works with one trivial read.
3. Migrate auth (per the Step 2 plan) end-to-end and verify login/logout/
   protected-route access works before building anything else on top of it.
4. Migrate static pages first (home, services, about, contact, privacy,
   terms) — fully working and visually identical before moving on. Port the
   contact form's actual submission logic (email/DB write), not just markup.
5. Set up Metadata API for every existing page (unique title + description
   minimum).
6. Build `app/robots.ts` and the static-route entries of `app/sitemap.ts`.
7. Migrate the blog section (listing + individual post pages), pulling from
   MongoDB via the migrated data layer — not hardcoded.
8. Migrate the resources section the same way.
9. Migrate any remaining admin-gated or role-gated routes, with real
   server-side enforcement.
10. Migrate file upload flows to the chosen Vercel-compatible storage.
11. Extend `app/sitemap.ts` with dynamic DB-driven entries for
    blog/resources.
12. Push to the branch and confirm the Vercel preview deployment builds and
    runs correctly, including a live MongoDB Atlas connection.

---

## STEP 4 — VERIFY NOTHING WAS MISSED

- Diff the full route list from Step 1 against what now exists — 1:1
  coverage.
- Diff the full API endpoint list from Step 1 against the new Route
  Handlers/Server Actions — 1:1 coverage of functionality.
- Confirm every page has a unique title + meta description.
- Confirm all internal links still work.
- Confirm sitemap.xml and robots.txt are live and correctly structured on
  the preview deployment.
- Confirm images use `next/image` with `remotePatterns` covering external
  hosts.
- Confirm auth flows (login, logout, session persistence, protected route
  access, role gating) all work identically to before.
- Confirm forms (contact, any admin-panel writes) actually persist/send.
- Confirm file uploads work against the new storage target.
- Re-run the performance check from Step 1's baseline and compare.
- Verify against the "identical" definition agreed in Step 2.
- Final cutover checklist: connecting the real domain in Vercel, re-adding
  all env vars (including MongoDB URI, auth secrets), MongoDB Atlas network
  access for Vercel, DNS changes, re-submitting sitemap.xml to Google
  Search Console after go-live, and confirming the rollback path is ready.

---

## Constraints

- New branch only (e.g. `nextjs-migration`); never commit directly to main.
- Vercel-native conventions (`app/sitemap.ts`, `app/robots.ts`,
  `next/image`, Route Handlers, Server Actions, `middleware.ts`).
- Set up a Vercel preview deployment from this branch for live review
  before merge.
- Pure migration — no new pages, features, or sections. Anything new is a
  separate follow-up.
- Do not touch main or the live site without explicit approval.
- Do not skip the audit or plan steps, even if the codebase looks simple.
- Do not silently change auth behavior or security posture — flag issues,
  propose fixes, but confirm before implementing changes beyond a like-for-
  like migration.
```
