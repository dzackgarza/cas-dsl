"""One source edit. The kernel alone owns parsing and elaboration."""

import os
import sys
from pathlib import Path


def lint(source: Path) -> int:
    """Check the lexical delimiters specified in contracts/dsl.md."""
    pairs = {"(": ")", "[": "]", "{": "}"}
    stack: list[tuple[str, int, int]] = []
    quoted: tuple[str, int, int] | None = None
    has_tokens = False

    def error(line: int, column: int, message: str) -> int:
        print(f"{source}:{line}:{column}: {message}", file=sys.stderr)
        return 1

    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        prefix = exc.object[:exc.start].decode("utf-8")
        return error(prefix.count("\n") + 1, len(prefix.rpartition("\n")[2]) + 1, "invalid UTF-8")
    for line, row in enumerate(text.split("\n"), 1):
        escaped = False
        for column, char in enumerate(row, 1):
            if quoted:
                if escaped:
                    escaped = False
                elif quoted[0] == '"' and char == "\\":
                    escaped = True
                elif char == quoted[0]:
                    quoted = None
                continue
            if char.isspace():
                continue
            if char == "-" and row.startswith("--", column - 1):
                break
            has_tokens = True
            if char in '"«':
                quoted = ('"' if char == '"' else "»", line, column)
            elif char == "»":
                return error(line, column, "unexpected »")
            elif char in pairs:
                stack.append((char, line, column))
            elif char in pairs.values():
                if not stack:
                    return error(line, column, f"unexpected {char}")
                opening, start, position = stack.pop()
                if pairs[opening] != char:
                    return error(line, column, f"expected {pairs[opening]} for {opening} at {start}:{position}, found {char}")
    if quoted:
        closing, line, column = quoted
        name = "quoted identifier" if closing == "»" else "string"
        return error(line, column, f"unterminated {name}")
    if stack:
        opening, line, column = stack[-1]
        return error(line, column, f"unclosed {opening}")
    if not has_tokens:
        return error(1, 1, "no source tokens")
    print(f"{source}: quotes and delimiters balanced")
    return 0


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in {"lint", "parse"}:
        print("expected lint or parse and one .cas file", file=sys.stderr)
        return 2
    name = sys.argv[2]
    file = Path(name).resolve()
    if (
        any(c in name for c in "*?[\n\r")
        or not name.endswith(".cas")
        or file.suffix != ".cas"
        or not file.is_relative_to(Path.cwd())
        or not file.is_file()
    ):
        print("expected one literal .cas file in this checkout", file=sys.stderr)
        return 2
    source = file.relative_to(Path.cwd())
    if sys.argv[1] == "lint":
        return lint(source)
    parser = Path(".lake/build/bin/cas-elaborator")
    if not parser.is_file() or not os.access(parser, os.X_OK):
        print(f"{source}: cas-elaborator is not prepared at {parser}", file=sys.stderr)
        return 2
    argument = f"./{source}" if str(source).startswith("-") else str(source)
    os.execv(parser, [str(parser), "parse", argument])


if __name__ == "__main__":
    try:
        sys.exit(main())
    except OSError as exc:
        sys.exit(f"source check unavailable: {exc}")
