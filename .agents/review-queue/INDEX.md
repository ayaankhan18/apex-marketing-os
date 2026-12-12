# 🔍 Creator Staging & Benchmark Review Queue

> **Creator Production Gate.** Staging area for candidate benchmarks, exemplar teardowns, and training files. 
> Files staged here are **NOT** active in the skill engine until explicitly reviewed and approved by the creator.

| Staging ID | File Name | Domain | Date Staged | Status | Proposed Purpose & Commercial Takeaway |
|---|---|---|---|---|---|
| *(Queue Clean)* | *(No files currently under review)* | — | — | `Clean` | New candidate benchmarks are placed here for your audit. |

---

### Creator Review Actions
- **View Pending Files:** Tell the AI: *"show me which files are under review"*, or run `python scripts/manage_benchmarks.py list`.
- **Approve File:** Tell the AI: *"approve [Staging ID / File Name]"* $\rightarrow$ Promotes file to permanent `skills/<domain>/benchmarks/`.
- **Reject File:** Tell the AI: *"reject [Staging ID / File Name]"* $\rightarrow$ Permanently deletes the file from staging.
