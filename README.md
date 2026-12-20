# Codex Context Orchestration

**A product-minded engineering team for OpenAI Codex.**

Codex Context Orchestration (CCO) turns a single coding session into a coordinated software development workflow. The Supervisor understands the product, investigates the hard problems and decides what should be built. The Orchestrator and specialized agents deliver coherent changes, validate the result and keep development moving.

Install CCO once in your user environment, then invoke it in any local project. Your application remains independent of the orchestration framework.

## Why CCO?

Long-running AI development often runs into the same problems: agents follow instructions literally instead of understanding the goal, repeatedly fix symptoms, lose context between sessions, spend too much time coordinating tiny changes, or report success without testing real behavior.

CCO addresses these problems through a deliberate division of responsibility:

| Problem | CCO approach |
| --- | --- |
| The agent solves the wrong problem | A product-aware Supervisor investigates evidence and chooses the engineering direction. |
| Too much coordination, too little code | Related changes are delivered in module-sized waves rather than individual microtasks. |
| Expensive reasoning used for routine work | Stronger models handle strategy, coordination and integration; Luna programmers execute independent packages in parallel. |
| Passing tests without a useful product | Behavioral acceptance, risk-based verification and periodic end-user QA. |
| Lost requirements after a new chat | A compact project roadmap and durable user requirements. |
| Unfamiliar capabilities or tooling gaps | Discover relevant skills, tools and practitioner methods, then verify a small real example before selecting a workflow. |
| Agents undo concurrent user changes | Unknown changes and deletions are protected, never automatically restored. |
| Multilingual coordination overhead | English internally; the Supervisor communicates in your language. |

## How it works

```mermaid
flowchart TD
    U["User and product context"] <--> S["Supervisor · user-selected / CLI Sol High"]
    S --> O["Orchestrator · GPT-6.2 Sol / High"]
    S --> QA["Product QA"]
    S --> SM["Skill Manager"]
    S --> WR["Web Research"]
    O --> WR
    O --> A["Architect"]
    O --> PE["Prompt Engineer"]
    O --> W["1–10 parallel Luna / High programmers"]
    W --> O
    A --> O
    PE --> O
    O --> S
```

The **Supervisor** is the primary Codex conversation. It reads the project concept and requirements, can directly inspect relevant code and external evidence, challenges weak assumptions and provides a concrete engineering mission. It does not implement product code or commit changes.

The **Orchestrator** translates that mission into broad work packages, implements small low-risk fixes itself, selects only enough ready independent programmers to justify parallel work, assigns exclusive write scopes, integrates results and owns verification and local Git operations.

The **15 custom agents** include the Orchestrator, nine economical engineering/support roles, four Terra specialists and one Sol Architect. Specialists are invoked when their expertise adds value, not as mandatory workflow stages.

| Roles | Recommended model / reasoning |
| --- | --- |
| Supervisor (primary interactive session) | User-selected model and reasoning |
| Supervisor (agent-initiated CLI) | GPT-6.2 Sol / High by default |
| Orchestrator | GPT-6.2 Sol / High |
| Implementer, Debugger, Optimizer, Test Writer (programming) | GPT-6 Luna / High |
| Discovery, Verifier, Reviewer, Docs, Researcher | GPT-6 Luna / High |
| Product QA, Web Research, Skill Manager, Prompt Engineer | GPT-6.1 Terra / Medium |
| Architect | GPT-6.2 Sol / High |

These are the distributed role configurations, subject to model availability in your Codex client. The root model is selected in the client or explicitly defaulted for CCO CLI runs, not forced globally.

### Adaptive parallel implementation

The Orchestrator can spawn multiple instances of the same programming role; ten different role definitions are not required. Start with one to three programmers by default. Expand toward ten only when packages are genuinely independent, substantial enough to benefit from parallel work, and the expected wall-time gain justifies their additional model and tool usage. Shared interfaces are agreed before dependent work; shared files and environment changes are serialized. Freed slots can be reused for ready work; one consolidated verification and integration pass follows the wave.

The recommended session-wide limit is a **ceiling of 12 open spawned threads**, not a target: one Orchestrator, up to ten programmers, and one reserve for specialist/control work. The primary Supervisor is excluded. Idle open threads also count, and real client/account limits may be lower. Codex subagents perform their own model and tool work and consume additional tokens; queue excess work rather than opening agents merely because slots exist. Neither ten-way speedup nor simultaneous capacity is guaranteed.

## Engineering principles

- **Outcome before activity.** Understand what the user needs, inspect real behavior, and reconsider the algorithm or architecture when the current approach repeatedly fails.
- **Batch delivery.** Discover related work once, deliver a coherent module or a group of tasks, consolidate verification, and create one local commit per verified wave when authorized. No mandatory approval or review for every patch.
- **Minimal complete solutions.** Reuse existing code, platform capabilities and dependencies before introducing new complexity. Simplicity must not remove necessary functionality, security or regression coverage.
- **Evidence over confidence.** Passing tests are useful only when they establish the required behavior. High-risk changes and final readiness gates retain independent verification. Unrun checks are not passes.
- **Selective expertise and capability discovery.** Use specialists only when they add value. When a material task area is unfamiliar, previously untried in the project or quality-critical, inspect relevant user skills, installed tools and current ecosystem methods before committing to an approach. Treat the installed inventory as a starting point, not the limit. Compare evidence and smoke-test the selected capability; skip research and installation for routine covered work. Only the Supervisor can commission Skill Manager; only the manager may create or install development skills.
- **Codebase maps.** When a large or cross-module project already has a Graphify map, use scoped graph queries to find relevant symbols and relationships before broad source reads. Verify important conclusions in source and tests. The map is a navigation index, not the source of truth; Obsidian export is an optional human view.
- **Context continuity.** Recover product intent, requirements and pending work from compact documentation rather than repeating the entire investigation.
- **English-first collaboration.** Internal missions, planning, agent messages and reports use concise English. Speak to the Supervisor in your own language. Existing project documents, UI strings and runtime prompts retain their required language. Token savings are model-dependent and not yet measured for CCO.

## Quick start

Requirements: a current local Codex client with custom agents and Skills, access to the configured models, and project permissions appropriate to the task. Native nested delegation and messaging depend on the installed client.

Clone this repository:

```sh
git clone https://github.com/ziltorian/Codex-Context-Orchestration.git
cd Codex-Context-Orchestration
```

Copy these directories into your user environment, preserving unrelated files:

| Source | Destination |
| --- | --- |
| `codex-home/agents/` (contents) | `~/.codex/agents/` |
| `skills/cco-orchestration/` (whole folder) | `~/.agents/skills/cco-orchestration/` |
| `codex-home/cco-supervisor.config.toml` | `~/.codex/cco-supervisor.config.toml` (CLI profile) |

On Windows, `~` is normally `%USERPROFILE%`. If `CODEX_HOME` is configured, use that directory for the profile and its `agents` subdirectory for roles. WSL and cloud environments may require their own installation.

To enable the recommended parallel capacity in interactive sessions, merge supported settings from [config-optional.toml](config-optional.toml) into your existing Codex config; replace an old limit or legacy `agents.max_threads` alias rather than keeping conflicting keys. The CLI profile already contains the recommended capacity. Add the optional [global AGENTS block](AGENTS-append.md) if useful. Never overwrite your entire configuration. On upgrades, replace the CCO role files and Skill folder, install/update the CLI profile, update any previously installed CCO block rather than duplicating it, and remove the obsolete `cco_innovation.toml` from pre-v5 installations only. Preserve other agents and skills.

Open a new Codex session in your application repository, select your preferred Supervisor model and reasoning (Sol / High is a suitable starting point), then explicitly invoke the Skill:

```text
$cco-orchestration DEVELOP
```

You can give additional goals and constraints in any language. CCO does not activate for ordinary coding requests.

### Agent-initiated CLI runs

From the target repository, launch CCO using the installed profile:

```sh
codex exec --profile cco-supervisor '$cco-orchestration DEVELOP'
```

This defaults to GPT-6.2 Sol / High and the 12-thread budget without changing the user's ordinary Codex defaults. When trusted project settings may override profile defaults, use explicit CLI flags (subject to administrator policy):

```sh
codex exec --profile cco-supervisor --model gpt-6.2-sol -c 'model_reasoning_effort="high"' -c agents.max_concurrent_threads_per_session=12 '$cco-orchestration DEVELOP'
```

Use the appropriate mode and mission; retain normal permission and approval boundaries. A bare `codex exec` without the CCO profile or explicit model/effort flags retains ordinary client defaults.

## Choose a mode

| Command | Purpose |
| --- | --- |
| `$cco-orchestration BUILD` | Build a working MVP from an idea or specification. |
| `$cco-orchestration DEVELOP` | Continue product development across substantial waves. |
| `$cco-orchestration FIX` | Reproduce and resolve existing defects in batches. |
| `$cco-orchestration E2E` | Run real end-to-end workflows and repair failures. |
| `$cco-orchestration READY` | Install project dependencies, debug startup and prepare for manual testing. |
| `$cco-orchestration AUDIT` | Inspect and report without modifying project files. |
| `$cco-orchestration DOCS MIGRATE` | Explicitly adopt the documentation standard while preserving legacy material. |
| `$cco-orchestration DOCS REWRITE` | Explicitly rebuild canonical documentation from evidence. |

Append `NO_COMMIT` to a write mode if you want changes left uncommitted. Use native Goal functionality for longer sessions where supported. Stop or cancel through Codex at any time. DEVELOP continues while useful authorized work remains, subject to real blockers, session and usage limits; it is not an unlimited background service.

See [English launch prompts](PROMPTS.md) or the [optional Russian user guide](PROMPTS-RU.md).

## Project memory, not another documentation framework

CCO uses a small set of product documents:

| File | Purpose and ownership |
| --- | --- |
| `README.md` | Public product concept, benefits and available features. |
| `docs/FEATURES.md` | Current capabilities, evidence and optional recent milestones. |
| `docs/ROADMAP.md` | Pending work and a compact recovery checkpoint; Orchestrator-owned. |
| `docs/USER_REQUESTS.md` | Your free-form feedback, including edits during development. Agents preserve the original text; only the Orchestrator may safely append verified completion markers. |
| `docs/USER_REQUIREMENTS.md` | Concise requirements extracted from direct chat requests; Supervisor-owned, read-only to subagents. |

Starting a new DEVELOP session recovers the existing product context. The Orchestrator checks feedback at wave boundaries, including changes not visible in Git diff. Existing documentation remains intact unless you explicitly request migration; retiring legacy files requires separate precise authorization and recoverability.

## Safety and scope

CCO does not install global hooks, modify permissions, automatically push commits or deploy your application. The Orchestrator commits only attributable verified work, when allowed. User staging, edits, commits and unexpected deletions are protected. Missing files or removed skills are not silently regenerated. AUDIT is read-only. Project instructions, explicit user constraints, sandbox rules and approval boundaries remain in force.

These safeguards are behavioral instructions, not technical access controls or atomic filesystem locks. They cannot guarantee concurrent-edit safety or model compliance. The distribution includes a read-only static validator; live integration and performance measurements in authenticated Codex remain outstanding.

```sh
python tools/validate.py
```

Requires Python 3.11 or newer; no third-party packages.

## Documentation

- [Launch prompts](PROMPTS.md) and [validation scenarios](VALIDATION.md)
- [Supervisor](skills/cco-orchestration/references/SUPERVISOR.md), [workflow protocol](skills/cco-orchestration/references/PROTOCOL.md), [modes](skills/cco-orchestration/references/MODES.md), [specialist routing](skills/cco-orchestration/references/SPECIALISTS.md)
- [Language policy](skills/cco-orchestration/references/LANGUAGE.md), [documentation standard](skills/cco-orchestration/references/DOCUMENTATION.md), [migration](skills/cco-orchestration/references/MIGRATION.md), [concurrent-change protection](skills/cco-orchestration/references/CONCURRENT-CHANGES.md), [codebase maps](skills/cco-orchestration/references/CODE-MAP.md)
- [Skill lifecycle](skills/cco-orchestration/references/SKILL-LIFECYCLE.md), [prompt engineering](skills/cco-orchestration/references/PROMPT-ENGINEERING.md), [research workflow](skills/cco-orchestration/references/WEB-RESEARCH.md), [external sources](skills/cco-orchestration/references/SOURCE-CATALOG.md)
- [Codex compatibility](CODEX-COMPATIBILITY.md)

## A short history

CCO began as a multi-level agent hierarchy inspired by professional software teams. It moved to global Skills, then introduced specialized research and QA, larger delivery waves, durable product context and explicit protection of user changes. Later revisions gave the Supervisor more engineering autonomy and adopted English as the internal working language. The latest revision improves capability discovery, progressive codebase navigation and usage-aware parallelism, with Luna programmers at High reasoning. The guiding lesson is simple: effective orchestration should improve the product, not maximize the number of agents or procedures.

For the detailed release history, see [CHANGELOG.md](CHANGELOG.md).
