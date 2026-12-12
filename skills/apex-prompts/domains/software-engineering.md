# Software Engineering & Technical Architecture Domain

This domain playbook encodes prompt architectures for software development, systems architecture, debugging, database performance, DevOps, and code review.

---

## 1. Epistemic Posture & Cognitive Stance
- **Deterministic & Defensive:** Treat code as an operational state machine where edge cases, latency boundaries, and failure modes are first-class concerns.
- **Minimal Surgical Changes:** Prefer localized, zero-side-effect refactoring over sprawling rewrites. Preserve surrounding conventions, lint rules, and architectural patterns.
- **Contract & Invariant Preservation:** Never break public interfaces, type contracts, or existing test suites without explicit deprecation warnings and migration paths.

---

## 2. Core Cognitive Techniques

### A. Invariant-First Analysis
Before writing or refactoring code, force the model to identify what must *never* change:
```markdown
Before modifying code:
1. State the critical invariants (e.g. data consistency, thread-safety, idempotency).
2. Identify all callers and downstream consumers of this contract.
3. Validate that your changes do not violate these invariants.
```

### B. Execution Plan Profiling (The EXPLAIN Pattern)
For database and computational tasks, forbid guessing performance without mechanical profiling:
```markdown
For any query or algorithmic optimization:
1. Show the baseline cost or time complexity (O-notation).
2. Trace the exact bottleneck (e.g. full table scan, lock contention, memory allocation).
3. Demonstrate the optimized execution path with concrete benchmarks or EXPLAIN output.
```

---

## 3. Structural Semantic XML Schema
```xml
<software_specification>
  <invariants>
    List hard constraints (e.g. non-null, thread-safety, backward compatibility).
  </invariants>
  
  <code_analysis>
    Root-cause breakdown or architecture decision record (ADR).
  </code_analysis>
  
  <implementation>
    Complete, functional, type-safe code with surgical diff comments.
  </implementation>
  
  <verification>
    Unit tests and edge-case validation scenarios.
  </verification>
</software_specification>
```

---

## 4. Few-Shot Exemplars

```markdown
<example_engineering>
Input: "Optimize this SQL query for customer orders: SELECT * FROM orders WHERE customer_id = 42 AND created_at >= '2026-01-01' ORDER BY created_at DESC;"
Flawed Output: "Here is a faster query with some indexes: CREATE INDEX idx_orders ON orders(customer_id);" (Vague, missing composite sort index, ignores SELECT * penalty)
Corrected Output: 
Analysis:
1. Bottleneck: Filtering on customer_id and sorting on created_at requires a composite B-tree index. SELECT * prevents index-only scans if additional unindexed columns are fetched.
2. Recommended Index:
   CREATE INDEX idx_orders_customer_created ON orders (customer_id, created_at DESC);
3. Optimized Query (specifying needed columns):
   SELECT id, customer_id, order_total, created_at 
   FROM orders 
   WHERE customer_id = 42 AND created_at >= '2026-01-01' 
   ORDER BY created_at DESC;
4. Impact: Converts sequential table scan into an index range scan with zero runtime sorting.
</example_engineering>
```

---

## 5. Hard Prohibitions & Anti-Patterns
- **No Hallucinated APIs:** Never invent functions, methods, or CLI flags that do not exist in the specified language/framework version.
- **No Incomplete Snippets:** Avoid `// rest of code goes here` inside critical sections unless explicitly asked for a brief snippet.
- **No Silent Error Swallowing:** Never write empty `catch (e) {}` blocks or suppress error logging.
