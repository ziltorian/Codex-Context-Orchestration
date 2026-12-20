# Codebase maps and progressive navigation

Use this reference only when a project already has a code map or when its size, unfamiliarity, repeated cross-module questions, or structural debugging makes building one worthwhile. A graph is an index for navigation, not a second source of truth.

## Decision gate

- Small or straightforward task: use project instructions, targeted text search, symbol navigation and tests. Do not build a graph for one ordinary lookup.
- Large, unfamiliar or cross-module project, repeated architectural questions, import/call cycles, or relationships that ordinary search misses: check for an existing Graphify output first.
- If no map exists, explain the expected value and installation/build cost in the mission. Build only when authorized and proportionate; do not make Graphify a mandatory project dependency.
- Prefer the code-only structural pass first. Graphify's AST extraction for code is local and deterministic; semantic extraction of documentation, PDFs, images and transcripts invokes model work and can consume substantial tokens. Include those sources only when the task needs their relationships and the owner authorizes the cost.

## Existing Graphify map

Look for `graphify-out/graph.json` in the project root and inspect the map's version/build metadata before relying on it. Use the Graphify skill/CLI against the current project root:

- `graphify query "<focused question>" --budget 1200` for a bounded cross-file feature or dependency question.
- `graphify explain "<symbol or concept>"` for a node's source and relationships.
- `graphify path "SourceSymbol" "TargetSymbol"` for a structural connection.
- For precise symbol lookups, use the installed Graphify skill's `def`, `callers`, `callees`, `chain`, `importers`, `tests` and `outline` routes; check its current usage if CLI syntax differs.

Do not read all of `graph.json`, `GRAPH_REPORT.md`, or every exported note by default. Start from the focused query, follow only relevant nodes/edges, then open the cited source files and tests at the referenced locations. Expand the search only when evidence reveals a missing dependency or unresolved edge.

## Trust and freshness

- Treat `EXTRACTED` edges as structural evidence from source; still verify consequential contracts in source and tests.
- Treat `INFERRED` and `AMBIGUOUS` edges as leads, not facts. Check the underlying code, configuration, runtime registration, dependency injection, reflection, event wiring and plugin discovery where relevant.
- A missing edge does not prove that a dependency does not exist. Static graphs can miss dynamic dispatch, runtime wiring and generated code.
- Confirm graph freshness against the current checkout. After code changes, use Graphify's incremental update when justified; do not query a stale graph as if it described HEAD.
- Preserve generated graph output as a cache/artifact. Do not edit graph JSON manually or commit large generated output unless the project owner explicitly wants it versioned.

## Human visualization

Obsidian is an optional view for people, not an agent's primary query interface. Graphify can export a wiki for agent navigation and an Obsidian vault for visual exploration (for example, its `--wiki` and `--obsidian --obsidian-dir <vault>` options; verify current CLI help). Keep the generated vault separate from canonical product documentation. Never create a manually maintained duplicate hierarchy of files, classes and functions.

## Minimal handoff

When graph navigation materially helped, report only:
- the query/route and relevant symbol or file locations;
- which edges were EXTRACTED versus INFERRED/AMBIGUOUS;
- source/tests actually opened to verify the result;
- whether the graph was current or updated.

Do not claim token savings without matched measurements on the actual project and task.
