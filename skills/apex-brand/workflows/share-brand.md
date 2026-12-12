# Workflow: Brand Sharing, Team Packaging & Collaboration (`share-brand.md`)

This workflow defines the SOP for packaging, exporting, and importing brand containers so teams, agency partners, and colleagues can seamlessly collaborate using the same brand truths, voice rules, and claims.

---

## 🏛️ Sovereign Collaboration Surface: `shared-brands/`

All shareable packages live exclusively on the user surface in:
```
~/Downloads/Apex User/shared-brands/
├── <brand_slug>/                 <- Full Brand Package (Complete multi-channel suite)
│   ├── brand.md                  <- Core identity, voice, ICP & constraints
│   ├── strategy.md               <- Commercial objectives & messaging pillars
│   ├── claims_ledger.json        <- Verified statistical metrics ($X%, $Y)
│   ├── settings.json             <- Model choices & execution parameters
│   ├── channels/                 <- Channel-specific overlays (social, blog, ads, email)
│   └── HOW_TO_USE_THIS_BRAND.md <- 1-step installation guide for your colleague
└── <brand_slug>-brand.md         <- Standalone 1-file version (for quick lightweight sharing)
```

---

## 📤 SOP 1: Exporting a Brand for a Colleague

### Step 1: Detect Natural Language Intent or Command
Triggered by:
- Direct Command: `/brand:share <slug>`, `/brand:export <slug>`, or `/brand:export-all`
- Natural Language:
  - *"Export my brand file to share with my teammate"*
  - *"How can I give this brand setup to my colleague?"*
  - *"Package my brand so someone else can use it"*

### Step 2: Execute Deterministic Packaging
Run the export engine:
```bash
# Export active brand
python scripts/manage_brand.py --export

# Export a specific brand
python scripts/manage_brand.py --export <brand_slug>

# Export all registered brands at once
python scripts/manage_brand.py --export-all
```

### Step 3: Present Shareable Deliverable to User
Deliver clickable markdown links to the user in chat:
1. **Full Brand Package Folder**: `~/Downloads/Apex User/shared-brands/<brand_slug>`
2. **Standalone Brand File**: `~/Downloads/Apex User/shared-brands/<brand_slug>-brand.md`
3. **Colleague Instructions**: Tell the user they can zip the folder or send the markdown file via Slack, Teams, Email, or Google Drive.

---

## 📥 SOP 2: Importing a Brand from a Colleague

### Step 1: Place Package in `shared-brands/`
When a colleague sends a brand folder (e.g. `nike` or `acme`) or a standalone `brand.md`:
- Place it directly into: `~/Downloads/Apex User/shared-brands/<brand_slug>`
- Or keep it anywhere on your local computer.

### Step 2: Execute Deterministic Import
Run the import engine:
```bash
# Import from shared-brands/ by slug
python scripts/manage_brand.py --import <brand_slug>

# Or import from any local folder path
python scripts/manage_brand.py --import "C:/path/to/brand_folder"

# Or import a standalone brand.md
python scripts/manage_brand.py --import "C:/path/to/client-brand.md"
```

### Step 3: Automated Scaffolding & Verification
The import engine automatically:
1. Validates that `brand.md` is well-formed.
2. Installs the brand container into `brands/<brand_slug>/`.
3. Auto-scaffolds external user shelves in `~/Downloads/Apex User/reference/<brand_slug>` and `outputs/<brand_slug>`.
4. Runs `sync_user_workspace()` to refresh `~/Downloads/Apex User/index.md`.
5. Prompts the user to switch to the imported brand using:
   ```bash
   python scripts/manage_brand.py --switch <brand_slug>
   ```

---

## 🔒 Security & Privacy Guardrails
1. **Never export raw memory logs with private user corrections** unless explicitly asked (`feedback_log.jsonl` remains local by default to protect proprietary feedback loops).
2. **Deterministic Schemas**: All imported files are validated against Apex Marketing OS schemas before activation.
