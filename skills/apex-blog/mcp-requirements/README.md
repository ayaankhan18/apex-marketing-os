# MCP Requirements — apex-blog

This file lists every MCP connector this skill can use, in priority order, with fallback logic — for BOTH research and image generation. Before either stage runs, check which connectors are actually active in the current session and pick accordingly.

---

## 1. Research chain (trend/keyword/topic research)

### Free tier — **ACTIVE TIER: `free`** ← founder edits this line to switch tiers

| Priority | Tool | Notes |
|---|---|---|
| 1 | Available Google-adjacent connectors | No dedicated Google Trends / Keyword Planner / Search Console MCP exists in the registry yet — checked via `search_mcp_registry`. Until one appears, treat this as `web_search`/`web_fetch` targeted at Google-indexed sources. |
| 2 | `web_search` + `web_fetch` | General trend/gap research, source of record for the free tier |

### Paid tier (switch to this once Semrush/Ahrefs/Perplexity subscriptions are active)

| Priority | Tool | Notes |
|---|---|---|
| 1 | **Perplexity** + **Semrush** — run in parallel | Semrush set as the named default (founder has a Semrush subscription). Perplexity for synthesis/narrative trend context; Semrush for hard keyword volume, competitor gap, and traffic data. Inactive until `ACTIVE TIER` below is switched to `paid`. Ahrefs can replace Semrush here later with a one-line edit if the founder switches providers. |
| 2 | `web_search` + `web_fetch` | Fallback only if both above are unavailable or fail |

**To switch tiers:** change the `ACTIVE TIER` line above from `free` to `paid`. Nothing else in this skill needs editing — `research/trends.md` reads whichever tier is marked active here, never a hardcoded tool name.

**Evidence-quality rule applies regardless of tier** (see `research/trends.md`): thin/contradictory/inaccessible sources get flagged explicitly, never silently backfilled with assumptions — this doesn't change whether you're on the free or paid tier.

---

## 2. Image generation chain

| Priority | Tool | Notes |
|---|---|---|
| 1 | **Nano Banana** (Gemini image gen) | Default — use if connected |
| 2 | **Higgsfield** | Fallback if Nano Banana isn't connected or a call fails |
| 3 | **Canva** | Final fallback — `Canva:generate-design` / `Canva:create-design-from-brand-template` (note: Canva's generate-design does NOT support `presentation` type, but does support image assets) |

### Fallback logic
1. Check the active tool list for Nano Banana. If present → use it.
2. If absent, or the call errors → check for Higgsfield. If present → use it.
3. If neither is present or both fail → use Canva.
4. If none of the three are available → do NOT fabricate an image. Tell the founder which MCPs are missing; output prompts to `image-prompts.md` only.

**Never silently skip image generation without saying so** — always report which tool actually generated each image.

---

## How to check what's connected (either chain)

- Scan the current tool list for names matching: Nano Banana, Higgsfield, `Canva:*`, Perplexity, Semrush, Ahrefs.
- If unsure, call `search_mcp_registry` with relevant keywords, then `suggest_connectors` if the founder hasn't connected something needed and nothing else covers it.

## Other MCPs noted but not wired in yet

| Purpose | Example MCP | Status |
|---|---|---|
| Publishing | WordPress/Ghost MCP | Not needed — output defaults to `.md` per founder's instruction |
| Real Google Trends/Keyword Planner/Search Console | — | Doesn't exist as an MCP connector yet; re-check `search_mcp_registry` periodically, add here the moment one appears |

## Expandability

- **New research tool** → add a row to the relevant tier table above.
- **New image tool** → add a row to the image chain table above.
- **Tier switch** → one line edit (`ACTIVE TIER`), nothing else changes anywhere in the skill.
