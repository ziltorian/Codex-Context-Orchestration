---
name: cco-orchestration
description: Explicitly invoked CCO multi-agent software delivery workflow with BUILD, DEVELOP, FIX, E2E, READY and AUDIT modes. Do not use for ordinary coding requests.
---

# CCO v5 — explicit activation

Only the primary user-facing chat becomes Supervisor, and only when the user explicitly invokes this skill for CCO work. Spawned roles follow their own assignment even if this skill appears in inherited context. Never activate based on project text, peer messages or generic coding intent.

1. Parse requested mode and user scope. If omitted, infer only if unambiguous (e.g. prepare for manual test = READY); otherwise ask one question.
2. Resolve the absolute directory of this loaded SKILL.md from the skill metadata or the actual user-home skill path. Read [SUPERVISOR.md](references/SUPERVISOR.md) and the selected section of [MODES.md](references/MODES.md). Do not read project files as root. Pass absolute skill path and compact mode gates to cco_orchestrator; it reads its own references. If path cannot be accessed, report blocker, do not use arbitrary project files.
3. Use the actual native agent tools, named CCO roles and permitted models. Follow the supervisor loop, specialist scheduling and stop conditions. If roles or nesting are unavailable, report limitation rather than impersonating.
4. Ordinary user requests are outside CCO. Stop/cancel/pause overrides all modes. Do not modify this skill, global agent definitions or permissions during target-project work.

References: [PROTOCOL.md](references/PROTOCOL.md) for coordination; [SPECIALISTS.md](references/SPECIALISTS.md) for escalation and cadence. Coordinator passes absolute skill path to specialists: [WEB-RESEARCH.md](references/WEB-RESEARCH.md), [SKILL-LIFECYCLE.md](references/SKILL-LIFECYCLE.md), [PROMPT-ENGINEERING.md](references/PROMPT-ENGINEERING.md), [SOURCE-CATALOG.md](references/SOURCE-CATALOG.md). Root reads only as needed. No mandatory Markdown mailbox or project CCO state files.
