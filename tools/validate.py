"""Read-only CCO distribution checks; Python 3.11+, standard library."""
from pathlib import Path
import re
import tomllib

root = Path(__file__).resolve().parents[1]
agents = root / "codex-home" / "agents"
ordinary = {"orchestrator", "discovery", "implementer", "debugger", "verifier",
            "reviewer", "test_writer", "optimizer", "docs", "researcher"}
terra = {"product_qa", "web_research", "skill_manager", "prompt_engineer"}
expected = ordinary | terra | {"architect"}
assert {p.stem for p in agents.glob("*.toml")} == {"cco_" + n for n in expected}
for role in sorted(expected):
    p = agents / f"cco_{role}.toml"
    data = tomllib.loads(p.read_text(encoding="utf-8"))
    assert data["name"] == p.stem
    assert data["description"] and data["developer_instructions"]
    model = "gpt-6.1-terra" if role in terra else "gpt-6.2-sol" if role == "architect" else "gpt-6-luna"
    effort = "high" if role == "architect" else "low" if role in {"docs", "researcher"} else "medium"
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
        "SKILL-LIFECYCLE", "PROMPT-ENGINEERING", "SOURCE-CATALOG"}
for name in refs:
    assert (skill / "references" / f"{name}.md").is_file(), name
config = tomllib.loads((root / "config-optional.toml").read_text(encoding="utf-8"))
assert config["agents"]["enabled"] is True
assert "hooks" not in config and not list(root.rglob("hooks.json"))
for p in [skill / "SKILL.md", *skill.glob("references/*.md"), root / "README.md"]:
    for link in re.findall(r"\]\(([^)]+)\)", p.read_text(encoding="utf-8")):
        if not link.startswith(("http://", "https://", "#")):
            assert (p.parent / link.split("#", 1)[0]).exists(), (p, link)
for p in [*agents.glob("*.toml"), skill / "SKILL.md", *skill.glob("references/*.md")]:
    assert "cco_innovation" not in p.read_text(encoding="utf-8"), p
orch = (agents / "cco_orchestrator.toml").read_text(encoding="utf-8")
assert all("cco_" + n in orch for n in ("web_research", "skill_manager", "prompt_engineer"))
assert "Never call Product QA" in orch
sup = (skill / "references/SUPERVISOR.md").read_text(encoding="utf-8")
assert "Root never calls Architect" in sup and "coordinator-only" in sup
print("PASS: 15 roles, model assignments, routing, skill references and config")
