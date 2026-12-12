# Deliverable Output Specification

Default deliverable output is always production-ready `.md` plus companion files, saved directly into the user workspace under `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/` (with internal test sandbox in `.agents/training-output/<brand_slug>/<project_slug>/`).

## Contents
- [Scoped Directory Structure](#scoped-directory-structure)
- [`<slug>.md` — Exact Structure](#md-exact-structure)
- [`<slug>.schema.json` — Separate JSON-LD File](#schemajson-separate-json-ld-file)
- [Revision History](#revision-history)

## Scoped Directory Structure

```
~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/
├── project-brief.md          (Intake contract)
├── status-tracker.md         (Progress state)
├── blogs/
│   ├── <slug>.md             (Clean article markdown with post_meta, SEO, body, FAQs)
│   ├── <slug>.schema.json    (Valid JSON-LD schema — separate file)
│   └── versions/             (Revision snapshots v1.md, v2.md if revised)
└── assets/
    ├── <slug>-image-prompts.md
    └── images/               (Generated visuals/infographics)
```

`<slug>` = kebab-case short version of the topic title (e.g., `core-web-vitals-seo-guide`).

---

## `<slug>.md` — Exact Structure

```markdown
<post_meta>
Title: [Final chosen H1, plain text]
URL Slug: [lowercase-hyphenated-slug]
Excerpt: [≤400 characters, standalone summary, not the meta description]
Primary Category: [category]
Subcategory: [subcategory]
Tags: [comma, separated, tags]
Estimated Reading Time: [X min read]
Author Name: [Pulled from active brand.md or author profile]
Author Role: [Author job title]
Author Socials: [URLs from brand.md]
</post_meta>

<title_options>
[3 H1 candidates, each with a one-line rationale, noting which one was used]
</title_options>

<seo>
SEO Meta Title: [≤60 chars, keyword-forward]
Canonical SEO Slug: [same as URL slug unless a canonical override is needed]
SEO Meta Description: [≤155 characters, primary keyword in first 60 chars, implies specific outcome]
</seo>

<blog_post>
"Summarize this blog post with: ChatGPT | Perplexity | Claude | Grok"

[Complete article body per writing/engine.md, with image placeholders and figure numbers at supporting points]
</blog_post>

<faqs>
[5-10 Q&A pairs, question text matching schema.json's FAQPage entries exactly]
</faqs>
```

**Rule:** No inline `<schema>` tags inside the markdown file. Keeping them separated ensures the markdown is ready for direct publishing/CMS import and the schema is independently validatable.

---

## `<slug>.schema.json` — Separate JSON-LD File

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "BlogPosting",
      "headline": "[Final H1]",
      "description": "[Meta description]",
      "mainEntityOfPage": "[Canonical URL]"
    },
    {
      "@type": "FAQPage",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "[Question text matching <faqs>]",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "[Answer text matching <faqs>]"
          }
        }
      ]
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Home", "item": "/" },
        { "@type": "ListItem", "position": 2, "name": "[Primary Category]", "item": "/category" },
        { "@type": "ListItem", "position": 3, "name": "[Title]" }
      ]
    }
  ]
}
```

---

## Revision History

Before updating `<slug>.md` with a revision, copy the existing file into `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/blogs/versions/v1.md`, `v2.md`, etc. The live `<slug>.md` is always the latest version.
