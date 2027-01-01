#!/usr/bin/env python3
"""Validate the example n8n workflow files before importing or publishing.

Checks every ``workflow.json`` found under the given paths (default: the
current directory):

- the file is a JSON object with a non-empty ``name``;
- the workflow ships inactive (``active`` must be ``false``) so importing an
  example never starts it before placeholders are replaced;
- node names are present and unique, and every node has a type;
- every connection source and target refers to an existing node;
- credential references still contain the ``GANTI`` placeholder, so a real
  credential id is never committed by accident;
- spreadsheet ``documentId`` references (including cached name/URL fields
  n8n adds on export) still contain the ``GANTI`` placeholder, so a real
  spreadsheet id is never committed by accident;
- no token-shaped strings (GitHub tokens, ``sk-...`` keys, bearer tokens).

Standard library only. Exit code 0 when everything passes, 1 on any error,
2 on usage errors.
"""
import json
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    ("github token", re.compile(r"\b(?:gho|ghp|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("github fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    # The lookbehind keeps ids like "task-..." from matching as "sk-...".
    ("api key", re.compile(r"(?<![A-Za-z])sk-[A-Za-z0-9]{20,}\b")),
    ("bearer token", re.compile(r"\bBearer\s+[A-Za-z0-9._\-]{20,}\b")),
]


def validate_workflow(data, raw_text):
    """Return a list of error strings for one parsed workflow."""
    errors = []
    if not isinstance(data, dict):
        return ["top level must be a JSON object"]
    if not str(data.get("name", "")).strip():
        errors.append("workflow name is empty")
    if data.get("active") is not False:
        errors.append("example workflows must ship with \"active\": false")

    nodes = data.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        errors.append("nodes must be a non-empty list")
        nodes = []
    names = []
    for node in nodes:
        if not isinstance(node, dict):
            errors.append("every node must be an object")
            continue
        name = node.get("name")
        if not name:
            errors.append("a node has no name")
            continue
        names.append(name)
        if not node.get("type"):
            errors.append("node %r has no type" % name)
        for cred_type, cred in (node.get("credentials") or {}).items():
            cred_id = str((cred or {}).get("id", ""))
            if "GANTI" not in cred_id:
                errors.append(
                    "node %r credential %r does not contain the GANTI "
                    "placeholder; refusing a possible real credential id"
                    % (name, cred_type)
                )
        document_id = (node.get("parameters") or {}).get("documentId")
        if document_id is not None:
            # n8n exports this as a resource locator dict; older exports
            # may use a plain string. Cached fields can still carry the
            # real spreadsheet name/URL after the value is replaced.
            if isinstance(document_id, dict):
                fields = {
                    key: document_id.get(key)
                    for key in ("value", "cachedResultName",
                                "cachedResultUrl")
                    if document_id.get(key)
                } or {"value": ""}
            else:
                fields = {"value": document_id}
            for field, value in fields.items():
                if "GANTI" not in str(value):
                    errors.append(
                        "node %r documentId %s does not contain the GANTI "
                        "placeholder; refusing a possible real spreadsheet "
                        "id" % (name, field)
                    )
    duplicates = sorted({n for n in names if names.count(n) > 1})
    if duplicates:
        errors.append("duplicate node names: %s" % ", ".join(duplicates))

    known = set(names)
    connections = data.get("connections") or {}
    if not isinstance(connections, dict):
        errors.append("connections must be an object")
        connections = {}
    for source, outputs in connections.items():
        if source not in known:
            errors.append("connection source %r is not a node" % source)
        for output_list in (outputs or {}).values():
            for branch in output_list or []:
                for link in branch or []:
                    target = (link or {}).get("node")
                    if target not in known:
                        errors.append(
                            "connection target %r is not a node" % target
                        )

    for label, pattern in SECRET_PATTERNS:
        if pattern.search(raw_text):
            errors.append("possible %s found in file text" % label)
    return errors


def find_workflows(paths):
    found = []
    for path in paths:
        p = Path(path)
        if p.is_dir():
            found.extend(sorted(p.rglob("workflow.json")))
        elif p.is_file():
            found.append(p)
        else:
            raise FileNotFoundError(path)
    return found


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        files = find_workflows(argv or ["."])
    except FileNotFoundError as exc:
        print("path not found: %s" % exc, file=sys.stderr)
        return 2
    if not files:
        print("no workflow.json found", file=sys.stderr)
        return 2
    failed = 0
    for path in files:
        raw = path.read_text(encoding="utf-8")
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            print("FAIL %s: invalid JSON: %s" % (path, exc))
            failed += 1
            continue
        errors = validate_workflow(data, raw)
        if errors:
            failed += 1
            for error in errors:
                print("FAIL %s: %s" % (path, error))
        else:
            print("OK   %s (%d nodes)" % (path, len(data["nodes"])))
    print("checked %d workflow(s), %d failed" % (len(files), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
