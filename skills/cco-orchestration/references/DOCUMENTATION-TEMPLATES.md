# Compact starter templates (copy only target document content)

Use the project's language (these English templates are examples, not a requirement to translate project files); placeholders are instructions, replace with actual facts, remove irrelevant sections. No invented facts, no mandatory empty boilerplate. Existing user docs are not replaced except in explicit DOCS mode.

## README.md (root)
```markdown
# [Project name]
[What the product makes possible; 2–4 sentences on the problem, audience and distinctive concept.]

## Why use it
- [Concrete user benefit and workflow.]
- [What makes the approach useful.]

## What you can do
- [Actual available capability; separate planned capabilities.]

## Getting started
[Supported prerequisites and verified install/start steps, or current development status and unverified steps clearly labeled.]

## Learn more
- [Current capabilities](docs/FEATURES.md)
- [Roadmap](docs/ROADMAP.md)
[Link to actual license, support, demo if present.]
```

## docs/FEATURES.md
```markdown
# Current capabilities
[Actual product state; relevant baseline/version if known.]

## [User-facing area]
- [AVAILABLE / PARTIAL / UNVERIFIED] [Outcome and current scope.]
- Limitations: [known restriction; actual evidence/reference when useful.]

## Recent updates (optional, newest first)
- [Actual date/version or wave ID] — [notable user-facing result; breaking change if any; existing commit link if known.]
```

## docs/ROADMAP.md
```markdown
# Roadmap and development checkpoint

## Direction
[Short outcome and constraints; link concept/spec rather than copy.]

## Next iterations
- [T-001] P1 / TODO — [desired outcome]; source: [request ID, spec or evidence]; scope: [module]; depends: [if any]; accept: [observable check].
- [T-002] P2 / BLOCKED — [outcome]; blocker: [actual reason]; next: [action].
[Real backlog only, group related tasks. Status TODO/IN_PROGRESS/BLOCKED/DEFERRED.]

## Resume checkpoint
- Last known verified baseline/wave: [actual HEAD or wave ID, not future SHA].
- Completed material work / in-flight changes: [concise evidence].
- Checks: [actual command/result; NOT RUN if applicable].
- Blockers and decisions: [current].
- Next packages: [1–3 coherent groups].
- User requests: [stable UR IDs and fingerprint/status if relevant; no copy of prose].
- Specialist cadence: [only meaningful current counters if available].
```

## docs/USER_REQUESTS.md
```markdown
# User requests

Write requests, observations and ideas here in any form and at any time.
Agents read this file; only verified completion markers may be appended by CCO's coordinator.
```
For an existing user file never add or replace the template. Only coordinator may append a single READY line per fully verified fingerprint as specified in DOCUMENTATION.md.

## docs/USER_REQUIREMENTS.md (Supervisor only)
```markdown
# Direct user requirements

- CR-001 — [concise user goal]; scope: [explicit scope]; constraints: [actual]; acceptance: [user-specified, or not specified].
- CR-002 — [changed requirement, supersedes CR-001 if explicitly changed].
```
Only root records substantive direct chat requests. Do not copy chat transcripts, agent plans or secrets. No entry for bare DEVELOP. All other roles read-only. Do not recreate externally deleted ledger.
