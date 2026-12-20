# Codex compatibility

This document records the assumptions behind CCO's distribution, based on the official documentation reviewed during development. It is not a live compatibility certification. Check your installed client and account before enabling the workflow.

## Configuration and discovery

- Custom agents use one standalone TOML per role, with name, description and developer_instructions; model and model_reasoning_effort override role defaults. User-level agents reside in ~/.codex/agents (or CODEX_HOME/agents), with project agents in .codex/agents.
- Sandbox, approval, provider and MCP access are inherited from the parent environment. Role instructions and file leases are not ACLs. The supported features.request_permissions_tool=false setting on three specialists reduces permission-request tools but does not create a sandbox.
- The optional [agents] enabled and max_concurrent_threads_per_session settings use the documented session-wide limit key, configured by CCO to allow 12 open spawned threads excluding the primary (one coordinator, ten programmers, one reserve). Idle open threads count as well; verify actual client/account capacity. Do not rely on legacy max_depth without checking the client; max_threads is a legacy alias. Native nesting, messaging and network availability vary. Use only actually exposed tools.
- The global Skill lives in ~/.agents/skills; project skills in .agents/skills. YAML name/description, references and agents/openai.yaml policy.allow_implicit_invocation=false enable explicit invocation and progressive disclosure. Skills do not grant file permissions; verify installer destination and revision.
- CCO does not ship global hooks. Command and MCP hook support, event output schemas and trust requirements vary by client; some prompt/agent handlers may be parsed but skipped. Do not reuse Stop output fields as a universal PreToolUse response or bypass trust. Prefer narrowly scoped deterministic project checks.

## Models and workflow

The 15 custom agents carry explicit settings: Orchestrator and Architect GPT-6.2 Sol/high; Implementer, Debugger, Optimizer, Test Writer GPT-6 Luna/high; Discovery, Docs, Reviewer, Researcher, Verifier GPT-6 Luna/high; four Terra specialists GPT-6.1 Terra/medium. The four programming roles explicitly request High; confirm that the installed Codex client and model honor this setting. Interactive Supervisor is selected by the user; CCO CLI launch uses the installed cco-supervisor.config.toml profile, or explicit --model gpt-6.2-sol and -c model_reasoning_effort="high" flags when project overrides must be superseded. Do not change ordinary session defaults. Explicit native role/model settings must actually be honored; unavailable effort/model or unsupported nested delegation is a reported limitation, never silently substituted. The 12-thread setting is a ceiling, not a utilization target. Start with 1–3 programmers and scale only for substantial independent packages. Codex documents that each subagent performs its own model and tool work and consumes more tokens than a comparable single-agent run; adapt dispatch to actual capacity and the value of parallelism. The current workflow uses outcome-level direction, proportionate research and progressive disclosure rather than copying internal ChatGPT prompts. Availability, permissions, memory and tools may differ between clients. Skill authority and concurrent-file protections are instructions rather than hard enforcement. Ponytail is not installed; only selected principles are adapted.

## Language

English is CCO's internal working language, while the Supervisor communicates in the user's language. This is a prompt-level rule; no unsupported language, temperature or reasoning-language configuration field is introduced. Hidden reasoning language is not observable or guaranteed. Tokenization depends on language and encoding; measured CCO savings are not yet available. Preserve project-local language and exact literals.

## References

- [Models](https://learn.chatgpt.com/docs/models)
- [CLI reference](https://learn.chatgpt.com/docs/cli/reference)
- [Advanced configuration](https://learn.chatgpt.com/docs/config-file/config-advanced)
- [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- [Build skills](https://learn.chatgpt.com/docs/build-skills)
- [Configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
- [Hooks](https://learn.chatgpt.com/docs/hooks)
- [Prompting GPT-6.2](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)
- [Best practices](https://learn.chatgpt.com/guides/best-practices)
- [Rethinking skills and prompts](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
- [Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)
- [Counting tokens](https://developers.openai.com/api/docs/guides/token-counting)

Live authenticated Codex validation remains outstanding; see [VALIDATION.md](VALIDATION.md).
