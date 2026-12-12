# Tool Requirements & Fallback Chains: Apex Strategy

---

## 1. Presentation Generation Chain

```
               [ User Asks for Strategy Deck ]
                              │
             User Explicitly Asked for PowerPoint?
                              │
               ┌──────────────┴──────────────┐
               ▼ YES                         ▼ NO
      [ PPTX Generator ]             Is Google Slides
      python-pptx local              Plugin Signed In?
      master template layout                 │
                               ┌─────────────┴─────────────┐
                               ▼ YES                       ▼ NO
                       [ gslides Plugin ]          [ PPTX Fallback ]
                       Creates live deck URL       Generates local .pptx
                       using Google Slides API     via scripts/generate_strategy_pptx.py
```

### Protocol:
1. **Default to Google Slides:** When the user does not specify, attempt creation via the installed `gslides` plugin.
2. **Honor Explicit PPTX Preference:** If the user specifies PowerPoint or `.pptx`, bypass Google Slides and execute `scripts/generate_strategy_pptx.py`.
3. **Always Output Markdown Source:** Regardless of slide format, always persist `presentation-deck.md` with slide-bounded cards (`<!-- slide -->`) under `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/strategy/`.

---

## 2. Market Research & Data Enrichment Chain
* **Tier 1:** Local Brand Strategy Cache (`.agents/training-references/.cache/strategy/<brand_slug>/`).
* **Tier 2:** Universal Ingestion Engine (`scripts/ingest_reference.py --url <URL> --channel strategy`).
* **Tier 3:** Live Web Search (`search_web`) with mandatory "So What?" filtering on all extracted numbers.
