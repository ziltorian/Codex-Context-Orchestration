# English-first communication

## Internal CCO language

Use English for CCO-authored instructions, analysis summaries, planning, task briefs, acceptance criteria, native agent messages, questions, reports and parent-facing final results. All roles, including Supervisor, are instructed to think and plan in English. This is a behavioral instruction, not a client/model setting; hidden reasoning language cannot be inspected or guaranteed. Never request or expose private reasoning. Provide concise decisions, evidence, uncertainties and next actions.

Supervisor is the sole user-facing localization boundary: speak the user's language (or their requested language), understand their original request, then send an accurate English mission to the coordinator. Preserve distinctions between requirements, assumptions, suggestions and acceptance. Translate meaning once; do not repeat each message bilingually or ask the user to switch languages. Reuse compact English briefs/checkpoints across related agent calls. If an agent reports in another language, use the evidence, summarize it in English and reinforce the rule on the next necessary handoff, without a separate translation agent or extra approval.

## Preserve target-project language

English applies to CCO orchestration, not every file that CCO touches. Follow user/project requirements for public documentation, code comments, localized UI, application runtime prompts, generated data and tests. Maintain the established project language; for new projects follow the requested language or choose a consistent language from the brief. Preserve the original bytes of USER_REQUESTS, its request fingerprints, quoted user text, exact strings, paths, identifiers, commands, source excerpts and diagnostic output. USER_REQUIREMENTS summarizes direct requests in the project's language, with literal constraints intact; its internal handoff uses English. Do not silently rewrite documents or create parallel translations. Cite sources in their original form where necessary; summarize in English internally.

## Efficiency and validation

Tokenization depends on language, model and encoding. English may reduce coordination tokens, but neither a fixed ratio nor reduced hidden reasoning cost is guaranteed. Prefer short, precise messages over repetitive protocol text. Keep all required evidence, risk checks, ownership and specialist gates. Compare equivalent multilingual tasks on the same model, reasoning effort, baseline and tools; record actual input/output/cached/reasoning usage where available, elapsed time, quality and retries. Separate visible message length from total token consumption. If usage is unavailable, report NOT_MEASURED. Static checks only establish presence of language instructions, not runtime compliance.

Reference: [Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens), [Counting tokens](https://developers.openai.com/api/docs/guides/token-counting).
