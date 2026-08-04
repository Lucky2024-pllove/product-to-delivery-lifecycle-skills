#!/usr/bin/env python3
"""Validate repository-level Skill, documentation, and GitHub health invariants."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "requirements-specification",
    "interactive-prototyping",
    "requirements-to-prd",
    "prd-to-dev-spec",
    "engineering-delivery",
)
STAGE_FOLDERS = {
    "requirements-specification": "docs/01-需求规格说明书/",
    "interactive-prototyping": "docs/02-交互原型/",
    "requirements-to-prd": "docs/03-产品PRD/",
    "prd-to-dev-spec": "docs/04-开发规格/",
    "engineering-delivery": "docs/05-工程交付/",
}
TEXT_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".py"}
LOCAL_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FRONTMATTER_KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):")


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def read_utf8(path: Path, errors: list[str]) -> str:
    data = path.read_bytes()
    relative = path.relative_to(ROOT)
    if data.startswith(b"\xef\xbb\xbf"):
        fail(errors, f"UTF-8 BOM is not allowed: {relative}")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as error:
        fail(errors, f"Invalid UTF-8: {relative}: {error}")
        return ""
    if "\ufffd" in text:
        fail(errors, f"Replacement character found: {relative}")
    return text


def validate_frontmatter(skill_dir: Path, errors: list[str]) -> None:
    skill_file = skill_dir / "SKILL.md"
    text = read_utf8(skill_file, errors)
    lines = text.splitlines()
    if len(lines) > 500:
        fail(errors, f"SKILL.md exceeds 500 lines: {skill_file.relative_to(ROOT)}")
    if not lines or lines[0] != "---":
        fail(errors, f"Missing YAML frontmatter: {skill_file.relative_to(ROOT)}")
        return
    try:
        end = lines.index("---", 1)
    except ValueError:
        fail(errors, f"Unclosed YAML frontmatter: {skill_file.relative_to(ROOT)}")
        return
    keys = []
    values: dict[str, str] = {}
    for line in lines[1:end]:
        match = FRONTMATTER_KEY_RE.match(line)
        if match:
            key = match.group(1)
            keys.append(key)
            values[key] = line.split(":", 1)[1].strip()
    if keys != ["name", "description"]:
        fail(errors, f"Frontmatter must contain only name and description in order: {skill_file.relative_to(ROOT)}")
    if values.get("name") != skill_dir.name:
        fail(errors, f"Skill name does not match folder: {skill_file.relative_to(ROOT)}")
    if len(values.get("description", "")) < 40:
        fail(errors, f"Skill description is too short: {skill_file.relative_to(ROOT)}")


def validate_markdown(path: Path, text: str, errors: list[str]) -> None:
    relative = path.relative_to(ROOT)
    if len(re.findall(r"(?m)^\s*```", text)) % 2:
        fail(errors, f"Unclosed backtick fence: {relative}")
    if len(re.findall(r"(?m)^\s*~~~", text)) % 2:
        fail(errors, f"Unclosed tilde fence: {relative}")
    for match in LOCAL_LINK_RE.finditer(text):
        target = match.group(1).strip()
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target = unquote(target.split("#", 1)[0]).strip("<>")
        if not target:
            continue
        resolved = (path.parent / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            fail(errors, f"Local link escapes repository: {relative} -> {target}")
            continue
        if not resolved.exists():
            fail(errors, f"Broken local link: {relative} -> {target}")


def validate_openai_yaml(skill_dir: Path, errors: list[str]) -> None:
    path = skill_dir / "agents" / "openai.yaml"
    text = read_utf8(path, errors)
    for key in ("display_name", "short_description", "default_prompt"):
        if not re.search(rf"(?m)^\s{{2}}{key}:\s*\S", text):
            fail(errors, f"Missing {key}: {path.relative_to(ROOT)}")
    if f"${skill_dir.name}" not in text:
        fail(errors, f"default_prompt does not invoke ${skill_dir.name}: {path.relative_to(ROOT)}")


def stable_ids(text: str, prefixes: tuple[str, ...]) -> set[str]:
    joined = "|".join(re.escape(prefix) for prefix in prefixes)
    return set(re.findall(rf"\b(?:{joined})-\d+\b", text))


def validate_workflow_contract(errors: list[str]) -> None:
    root_docs = read_utf8(ROOT / "README.md", errors) + read_utf8(ROOT / "PRODUCTION-WORKFLOW.md", errors)
    for folder in STAGE_FOLDERS.values():
        if folder not in root_docs:
            fail(errors, f"Root workflow does not declare fixed stage folder: {folder}")

    for skill, folder in STAGE_FOLDERS.items():
        skill_dir = ROOT / skill
        text = read_utf8(skill_dir / "SKILL.md", errors)
        for token in (folder, "references/artifact-output-rules.md", "scripts/prepare_artifact_workspace.py"):
            if token not in text:
                fail(errors, f"Missing artifact workflow token in {skill}/SKILL.md: {token}")
        if skill != "interactive-prototyping" and "scripts/merge_markdown_parts.py" not in text:
            fail(errors, f"Missing Markdown batching contract in {skill}/SKILL.md")

    prototype = read_utf8(ROOT / "interactive-prototyping" / "SKILL.md", errors)
    for token in (
        "02-interactive-prototype-v<version>.html",
        "02-prototype-guide-v<version>.md",
        "02-interaction-handoff-v<version>.md",
        "scripts/assemble_html_prototype.py",
        "references/prototype-build-rules.md",
        "scripts/validate_prototype.py",
    ):
        if token not in prototype:
            fail(errors, f"Prototype HTML contract is incomplete: missing {token}")

    stale_defaults = (
        "`Requirements/`",
        "`Prototype/`",
        "`PRD/`",
        "`Dev-Spec/`",
        "`Engineering-Delivery/`",
        "03-产品需求文档",
    )
    for path in ROOT.rglob("*.md"):
        text = read_utf8(path, errors)
        for token in stale_defaults:
            if token in text:
                fail(errors, f"Legacy default output folder remains: {path.relative_to(ROOT)}: {token}")


def validate_demo_chain(errors: list[str]) -> None:
    demo = ROOT / "prd-to-dev-spec" / "demo"
    requirements = read_utf8(demo / "input-requirements-specification.md", errors)
    prototype = read_utf8(demo / "input-prototype-handoff.md", errors)
    prd = read_utf8(demo / "input-prd.md", errors)
    dev_spec = read_utf8(demo / "expected-dev-spec.md", errors)

    for label, text, required in (
        ("requirements input", requirements, ("RS-v1.0", "Baselined")),
        ("prototype input", prototype, ("PT-v1.0", "Confirmed")),
        ("PRD input", prd, ("PRD-v1.0", "Baselined")),
        ("development output", dev_spec, ("RS-v1.0", "PT-v1.0", "PRD-v1.0", "Ready for development")),
    ):
        for token in required:
            if token not in text:
                fail(errors, f"D3 demo {label} is missing {token}")

    product_ids = stable_ids(requirements, ("FR", "AC", "BR", "NFR", "PFLOW"))
    interaction_ids = stable_ids(prototype, ("PAGE", "FLOW", "INT", "STATE"))
    for artifact_name, text, expected_ids in (
        ("input-prd.md", prd, product_ids | interaction_ids),
        ("expected-dev-spec.md", dev_spec, product_ids | interaction_ids),
    ):
        missing = sorted(expected_ids - stable_ids(text, ("FR", "AC", "BR", "NFR", "PFLOW", "PAGE", "FLOW", "INT", "STATE")))
        if missing:
            fail(errors, f"D3 demo loses stable IDs in {artifact_name}: {missing}")
    if "草案 v0.1" in prd or "Draft" in prd:
        fail(errors, "D3 PRD input cannot claim both a baseline and a draft state")


def main() -> int:
    errors: list[str] = []
    required = (
        "README.md",
        "README.en.md",
        "LICENSE",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "SECURITY.md",
        "SUPPORT.md",
        ".github/CODEOWNERS",
        ".github/PULL_REQUEST_TEMPLATE.md",
        ".github/ISSUE_TEMPLATE/01-bug-report.yml",
        ".github/ISSUE_TEMPLATE/02-feature-request.yml",
        ".github/ISSUE_TEMPLATE/config.yml",
        ".github/workflows/validate.yml",
        "scripts/test_deterministic_tools.py",
    )
    for relative in required:
        if not (ROOT / relative).is_file():
            fail(errors, f"Missing repository health file: {relative}")

    generated = [path.relative_to(ROOT) for path in ROOT.rglob("*") if path.is_file() and (path.suffix == ".pyc" or "__pycache__" in path.parts)]
    for path in generated:
        fail(errors, f"Generated Python artifact must not be committed: {path}")

    text_files = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix in TEXT_SUFFIXES or path.name in {"LICENSE", ".gitignore"}:
            text_files.append(path)
            text = read_utf8(path, errors)
            if path.suffix == ".md":
                validate_markdown(path, text, errors)
            if path.suffix == ".json":
                try:
                    json.loads(text)
                except json.JSONDecodeError as error:
                    fail(errors, f"Invalid JSON: {path.relative_to(ROOT)}: {error}")

    for skill in SKILLS:
        skill_dir = ROOT / skill
        validate_frontmatter(skill_dir, errors)
        validate_openai_yaml(skill_dir, errors)
        for relative in (
            "SKILL.en.md",
            "evals/evals.json",
            "scripts/merge_markdown_parts.py",
            "scripts/prepare_artifact_workspace.py",
            "references/production-pipeline-rules.md",
            "references/artifact-output-rules.md",
        ):
            if not (skill_dir / relative).is_file():
                fail(errors, f"Missing required skill resource: {skill}/{relative}")
        if (skill_dir / "SKILL-zh.md").exists():
            fail(errors, f"Duplicate runtime Skill is not allowed: {skill}/SKILL-zh.md")

    shared_rules = [(ROOT / skill / "references" / "production-pipeline-rules.md").read_bytes() for skill in SKILLS]
    if len(set(shared_rules)) != 1:
        fail(errors, "The five production-pipeline-rules.md files must be byte-identical")
    elif b"PFLOW-{nn}" not in shared_rules[0] or b"FLOW-{nn}" not in shared_rules[0]:
        fail(errors, "Shared ID contract must distinguish product PFLOW from interaction FLOW")

    shared_artifact_rules = [(ROOT / skill / "references" / "artifact-output-rules.md").read_bytes() for skill in SKILLS]
    if len(set(shared_artifact_rules)) != 1:
        fail(errors, "The five artifact-output-rules.md files must be byte-identical")

    for relative in ("scripts/merge_markdown_parts.py", "scripts/prepare_artifact_workspace.py"):
        copies = [(ROOT / skill / relative).read_bytes() for skill in SKILLS]
        if len(set(copies)) != 1:
            fail(errors, f"The five {relative} files must be byte-identical")

    for relative in (
        "interactive-prototyping/scripts/assemble_html_prototype.py",
        "interactive-prototyping/assets/prototype-shell.html",
        "interactive-prototyping/references/prototype-build-rules.md",
    ):
        if not (ROOT / relative).is_file():
            fail(errors, f"Missing HTML prototype resource: {relative}")

    validate_workflow_contract(errors)
    validate_demo_chain(errors)

    if errors:
        print(f"Repository validation failed with {len(errors)} issue(s):", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Repository validation passed: {len(SKILLS)} skills, {len(text_files)} text files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
