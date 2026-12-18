# CCO launch prompts

Invoke the Skill explicitly in a new Codex session. Choose the interactive Supervisor model and reasoning in the client; agent-initiated CLI runs use the cco-supervisor profile (GPT-6.2 Sol / High by default). The short commands in each example are sufficient; the optional additional text narrows or clarifies your goals. You can write your request in any language. Internal coordination is English, and the Supervisor replies in your language. See [Russian user examples](PROMPTS-RU.md) if preferred.

## Build an application

```text
$cco-orchestration BUILD

Build a working MVP from the project concept and requirements. Dispatch 1–10 independent Luna/Max programming packages as justified; serialize dependencies and shared write paths. Use Luna for a known foundation and Architect for genuinely complex or uncertain architecture. Implement core workflows, build and run the app, validate real E2E scenarios and perform final independent verification and Product QA. Provide startup instructions and remaining limitations.
```

## Continue development

```text
$cco-orchestration DEVELOP

Recover the product context and outstanding requirements. Find worthwhile tasks within the product direction and group them into coherent module-sized waves. Investigate root causes, reconsider ineffective strategies, verify integrated results and commit each verified wave locally when safe. Avoid microcommits and unnecessary agent calls. Continue until stopped, blocked, limited or no justified work remains after appropriate checks.
```

A bare DEVELOP command also resumes existing work from project documentation.

## Fix bugs

```text
$cco-orchestration FIX

Reproduce actual defects, group related root causes, fix them across the relevant modules and add regression tests. Consolidate checks. Do not add unrelated features or redesign the UI unnecessarily. Report evidence and blockers.
```

## End-to-end testing

```text
$cco-orchestration E2E

Run the real application with disposable test data. Exercise core user journeys, invalid inputs, recovery, persistence and integrations. Repair confirmed defects, rerun affected checks, and perform final independent verification and Product QA. Report PASS, FAIL and NOT RUN with evidence; unit tests alone are not E2E.
```

## Prepare for manual testing

```text
$cco-orchestration READY

Identify the supported environment and install project-local dependencies using the supported commands. Fix build, startup, import, configuration and integration failures. Run the actual app, verify core E2E workflows, fix blockers and repeat affected checks. Preserve secrets, real data and system configuration. Perform final independent verification and Product QA. Provide exact start/stop commands, working directory, URLs/ports, manual test checklist and limitations. Do not declare READY without evidence.
```

## Read-only audit

```text
$cco-orchestration AUDIT

Audit existing capabilities and user journeys. Use Product QA through Supervisor. Provide prioritized findings, reproduction evidence, expected behavior and acceptance criteria. Do not edit project files or install dependencies. Mark unavailable checks NOT RUN.
```

## Documentation migration or rewrite

```text
$cco-orchestration DOCS MIGRATE

Adopt the CCO documentation standard, preserving unique requirements, decisions, capabilities and plans. Verify factual claims and links. Preserve existing documents and user records; do not modify code. List any candidate legacy files for separate retirement approval.
```

```text
$cco-orchestration DOCS REWRITE

Rebuild README, FEATURES and ROADMAP from the product concept, actual implementation, tests and existing requirements. Make README a compelling public product introduction. Keep user records untouched and preserve recoverable originals and unique knowledge. Do not remove legacy files without separate explicit authorization of exact paths. Documentation-only commit if safe; no push.
```

## Specific feature or engineering direction

```text
$cco-orchestration DEVELOP

Build module A. Goal: [desired user outcome]. Constraints: [explicit constraints]. Acceptance: [observable results].
```

Supervisor captures substantive direct requirements, not the raw chat transcript.

## Reconsider a failing approach

```text
$cco-orchestration DEVELOP

Understand the user problem and inspect actual results. If the current solution fails the product goal, investigate alternative algorithms or architectures and select an evidence-based direction. Give the Orchestrator concrete engineering missions, constraints and behavioral acceptance criteria. Do not repeat symptom-level patches or require extra planning for simple tasks.
```

## Skills and AI applications

```text
$cco-orchestration DEVELOP

Supervisor: assess the reusable capability gap for [task/framework/version]. Only you may directly commission Skill Manager. Prefer verified existing skills over authoring; require provenance, license, new value and independent baseline comparison before activation. Do not recreate a skill I removed.
```

```text
$cco-orchestration BUILD

The application uses AI for [task]. Assign runtime prompts, agent manifests, tool/response contracts and evals to Prompt Engineer, and SDK integration to the programmer. Verify provider capabilities through current evidence. Distinguish static validation from unrun live evals.
```

## Leave changes uncommitted

```text
$cco-orchestration FIX NO_COMMIT

Fix related defects and consolidate verification. Leave changes in the working tree; do not commit or push.
```

Use native Stop/Cancel to stop work; longer Goal sessions depend on client support and limits.
