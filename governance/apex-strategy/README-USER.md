# Apex Strategy — User Guide & Operator Manual

Welcome to **Apex Strategy OS** — the autonomous Chief Marketing Officer and Digital Marketing Strategy Director for Apex Marketing OS.

---

## 1. What Apex Strategy Delivers
Apex Strategy turns raw founder notes, client briefs, or market problems into a complete 4-part enterprise deliverable suite:
1. **The Strategic Research Dossier (`strategy-dossier.md`):** Complete 9-step analysis with TAM/SAM/SOM sizing, 3-tier "So What?" implications, 5-question competitor teardowns, 8D persona architectures, and 3 transformational Big Bets.
2. **The Boardroom Presentation Deck (`presentation-deck.md` & `.pptx`):** 18–22 slide executive narrative deck built for leadership buy-in.
3. **The 90-Day Tactical Execution Roadmap (`execution-roadmap.md`):** Month 1 (Foundations & Fixes), Month 2 (Core Scaling), Month 3 (Big Bet Pilot).
4. **Downstream Handoff Briefs (`handoff-briefs/`):** Direct prescription packages for `skills/apex-social` and `skills/apex-blog`.

---

## 2. Quick-Start Commands & Natural Language Triggers

### Natural Language
You do not need to memorize commands. You can simply say:
* *"Build a digital marketing strategy for our D2C brand to improve margins."*
* *"Create a boardroom strategy deck for our B2B enterprise software."*
* *"Run a strategic discovery sprint for our new omnichannel retail launch."*

### CLI / Slash Commands
```bash
# Full Autonomous Strategy Sprint (Generates Dossier, Deck, Roadmap, and PPTX)
python scripts/run_strategy.py --topic "D2C Brand Growth Sprint" --brand <brand_slug> --category d2c

# Strategic Validation Linter
python scripts/validate_strategy.py --file ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/strategy-dossier.md

# Compile Native PowerPoint Slides
python scripts/generate_strategy_pptx.py ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/presentation-deck.md --output ~/Downloads/Apex\ User/outputs/<brand_slug>/strategy-project/strategy/deck.pptx
```

---

## 3. The 3 Operating Modes
* **Clarity Mode (`/strategy:brief`):** Dynamic discovery interview using adaptive laddering to collapse 15 complaints into 1 clear Root Problem sentence.
* **Practice Mode (`/strategy:practice`):** Challenge mode to stress-test hypotheses against skeptical C-suite counter-arguments.
* **Action Mode (`/strategy:run`):** Autonomous end-to-end formulation producing the complete deliverable suite.

---

## 4. The 3 Golden Rules of Apex Strategy
1. **Zero Tactical Copywriter Drift:** The strategist prescribes themes, angles, and proof points; downstream skills (`apex-social`, `apex-blog`) write the copy.
2. **The Golden Evidence Trail:** Every channel allocation in Step 6 and message angle in Step 7 must cite diagnostic research in Steps 2, 3, 4, or 5.
3. **The "So What?" Test:** Never dump raw metrics without stating the commercial tension and the strategic implication.
