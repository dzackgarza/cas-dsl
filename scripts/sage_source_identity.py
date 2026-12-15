"""Correlate actual Sage runtime file observations with the pinned source bytes.

A matching basename or qualified name is not evidence of source identity.
"""
import hashlib
import json
from pathlib import Path
from collections import defaultdict, Counter

from sage_functionality_inventory import read_jsonl, write_json, write_jsonl


def file_relations(root, dest, runtime):
    import sage
    roots = [Path(x).resolve() for x in sage.__path__]
    manifest = {x["path"]: x for x in read_jsonl(dest / "source-files.jsonl.gz")}
    paths = sorted({b["source_path"] for m in runtime for b in m["bindings"]
                    if isinstance(b.get("source_path"), str) and b["source_path"]})
    result = []
    for path in paths:
        p = Path(path)
        row = {"observed_path": path, "status": "unknown"}
        candidates = set()
        if p.is_absolute():
            for installed in roots:
                try:
                    candidates.add("sage/" + p.resolve().relative_to(installed).as_posix())
                except ValueError:
                    pass
            try:
                candidates.add(p.resolve().relative_to(root).as_posix())
            except ValueError:
                pass
        elif path in manifest:
            p = root / path
            candidates.add(path)
        elif path.startswith("../src/sage/"):
            candidates.add(path[len("../src/"):])
        row["source_candidates"] = sorted(candidates & manifest.keys())
        if p.is_absolute() and p.is_file():
            row["observed_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
            matches = [x for x in row["source_candidates"]
                       if manifest[x]["sha256"] == row["observed_sha256"]]
            if len(matches) == 1:
                row["status"] = "byte-identical"
                row["source_path"] = matches[0]
            elif not matches:
                row["status"] = "no-identical-source-file"
            else:
                row["status"] = "ambiguous-source-file"
        result.append(row)
    write_jsonl(dest / "runtime-source-files.jsonl.gz", result)
    return {x["observed_path"]: x for x in result}


def binding_relations(dest, runtime, files):
    rows = list(read_jsonl(dest / "source-bindings.jsonl.gz"))
    coords = defaultdict(list)
    binding = defaultdict(list)
    for row in rows:
        coords[row["source_path"], row["line"]].append(row)
        binding[row["module"], row["qualified_binding"]].append(row)
    result = []
    runtime_only = []
    for m in runtime:
        for b in m["bindings"]:
            local = binding[m["module"], b["binding"]]
            obs = files.get(b.get("source_path"), {})
            origin = coords[obs["source_path"], b.get("line")] if obs.get("status") == "byte-identical" else []
            q = b.get("object_qualname")
            origin = [x for x in origin if x["qualified_binding"] == q]
            row = {"runtime_module": m["module"], "runtime_binding": b["binding"],
                   "local_source_ids": sorted(x["id"] for x in local),
                   "origin_source_ids": sorted(x["id"] for x in origin),
                   "owner": b.get("owner"), "object_module": b.get("object_module"),
                   "object_qualname": q, "source_file_status": obs.get("status", "unknown"),
                   "status": "unresolved"}
            if len(origin) == 1:
                row["status"] = "exact-definition"
                if local and origin[0]["id"] not in row["local_source_ids"]:
                    row["status"] = "observed-alias-or-inheritance"
            elif len(origin) > 1:
                row["status"] = "ambiguous-definition"
            elif b.get("status") == "unknown":
                row["status"] = "unknown"
            result.append(row)
            if not local:
                runtime_only.append(row)
    write_jsonl(dest / "runtime-binding-relations.jsonl.gz", result)
    write_jsonl(dest / "runtime-only-bindings.jsonl.gz", runtime_only)
    counts = dict(Counter(r["status"] for r in result))
    write_json(dest / "source-identity-counts.json", {
        "files": dict(Counter(x["status"] for x in files.values())),
        "runtime_binding_relations": counts,
        "runtime_only_bindings": len(runtime_only),
    })
    return counts


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--source-root", type=Path, required=True)
    p.add_argument("--snapshot", type=Path, required=True)
    a = p.parse_args()
    runtime = list(read_jsonl(a.snapshot / "runtime-modules.jsonl.gz"))
    print(binding_relations(a.snapshot, runtime, file_relations(a.source_root, a.snapshot, runtime)))
