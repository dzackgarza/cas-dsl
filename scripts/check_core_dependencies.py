#!/usr/bin/env python3
"""Generate and check the graph of the tasks of version 1.

    python3 scripts/check_core_dependencies.py              check core-dependencies.dot
    python3 scripts/check_core_dependencies.py --check-svg  check the rendering as well
    python3 scripts/check_core_dependencies.py --write      write the graph and its rendering
    python3 scripts/check_core_dependencies.py --self-test  run the negative controls on a fixture

The graph is a projection of `specs/001-categorical-research-language/tasks.md`. Each milestone is a
box with its tasks. A prerequisite in another repository is a node of its own, named by repository,
feature and task; `plan/issues.tsv` gives the feature of an issue number. An edge that follows from
other edges is left out. The rendering records the SHA-256 of its source, so the check does not
depend on the Graphviz version.
"""

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_plan

FEATURE = "specs/001-categorical-research-language"
DOT_PATH = f"{FEATURE}/core-dependencies.dot"
SVG_PATH = f"{FEATURE}/core-dependencies.svg"
TASKS_PATH = f"{FEATURE}/tasks.md"
ISSUES_PATH = f"{FEATURE}/plan/issues.tsv"


def features_by_issue(root):
    """(repository, issue) -> three-digit feature number. An unknown issue has the number that
    plan_records.py writes for it."""
    path = root / ISSUES_PATH
    found = {}
    if path.exists():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines()[1:], start=1):
            repo, feature, issue, *_ = line.split("\t")
            found[repo, int(issue) or check_plan.PLACEHOLDER_ISSUE + number] = feature[:3]
    return found


def quoted(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def folded(text, width=34):
    lines, current = [], ""
    for word in text.split():
        if current and len(current) + 1 + len(word) > width:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}".strip()
    return "\n".join([*lines, current])


def reduced(edges):
    """The transitive reduction of an acyclic graph given as node -> set of earlier nodes."""
    ancestors = {}

    def collect(node):
        if node not in ancestors:
            ancestors[node] = set()
            for earlier in edges.get(node, ()):
                ancestors[node] |= {earlier} | collect(earlier)
        return ancestors[node]

    return {node: {earlier for earlier in direct if not any(
        earlier in collect(other) for other in direct if other != earlier)} for node, direct in edges.items()}


def render(root):
    document = check_plan.parse_document((root / TASKS_PATH).read_text(encoding="utf-8"), "cas-dsl", FEATURE[6:])
    if document.errors or not document.tasks or not document.milestones:
        raise ValueError(f"{TASKS_PATH}: {document.errors[0] if document.errors else 'no milestones with tasks'}")
    names = features_by_issue(root)
    local = {task.id for task in document.tasks}
    edges, external = {}, {}
    for task in document.tasks:
        edges[task.id] = set()
        for reference in task.prerequisites:
            if match := check_plan.QUALIFIED.fullmatch(reference):
                _, repo, issue, name = match.groups()
                feature = names.get((repo, int(issue)), f"#{issue}")
                external[reference] = f"{repo}\n{feature} {name}"
            elif reference not in local:
                raise ValueError(f"{task.id} requires missing {reference}")
            edges[task.id].add(reference)
    if cycle := check_plan.find_cycle(edges):
        raise ValueError("dependency cycle: " + " -> ".join(cycle))
    out = [
        "digraph Version1 {",
        '  graph [source="tasks.md", generator="scripts/check_core_dependencies.py"];',
        '  graph [rankdir=TB, labelloc=t, label="Version 1: tasks of cas-dsl and their prerequisites", '
        "nodesep=0.3, ranksep=0.5, compound=true];",
        '  node [shape=box, style=rounded, fontname="sans-serif", fontsize=10];',
        '  edge [color="#596579"];',
    ]
    for position, (name, milestone) in enumerate(document.milestones.items()):
        out += [f"  subgraph cluster_{position} {{", f"    label={quoted(name + ' ' + milestone['title'])};",
                '    color="#9aa5b1"; fontname="sans-serif"; fontsize=11;']
        for task in document.tasks:
            if task.milestone == name:
                title = re.split(r"\.\s+Role: ", task.description, maxsplit=1)[0]
                out.append(f"    {quoted(task.id)} [label={quoted(task.id + chr(10) + folded(title))}];")
        out.append("  }")
    for reference in sorted(external):
        out.append(f"  {quoted(reference)} [label={quoted(external[reference])}, style=dashed];")
    for node, direct in reduced(edges).items():
        out += [f"  {quoted(earlier)} -> {quoted(node)};" for earlier in sorted(direct)]
    out.append("}")
    return "\n".join(out) + "\n", len(document.tasks), len(external)


def source_stamp(dot_text):
    digest = hashlib.sha256(dot_text.encode()).hexdigest()
    return f"<metadata>{DOT_PATH} sha256 {digest}</metadata>\n</svg>\n"


def check(root, svg=False):
    dot, tasks, external = render(root)
    path = root / DOT_PATH
    if not path.exists() or path.read_text(encoding="utf-8") != dot:
        raise ValueError(f"{DOT_PATH} is stale relative to {TASKS_PATH}; run --write")
    if svg and not (root / SVG_PATH).read_text(encoding="utf-8").endswith(source_stamp(dot)):
        raise ValueError(f"{SVG_PATH} is stale relative to {DOT_PATH}; run --write")
    return tasks, external


def write(root):
    dot, _, _ = render(root)
    (root / DOT_PATH).write_text(dot, encoding="utf-8")
    binary = shutil.which("dot")
    if not binary:
        raise ValueError("graphviz dot is required to render the graph")
    rendered = subprocess.check_output([binary, "-Tsvg"], input=dot, text=True)
    body = re.sub(r"<!--.*?-->\n?", "", rendered, flags=re.S)
    if not body.endswith("</svg>\n"):
        raise ValueError("dot -Tsvg output does not end with the svg closing tag")
    (root / SVG_PATH).write_text(body.removesuffix("</svg>\n") + source_stamp(dot), encoding="utf-8")


def fixture_task(position, name, prerequisites):
    listed = ", ".join(f'"{entry}"' for entry in prerequisites)
    return (
        f"### Unit {position + 1}: {name}\nPaths: a/{name}\nBudget: 1h\n"
        f'- [ ] {name} id = "{name}"\n    order = {position}\n    prerequisites = [{listed}]\n'
        '    requirements = ["FR-001"]\n    evidence = {"pending": "output"}\n    goals = []\n'
        f'    description = "Do {name}. Role: core."\n    acceptance = "just accept"\n\n'
    )


def self_test():
    head = (
        "# Tasks for [first](https://github.com/dzackgarza/cas-dsl/issues/2)\n\n" + check_plan.START
        + "## Milestone v1.1: one\nDeliverable: a.\nInspect: b.\nAcceptance: just accept\n\n"
    )
    tasks = [("T001", ["dzackgarza/lean-categories#7:T002"]), ("T002", ["T001"]), ("T003", ["T001", "T002"])]
    text = head + "".join(fixture_task(n, *task) for n, task in enumerate(tasks)) + check_plan.END + "\n"

    def rejected(change, message, svg=False):
        change()
        try:
            check(root, svg)
        except ValueError as error:
            if message not in str(error):
                raise AssertionError(f"expected {message!r}, got {error}") from error
        else:
            raise AssertionError(f"self-test was not rejected: {message}")

    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / ISSUES_PATH).parent.mkdir(parents=True)
        (root / ISSUES_PATH).write_text("repository\tfeature\tissue\tname\nlean-categories\t010-api\t7\tapi\n")
        (root / TASKS_PATH).write_text(text)
        dot, _, _ = render(root)
        (root / DOT_PATH).write_text(dot)
        (root / SVG_PATH).write_text("<svg>\n" + source_stamp(dot))
        assert check(root, True) == (3, 1)
        assert '"T002" -> "T003";' in dot and '"T001" -> "T003";' not in dot, "the reduction is wrong"
        assert "lean-categories\\n010 T002" in dot, "the feature of an issue is not resolved"
        rejected(lambda: (root / SVG_PATH).write_text("<svg>\n" + source_stamp(dot + "\n")), "core-dependencies.svg is stale", True)
        rejected(lambda: (root / DOT_PATH).write_text(dot.replace('"T002" -> "T003"', '"T003" -> "T002"')), "core-dependencies.dot is stale")
        rejected(lambda: (root / DOT_PATH).write_text(dot.replace('  "T002" -> "T003";\n', "")), "core-dependencies.dot is stale")
        rejected(lambda: (root / TASKS_PATH).write_text(text.replace('"T001", "T002"', '"T001", "T009"')), "T003 requires missing T009")
        rejected(lambda: (root / TASKS_PATH).write_text(text.replace('["T001"]', '["T003"]')), "dependency cycle")
    return "self-test ok: 5 negative controls"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check-svg", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    options = parser.parse_args()
    root = options.root.resolve()
    if options.self_test:
        print(self_test())
        return 0
    try:
        if options.write:
            write(root)
            print(f"Wrote {DOT_PATH} and {SVG_PATH}")
            return 0
        tasks, external = check(root, options.check_svg)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"Validated the graph of {tasks} tasks and {external} tasks of other repositories")
    return 0


if __name__ == "__main__":
    sys.exit(main())
