"""Read-only CCO distribution checks; Python 3.11+, standard library."""
from pathlib import Path
import re
import tomllib

root = Path(__file__).resolve().parents[1]
agents = root / "codex-home" / "agents"
programming = {"implementer", "debugger", "optimizer", "test_writer"}
support = {"discovery", "verifier", "reviewer", "docs", "researcher"}
sol = {"orchestrator", "architect"}
terra = {"product_qa", "web_research", "skill_manager", "prompt_engineer"}
expected = programming | support | sol | terra
assert {p.stem for p in agents.glob("*.toml")} == {"cco_" + n for n in expected}
for role in sorted(expected):
    p = agents / f"cco_{role}.toml"
    data = tomllib.loads(p.read_text(encoding="utf-8"))
    assert data["name"] == p.stem
    assert data["description"] and data["developer_instructions"]
    assert "English is the CCO internal working language." in data["developer_instructions"], p
    model = "gpt-6.1-terra" if role in terra else "gpt-6.2-sol" if role in sol else "gpt-6-luna"
    effort = "medium" if role in terra else "max" if role in programming else "high"
    assert data["model"] == model and data["model_reasoning_effort"] == effort, p
    assert not ({"sandbox_mode", "approval_policy", "model_provider", "mcp_servers"} & data.keys()), p
    if role in {"web_research", "skill_manager", "prompt_engineer"}:
        assert data["features"]["request_permissions_tool"] is False, p
    if role != "orchestrator":
        assert "Do not spawn" in data["developer_instructions"], p
skill = root / "skills" / "cco-orchestration"
assert (skill / "SKILL.md").read_text(encoding="utf-8").startswith("---\nname: cco-orchestration\n")
assert "allow_implicit_invocation: false" in (skill / "agents" / "openai.yaml").read_text(encoding="utf-8")
refs = {"SUPERVISOR", "MODES", "PROTOCOL", "SPECIALISTS", "WEB-RESEARCH",
        "SKILL-LIFECYCLE", "PROMPT-ENGINEERING", "SOURCE-CATALOG",
        "DOCUMENTATION", "DOCUMENTATION-TEMPLATES", "MIGRATION", "CONCURRENT-CHANGES", "SIMPLICITY", "LANGUAGE"}
for name in refs:
    assert (skill / "references" / f"{name}.md").is_file(), name
config = tomllib.loads((root / "config-optional.toml").read_text(encoding="utf-8"))
assert config["agents"]["enabled"] is True
max_programmers = 10
session_budget = 1 + max_programmers + 1  # coordinator + programmers + reserve
assert config["agents"]["max_concurrent_threads_per_session"] == session_budget
assert "max_threads" not in config["agents"] and "max_depth" not in config["agents"]
assert "model" not in config and "model_reasoning_effort" not in config
profile_path = root / "codex-home" / "cco-supervisor.config.toml"
profile = tomllib.loads(profile_path.read_text(encoding="utf-8"))
assert profile == {
    "model": "gpt-6.2-sol", "model_reasoning_effort": "high",
    "agents": {"enabled": True, "max_concurrent_threads_per_session": session_budget},
}
assert "hooks" not in profile
assert "hooks" not in config and not list(root.rglob("hooks.json"))
for p in [skill / "SKILL.md", *skill.glob("references/*.md"), root / "README.md"]:
    text = p.read_text(encoding="utf-8")
    # Ignore fenced examples: template links refer to the target project, not this Skill.
    text = re.sub(r"(?ms)^```[^\n]*\n.*?^```[^\n]*$", "", text)
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if not link.startswith(("http://", "https://", "#")):
            assert (p.parent / link.split("#", 1)[0]).exists(), (p, link)
for p in [*agents.glob("*.toml"), skill / "SKILL.md", *skill.glob("references/*.md")]:
    assert "cco_innovation" not in p.read_text(encoding="utf-8"), p
orch = (agents / "cco_orchestrator.toml").read_text(encoding="utf-8")
assert all("cco_" + n in orch for n in ("web_research", "skill_manager", "prompt_engineer"))
assert "Never call Product QA" in orch
assert "4–10" in orch and "6–12" in orch and "directly implement low-risk" in orch
assert "at most one independent verifier call" in orch and "NO_COMMIT" in orch
sup = (skill / "references/SUPERVISOR.md").read_text(encoding="utf-8")
assert "Root never calls Architect" in sup and "coordinator-only" in sup
protocol = (skill / "references/PROTOCOL.md").read_text(encoding="utf-8")
assert all(tag in protocol for tag in ("LOW:", "STANDARD:", "HIGH:", "LOCAL_COMMIT", "NO_COMMIT", "NOT_COMMITTED", "Never use git add -A"))
impl = (agents / "cco_implementer.toml").read_text(encoding="utf-8")
assert "multiple modules" in impl and "No fixed 1–3-file ceiling" in impl
arch = (agents / "cco_architect.toml").read_text(encoding="utf-8")
assert "CROSS_MODULE_HIGH_RISK" in arch and "two distinct Luna approaches" in arch
assert "no micro-approvals" in sup and "meaningful mission" in sup
for n in sorted(expected - {"orchestrator"}):
    leaf_text = (agents / f"cco_{n}.toml").read_text(encoding="utf-8")
    assert "Do not stage or commit" in leaf_text, n
    assert "USER_REQUESTS" in leaf_text and "ROADMAP" in leaf_text and "USER_REQUIREMENTS" in leaf_text, n
    assert "EXTERNAL" in leaf_text or "external/user-owned" in leaf_text or "Unknown edits" in leaf_text, n
documentation = (skill / "references/DOCUMENTATION.md").read_text(encoding="utf-8")
migration = (skill / "references/MIGRATION.md").read_text(encoding="utf-8")
assert all(n in documentation for n in ("README.md", "docs/FEATURES.md", "docs/ROADMAP.md", "docs/USER_REQUESTS.md", "SHA-256", "READY", "EACH wave", "untracked and ignored"))
assert all(n in migration for n in ("DOCS MIGRATE", "DOCS REWRITE", "exact paths", "recoverable", "USER_REQUESTS"))
assert "USER_REQUESTS" in orch and "DOCS MIGRATE/REWRITE" in orch
assert "USER_REQUESTS" in protocol and "DOCS MIGRATE/REWRITE" in protocol
skill_text = (skill / "SKILL.md").read_text(encoding="utf-8")
assert "DOCS MIGRATE" in skill_text and "docs/USER_REQUESTS.md" in skill_text
assert "USER_REQUIREMENTS" in sup and "USER_REQUIREMENTS" in orch
assert "never invoke or assign cco_skill_manager" in orch
manager = (agents / "cco_skill_manager.toml").read_text(encoding="utf-8")
assert "direct assignment from the actual root Supervisor" in manager
assert "Only Supervisor" in sup and "EXTERNAL/USER_PROTECTED" in sup
assert "GPT-6.2 Sol / High" in sup and "directly inspect relevant source" in sup
assert "materially different strategy" in sup and "domain-specific behavioral measures" in sup
assert "Do not write product code" in sup
assert "NO_COMMIT" in skill_text and "Root alone calls Skill Manager" in skill_text
assert "docs/USER_REQUIREMENTS.md" in documentation
assert "CONCURRENT-CHANGES.md" in protocol
lifecycle = (skill / "references/SKILL-LIFECYCLE.md").read_text(encoding="utf-8")
assert "Coordinator reports gaps, never invokes manager" in lifecycle
assert "relays exact owned changes to coordinator for Git" in lifecycle
assert "Supervisor reports gaps, never invokes manager" not in lifecycle
language = (skill / "references/LANGUAGE.md").read_text(encoding="utf-8")
assert "English-first" in skill_text and "LANGUAGE.md" in skill_text
assert "Language boundary" in sup and "Respond to the user in their language" in sup
assert "English is mandatory" in protocol
assert "one to three" in orch and "ten is a ceiling" in orch.lower() and "1–10" in protocol
assert "12 open spawned threads" in orch
assert "12 open spawned-agent threads" in protocol
assert "before waiting" in orch and "before waiting" in protocol
assert "queue" in orch and "queue remaining work" in protocol
assert "default max two executing leaves" not in orch
assert "1–2 broad packages by default" not in protocol
assert "Default <=2 executing leaves" not in protocol
assert "excluding the always-on Supervisor and Orchestrator" in orch
assert "capability discovery" in orch and "installed tools" in orch
assert "CODE-MAP.md" in skill_text and "Graphify" in (skill / "references" / "CODE-MAP.md").read_text(encoding="utf-8")
assert all(tomllib.loads((agents / f"cco_{n}.toml").read_text(encoding="utf-8"))["model_reasoning_effort"] == "high" for n in programming)
readme = (root / "README.md").read_text(encoding="utf-8")
assert "codex exec --profile cco-supervisor" in readme
assert "12 open spawned threads" in readme
assert "User-selected model and reasoning" in readme
assert "hidden reasoning language cannot be inspected or guaranteed" in language
assert "Preserve the original bytes of USER_REQUESTS" in language
# Detect accidental Cyrillic in the English CCO distribution, not target-project data.
# This is a script-range check, not a general natural-language detector.
english_files = [
    *agents.glob("*.toml"), *skill.rglob("*.md"), *skill.rglob("*.yaml"),
    root / "README.md", root / "PROMPTS.md", root / "VALIDATION.md",
    root / "CODEX-COMPATIBILITY.md", root / "AGENTS-append.md",
    root / "CHANGELOG.md", root / "config-optional.toml", profile_path,
]
for p in english_files:
    assert not re.search(r"[\u0400-\u052f]", p.read_text(encoding="utf-8")), p
print("PASS: 15 roles, Sol/High CLI Supervisor and Orchestrator, Luna/High programming, 12-thread budget, routing, ownership, batch gates and English-first instructions")
