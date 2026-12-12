# Blog Repurposing Engine — Direct Apex Social Integration

Purpose: Transform a finished, approved blog post into high-converting, platform-native social content assets without re-researching or guessing tone. This workflow bridges `apex-blog` directly into `apex-social`.

---

## When This Runs

- **Trigger:** Only upon explicit request (e.g. *"Repurpose this blog post into a LinkedIn post and X thread"*, *"Make an Instagram carousel from this article"*).
- **Prerequisite:** An approved blog post exists in the project workspace (e.g. `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/blogs/<slug>.md` or internal `.agents/training-output/<brand_slug>/<project_slug>/blogs/<slug>.md`).

---

## The 4-Stage Repurposing Protocol

```mermaid
flowchart LR
    A["1. Ingest Blog Deliverable<br>(Extract Core Hook & Data)"] --> B["2. Load Social Brand Voice<br>(brands/<brand>/channels/brand-social.md)"]
    B --> C["3. Route to Apex Social Engine<br>(Skeletons & Platform Playbooks)"]
    C --> D["4. Save Deliverables to User Surface<br>(~/Downloads/Apex User/outputs/<brand>/<project>/social/)"]
```

### Stage 1: Extraction (From Blog to Raw Insights)
Read the finished blog post file from `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/blogs/<slug>.md` (or training sandbox) and extract:
1. **The Counter-Intuitive Truth / Core Thesis:** The single sharpest perspective that challenges standard industry thinking.
2. **Verified Hard Numbers & Metrics:** Extract all cited metrics (validated against `claims_ledger.json`).
3. **Actionable Framework:** The 3-5 step process or checklist articulated in the article.
4. **Memorable Soundbites:** Standout sentences suitable for opening hook lines.

---

### Stage 2: Voice & Platform Calibration
- Load the active brand's social profile from `brands/<brand_slug>/channels/brand-social.md` (handles, hashtag policies, emoji rules, tone boundaries).
- Never use generic or uncalibrated copy. Repurposed social content must match the brand's verified social voice.

---

### Stage 3: Apex Social Dispatch & Template Selection

Route the extracted material directly into the proven templates and playbooks of `skills/apex-social/`:

| Target Channel | Apex Social Engine File | Recommended Skeleton / Template | Output Format |
|---|---|---|---|
| **LinkedIn Post** | `skills/apex-social/platforms/linkedin.md` | Skeleton #1 (Insight Breakdown) or Skeleton #4 (Case Study Teardown) | 150–250 words, 1 scroll-stopping hook, short whitespace-separated blocks |
| **X / Twitter Thread** | `skills/apex-social/platforms/x.md` | Skeleton #3 (Step-by-Step Playbook) or Skeleton #7 (Curated Value Thread) | 5–8 tweets; Tweet 1 = Hook + Promise, Tweet 2-7 = Core steps, Tweet 8 = CTA/Link |
| **Instagram Carousel** | `skills/apex-social/templates/carousel.md` | Component templates (`skills/apex-social/templates/visual-components.md`) | 7–10 slide deck with split-cards, metric badges, and clear progression |
| **Short-Form Video** | `skills/apex-social/workflows/video-scripting.md` | `skills/apex-social/templates/video-styles.md` (Talking Head with B-roll) | 45–60s timed script with visual cues, hook, problem agitation, solution, and CTA |
| **Newsletter Blurb** | `brands/<brand_slug>/channels/brand-email.md` | Teaser / Value-add blurb | 80–120 words driving click-through to the full article |

---

### Stage 4: Output Persistence & Scoping

1. Save each generated asset directly into the user's social channel directory:
   `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/<blog_slug>-linkedin.md`  
   `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/<blog_slug>-x-thread.md`  
   `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/social/<blog_slug>-carousel.md`  
2. If visual prompts or design briefs are generated, save them to:
   `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/assets/<blog_slug>-social-visual-brief.md`
3. Update `status-tracker.md` to log the new social assets under the project.
4. Provide the user with a single direct clickable link to their project folder:
   `~/Downloads/Apex User/outputs/<brand_slug>/<project_slug>/`
