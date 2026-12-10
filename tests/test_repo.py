"""Repository-level checks: skill metadata and marketplace manifest."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "phishing-email-analyzer"


def frontmatter(path):
    m = re.match(r"^---\n(.*?)\n---\n", path.read_text(), re.S)
    assert m, "missing YAML frontmatter"
    out = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        out[k.strip()] = v.strip()
    return out


def test_frontmatter():
    fm = frontmatter(SKILL / "SKILL.md")
    assert fm["name"] == "phishing-email-analyzer"
    assert 50 < len(fm["description"]) <= 1024
    assert "<" not in fm["description"] and ">" not in fm["description"]


def test_skill_md_size():
    assert len((SKILL / "SKILL.md").read_text().splitlines()) < 500


def test_referenced_files_exist():
    text = (SKILL / "SKILL.md").read_text()
    for ref in set(re.findall(r"`((?:scripts|references|examples)/[\w./-]+)`", text)):
        assert (SKILL / ref.split()[0]).exists(), ref


def test_marketplace_manifest():
    data = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    skills = [s for p in data["plugins"] for s in p["skills"]]
    assert skills == ["./skills/phishing-email-analyzer"]
