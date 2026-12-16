#!/usr/bin/env python3
"""Compare independently extracted whiteboard inventories; not a rendering test."""
import argparse
import copy
import json
from pathlib import Path
import sys

FIELDS = {
    "groups": ("id", "text"),
    "nodes": ("id", "group", "text"),
    "edges": ("id", "from", "to", "direction", "line", "text"),
}


def parse(data, name):
    if not isinstance(data, dict):
        raise ValueError(f"{name}: inventory must be an object")
    result = {}
    for key, fields in FIELDS.items():
        rows = data.get(key)
        if not isinstance(rows, list):
            raise ValueError(f"{name}: {key} must be an array")
        indexed = {}
        for row in rows:
            if not isinstance(row, dict) or any(not isinstance(row.get(f), str) for f in fields):
                raise ValueError(f"{name}: each {key} row must contain string fields {fields}")
            rid = row["id"]
            if not rid.strip() or rid in indexed:
                raise ValueError(f"{name}: empty or duplicate {key} ID: {rid!r}")
            indexed[rid] = {
                f: (" ".join(row[f].split()) if f == "text" else row[f])
                for f in fields if f != "id"
            }
        result[key] = indexed

    for nid, row in result["nodes"].items():
        if row["group"] and row["group"] not in result["groups"]:
            raise ValueError(f"{name}: unknown group for node {nid}")
    for eid, row in result["edges"].items():
        if row["from"] not in result["nodes"] or row["to"] not in result["nodes"]:
            raise ValueError(f"{name}: missing endpoint for edge {eid}")
        if row["direction"] not in {"forward", "both", "none"} or not row["line"].strip():
            raise ValueError(f"{name}: invalid direction or empty line type for edge {eid}")
    pending = data.get("unresolved")
    if not isinstance(pending, list) or any(not isinstance(v, str) or not v.strip() for v in pending):
        raise ValueError(f"{name}: unresolved must be an array of nonempty strings")
    result["unresolved"] = pending
    return result


def audit(source, rendered):
    left, right = parse(source, "source"), parse(rendered, "rendered")
    problems = []
    totals = {}
    for kind in FIELDS:
        want, seen = left[kind], right[kind]
        matched = 0
        for rid in sorted(want.keys() - seen.keys()):
            problems.append(f"{kind}: missing {rid}")
        for rid in sorted(seen.keys() - want.keys()):
            problems.append(f"{kind}: unexpected {rid}")
        for rid in sorted(want.keys() & seen.keys()):
            changes = sorted(k for k in want[rid] if want[rid][k] != seen[rid][k])
            if changes:
                problems.append(f"{kind}: {rid} differs in {', '.join(changes)}")
            else:
                matched += 1
        totals[kind] = {"matched": matched, "confirmed_source": len(want), "rendered": len(seen)}
    pending = {label: len(d["unresolved"]) for label, d in (("source", left), ("rendered", right))}
    return {
        "status": "FAIL" if problems else ("BLOCKED" if any(pending.values()) else "PASS"),
        "totals": totals, "unresolved": pending, "problems": problems,
        "visual_and_interaction_coverage": "NOT_TESTED",
    }


def self_test():
    src = {
        "groups": [{"id": "before", "text": "现状"}, {"id": "after", "text": "改动后"}],
        "nodes": [
            {"id": "n1", "group": "before", "text": "接单"},
            {"id": "n2", "group": "before", "text": "人工确认"},
            {"id": "n3", "group": "after", "text": "自动校验"},
            {"id": "n4", "group": "after", "text": "开始 — 24 家"},
            {"id": "n5", "group": "after", "text": "转人工"},
            {"id": "n6", "group": "after", "text": "完成"},
        ],
        "edges": [
            {"id": f"e{i}", "from": a, "to": b, "direction": "forward", "line": line, "text": label}
            for i, (a, b, line, label) in enumerate([
                ("n1", "n2", "solid", ""), ("n2", "n3", "solid", "改为"),
                ("n3", "n4", "solid", "通过"), ("n3", "n5", "dashed", "不通过"),
                ("n4", "n6", "solid", ""),
            ], start=1)
        ],
        "unresolved": [],
    }
    assert audit(src, copy.deepcopy(src))["status"] == "PASS"
    wrong = copy.deepcopy(src)
    wrong["edges"][1].update({"from": "n3", "to": "n2"})
    assert audit(src, wrong)["problems"] == ["edges: e2 differs in from, to"]
    wrong = copy.deepcopy(src)
    wrong["edges"][3].update({"line": "solid", "text": ""})
    assert audit(src, wrong)["problems"] == ["edges: e4 differs in line, text"]
    wrong = copy.deepcopy(src)
    wrong["nodes"][3]["text"] = "开始 — 24 户"
    assert audit(src, wrong)["problems"] == ["nodes: n4 differs in text"]
    wrong = copy.deepcopy(src)
    wrong["nodes"].append({"id": "other", "group": "", "text": "参考图独有数据"})
    assert audit(src, wrong)["problems"] == ["nodes: unexpected other"]
    wrong = copy.deepcopy(src)
    wrong["unresolved"] = ["右侧裁切，无法判断"]
    assert audit(src, wrong)["status"] == "BLOCKED"
    wrong["edges"].append(wrong["edges"][0])
    try:
        audit(src, wrong)
    except ValueError as exc:
        assert "duplicate" in str(exc)
    else:
        raise AssertionError("duplicate edges accepted")
    print("PASS: 7 semantic checks; visual and interaction behavior not tested.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path)
    parser.add_argument("rendered", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not (args.source and args.rendered):
        parser.error("provide source.json and rendered.json, or --self-test")
    try:
        result = audit(*(json.loads(p.read_text(encoding="utf-8-sig")) for p in (args.source, args.rendered)))
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
