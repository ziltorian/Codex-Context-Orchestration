# Researched source catalog

Snapshot 2026-12-05 Kyiv; repository stars read via GitHub API. Counts are repo-level, not proof of individual skill quality. Original CCO workflow adaptations, no third-party files vendored or auto-installed. Recheck exact revision, license, maintenance and content before installation.

| Source | Stars | Method |
| --- | ---: | --- |
| [vercel-labs/skills — find-skills](https://github.com/vercel-labs/skills/tree/main/skills/find-skills) | 42,371 | task-based discovery, leaderboard, reputation and installation |
| [openai/skills — skill-installer](https://github.com/openai/skills/tree/main/skills/.system/skill-installer) | 29,319 | native curated/GitHub installer; explicit revision/destination; no overwrite |
| [anthropics/skills — skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | 204,404 | skill authoring, baseline comparison, trigger and quantitative eval |
| [wshobson/agents — prompt-engineering-patterns](https://github.com/wshobson/agents/tree/main/plugins/llm-application-dev/skills/prompt-engineering-patterns) | 43,225 | production prompts, few-shot, schema, templates and optimization |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | 37,791 | curated first-party/community discovery |

Discovery: [skills.sh](https://skills.sh/), [2026 ecosystem analysis](https://host0.ai/blog/state-of-agent-skills-2026), [catalog roundup](https://agnt.gg/articles/agents/100-best-ai-agent-skills). Actual source required; popularity is a proxy not quality/security. Vercel's global/skip-confirmation example is deliberately not adopted. OpenAI installer defaults can vary: explicitly check destination. Anthropic's methods do not require executing its Claude-specific scripts. Prompt patterns must be checked against current model guidance.

Primary references: [Codex skills](https://learn.chatgpt.com/docs/build-skills), [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [config](https://learn.chatgpt.com/docs/config-file/config-reference), [hooks](https://learn.chatgpt.com/docs/hooks), [OpenAI prompting](https://developers.openai.com/api/docs/guides/prompt-engineering), [Anthropic prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview), [Anthropic evals](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests), [Agent Skills specification](https://agentskills.io/specification).

## Simplicity reference (v8)
[Ponytail](https://github.com/DietrichGebert/ponytail), [main skill](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md), [InfoQ benchmark correction, 2026-08-05](https://www.infoq.com/news/2026/08/ponytail-agent-skill-benchmark/). Reviewed 2026-12-06. Adopt minimal complete implementation, existing code/platform reuse, no speculative abstractions/dependencies, preserve safety/tests. No plugin, hooks, vendored skill or numerical performance guarantee. See SIMPLICITY.md.
