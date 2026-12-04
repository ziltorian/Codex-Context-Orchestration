"""Read-only static validation of the CCO v4 distribution (Python 3.11+)."""
from pathlib import Path
import tomllib

root = Path(__file__).resolve().parents[1]
agents = root / "codex-home" / "agents"
expected = {
    "orchestrator", "discovery", "implementer", "debugger", "verifier",
    "reviewer", "test_writer", "optimizer", "docs", "researcher",
    "product_qa", "architect", "innovation",
}
assert {p.stem for p in agents.glob("*.toml")} == {"cco_" + n for n in expected}
for role in sorted(expected):
    p = agents / f"cco_{role}.toml"
    data = tomllib.loads(p.read_text(encoding="utf-8"))
    assert data["name"] == p.stem
    assert data["description"] and data["developer_instructions"]
    model = {"product_qa": "gpt-6.1-terra", "innovation": "gpt-6.1-terra",
             "architect": "gpt-6.2-sol"}.get(role, "gpt-6-luna")
    effort = "high" if role == "architect" else "low" if role in {"docs", "researcher"} else "medium"
    assert data["model"] == model and data["model_reasoning_effort"] == effort, p
skill = root / "skills" / "cco-orchestration"
assert (skill / "SKILL.md").read_text(encoding="utf-8").startswith("---\nname: cco-orchestration\n")
assert "allow_implicit_invocation: false" in (skill / "agents" / "openai.yaml").read_text(encoding="utf-8")
for name in ("SUPERVISOR", "MODES", "PROTOCOL", "SPECIALISTS"):
    assert (skill / "references" / f"{name}.md").is_file(), name
tomllib.loads((root / "config-optional.toml").read_text(encoding="utf-8"))
print("PASS: 13 role definitions, model assignments, skill files and optional config")
