#!/usr/bin/env python3
"""Validate the derived core dependency DOT/SVG projections against tasks.md."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path

DOT_PATH = "specs/001-categorical-research-language/core-dependencies.dot"
SVG_PATH = "specs/001-categorical-research-language/core-dependencies.svg"
TASKS_PATH = "specs/001-categorical-research-language/tasks.md"
CORE_TASKS = [f"T{number:03d}" for number in range(160, 185)]


def parse_dot(text):
    nodes = {}
    for match in re.finditer(
        r'(?m)^\s*([A-Za-z_][A-Za-z0-9_]*)\s*\[label="((?:\\.|[^"])*)"', text
    ):
        node, label = match.groups()
        if node in nodes:
            raise ValueError(f"duplicate DOT node {node}")
        nodes[node] = label
    edges = []
    seen = set()
    for match in re.finditer(
        r"(?m)^\s*([A-Za-z_][A-Za-z0-9_]*)\s*->\s*([A-Za-z_][A-Za-z0-9_]*)\s*;", text
    ):
        edge = match.groups()
        if edge in seen:
            raise ValueError(f"duplicate DOT edge {edge[0]} -> {edge[1]}")
        if edge[0] not in nodes or edge[1] not in nodes:
            raise ValueError(
                f"DOT edge names an undeclared node: {edge[0]} -> {edge[1]}"
            )
        seen.add(edge)
        edges.append(edge)
    return nodes, edges


def local_nodes(nodes):
    mapping = {}
    for node, label in nodes.items():
        first_line = label.split("\\n")[0]
        if not first_line.startswith("cas-dsl "):
            continue
        for task in re.findall(r"T(\d{3})", first_line):
            task_id = "T" + task
            if task_id in mapping and mapping[task_id] != node:
                raise ValueError(f"{task_id}: appears in multiple DOT nodes")
            mapping[task_id] = node
    return mapping


def prerequisite_references(tasks_text):
    result = {}
    lines = tasks_text.splitlines()
    for task in CORE_TASKS:
        matches = [
            index
            for index, line in enumerate(lines)
            if line.startswith(f"- [ ] {task} ")
        ]
        if len(matches) != 1:
            raise ValueError(f"{task}: expected one core task line")
        record = lines[matches[0] : matches[0] + 8]
        referenced = set(json.loads(record[2].removeprefix("    prerequisites = ")))
        description = json.loads(record[6].removeprefix("    description = "))
        clause = re.search(r"\*\*After:\*\*(.*?)(?:\*\*Effect:\*\*|$)", description)
        if clause:
            segment = clause.group(1).strip()
            segment = re.split(r"(?:[.;]\s)", segment)[0]
            segment = re.sub(
                r"\b(?:formal|contracts?|native|leaves|notebook|QC|ai)\d{3}\s+"
                r"T\d{3}(?:\s*[/,–-]\s*T?\d{3})*",
                "",
                segment,
            )
            for start, end in re.findall(
                r"(?<!T)\bT(\d{3})\s*[–-]\s*T?(\d{3})", segment
            ):
                for number in range(int(start), int(end) + 1):
                    referenced.add(f"T{number:03d}")
            referenced.update(
                "T" + value for value in re.findall(r"(?<!T)\bT(\d{3})\b", segment)
            )
        result[task] = referenced
    return result


def validate_graph(root):
    dot = (root / DOT_PATH).read_text()
    nodes, edges = parse_dot(dot)
    mapping = local_nodes(nodes)
    tasks_text = (root / TASKS_PATH).read_text()
    task_ids = set(re.findall(r"(?m)^- \[ \] (T\d{3})\b", tasks_text))
    for task in CORE_TASKS:
        if task not in task_ids:
            raise ValueError(f"{task}: missing core task line")
        if task not in mapping:
            raise ValueError(f"{task}: missing local DOT node")
    for task in mapping:
        if task not in task_ids:
            raise ValueError(f"{task}: DOT local node has no task line")
    adjacency = defaultdict(set)
    for source, target in edges:
        adjacency[source].add(target)

    def reaches(start, target):
        stack = [start]
        seen = {start}
        while stack:
            node = stack.pop()
            if node == target:
                return True
            for child in adjacency.get(node, ()):
                if child not in seen:
                    seen.add(child)
                    stack.append(child)
        return False

    for source in nodes:
        for target in adjacency.get(source, ()):
            if reaches(target, source):
                raise ValueError(f"DOT dependency cycle through {source} -> {target}")
    refs = prerequisite_references(tasks_text)
    for task, prerequisites in refs.items():
        for prerequisite in prerequisites:
            if prerequisite not in mapping:
                continue
            if not reaches(mapping[prerequisite], mapping[task]):
                raise ValueError(
                    f"missing dependency path {prerequisite} -> {task} in {DOT_PATH}"
                )
    return len(mapping), len(edges)


def strip_comments(text):
    return (
        "\n".join(
            line
            for line in text.splitlines()
            if "<!--" not in line and "-->" not in line
        )
        + "\n"
    )


def source_stamp(dot_text):
    digest = hashlib.sha256(dot_text.encode()).hexdigest()
    return f"<metadata>{DOT_PATH} sha256 {digest}</metadata>\n</svg>\n"


def check_svg(root):
    dot_text = (root / DOT_PATH).read_text()
    if not (root / SVG_PATH).read_text().endswith(source_stamp(dot_text)):
        raise ValueError(f"{SVG_PATH} is stale relative to {DOT_PATH}")


def write_svg(root):
    dot_binary = shutil.which("dot")
    if not dot_binary:
        raise ValueError("graphviz dot is required to render the dependency projection")
    dot_text = (root / DOT_PATH).read_text()
    rendered = subprocess.check_output([dot_binary, "-Tsvg"], input=dot_text, text=True)
    body = strip_comments(rendered)
    if not body.endswith("</svg>\n"):
        raise ValueError("dot -Tsvg output does not end with the svg closing tag")
    (root / SVG_PATH).write_text(body.removesuffix("</svg>\n") + source_stamp(dot_text))


def self_test(root):
    tasks = (root / TASKS_PATH).read_text()
    dot = (root / DOT_PATH).read_text()
    with tempfile.TemporaryDirectory() as directory:
        temp = Path(directory)
        (temp / DOT_PATH).parent.mkdir(parents=True)
        (temp / TASKS_PATH).write_text(tasks)
        (temp / DOT_PATH).write_text(dot)
        validate_graph(temp)
        (temp / SVG_PATH).write_text("<svg>\n" + source_stamp(dot))
        check_svg(temp)
        (temp / DOT_PATH).write_text(dot + "\n")
        try:
            check_svg(temp)
        except ValueError as error:
            assert "is stale relative to" in str(error)
        else:
            raise AssertionError("stale rendering self-test was not rejected")
        wrong = dot.replace(
            "  primitive_mono -> primitive_factors;\n",
            "  primitive_factors -> primitive_mono;\n",
        )
        if wrong == dot:
            raise AssertionError("self-test could not locate dependency edge")
        (temp / DOT_PATH).write_text(wrong)
        try:
            validate_graph(temp)
        except ValueError as error:
            assert "missing dependency path T174 -> T175" in str(error)
        else:
            raise AssertionError("wrong dependency edge self-test was not rejected")
        (temp / DOT_PATH).write_text(
            dot.replace("  primitive_mono -> primitive_factors;\n", "")
        )
        try:
            validate_graph(temp)
        except ValueError as error:
            assert "missing dependency path T174 -> T175" in str(error)
        else:
            raise AssertionError("missing dependency edge self-test was not rejected")
    return "self-test ok"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    parser.add_argument("--check-svg", action="store_true")
    parser.add_argument("--write-svg", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.self_test:
        print(self_test(root))
        return
    if args.write_svg:
        write_svg(root)
        print(f"Wrote {SVG_PATH}")
        return
    local, edges = validate_graph(root)
    if args.check_svg:
        check_svg(root)
    print(
        f"Validated core dependency projection: {local} local task nodes, {edges} edges"
    )


if __name__ == "__main__":
    main()
