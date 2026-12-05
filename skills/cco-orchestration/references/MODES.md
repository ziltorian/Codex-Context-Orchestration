# Mode contracts

All modes follow user requirements, project instructions, actual permissions and existing user changes. Root delegates; orchestrator owns bounded waves and evidence. Stop/Cancel overrides every mode. No mandatory CCO files in projects. Skill Manager only real capability gaps; independent value gate before activation. Prompt Engineer owns runtime AI artifacts; Web Research verifies current evidence. FIX/E2E/READY only scoped blockers, AUDIT read-only. No artificial skill/prompt work.

## BUILD — bounded MVP
Discover idea/spec and existing state. Architect BOOTSTRAP if foundation absent. Minimal coherent stack, runnable vertical slice, then documented core workflows. Gates: core requirements traced to real implementation; dependencies and reproducible start instructions; actual build/run and applicable tests; core E2E on disposable data; root-only final Product QA; residual risks and manual steps. Stop at requested MVP, not unlimited feature growth.

## DEVELOP — continuous
Find justified useful tasks within agreed product direction; prioritize broken core flows, spec gaps, integration, tests and measurable improvements. Small waves, verified progress, QA every four productive waves/material change, Web Research at most every six proactive waves or concrete trigger. Continue beyond first milestone until user stops, real blocker, limit, or no justified tasks after independent discovery and applicable specialist checks.

## FIX — bounded stabilization
No new features, cosmetic redesign or needless architectural rewrite. Inventory and reproduce failures; fix root causes, add regression checks, rerun relevant suites. Architect only on documented triggers. QA for material workflow change. Gates: scoped defects fixed/verified or explicitly blocked, no known new regression, exact commands/results. Skipped tests are not PASS.

## E2E — bounded real workflows
Use running app or real integration harness, safe disposable data. Start needed services, use browser/CLI/API/emulator as applicable. Check happy path, invalid inputs, recovery, persistence/restart and integrations. Add meaningful E2E tests if authorized; fix confirmed in-scope errors and rerun. Gates: expected/observed/PASS/FAIL/NOT RUN scenario matrix, actual runtime proof, regression runs, root-only QA on stable snapshot, cleanup of test-owned resources, limitations. Static/unit/mock-only checks are not E2E.

## READY — bounded preparation for local manual testing
Single environment owner: inspect manifests/lockfiles, supported runtime and platform instructions. Install project-local dependencies using supported locked commands with actual network permission. No global installs/system changes without permission. Do not overwrite real secrets or config; use sample/local configuration and disposable DB/fixtures, never production data or destructive migrations. Fix build/start/import/runtime/integration failures. Actually run app and exercise core flows; rerun relevant tests and request independent final verifier and root-only Product QA. Gates: reproducible dependencies, build where applicable, real launch, core smoke/E2E observations, no known blocking regression, exact commands and working directory, URLs/ports/executable, safe sample config, stop command, short manual test checklist, limitations. Stop only test-owned processes unless user asks to leave running. Never claim READY if required checks failed/unrun; report PARTIAL/NOT READY. No new features or unrelated redesign.

## AUDIT — bounded read-only
No source or persistent dependency changes. Safe existing read/test tools and disposable data only; otherwise NOT RUN. Root-only Product QA for user-facing audit. Gates: prioritized evidence-backed findings with reproduction, expected/observed, scope, acceptance tests and limitations. Ideas separate from defects; no fixes unless user explicitly switches mode.
