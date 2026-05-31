#!/usr/bin/env python3
"""
Minimal validator for D2PL MakeGraph instances.

Validates the worked valve-handwheel example against the MakeGraph JSON Schema
and exits non-zero on failure. Intended as a smoke test, not a full conformance
suite.

Usage:
    python scripts/validate.py
    python scripts/validate.py --schema schema/makegraph.schema.json \\
                               --example examples/valve_handwheel.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover
    sys.stderr.write(
        "Missing dependency: jsonschema\n"
        "Install with: pip install jsonschema\n"
    )
    sys.exit(2)


REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SCHEMA = REPO_ROOT / "schema" / "makegraph.schema.json"
DEFAULT_EXAMPLE = REPO_ROOT / "examples" / "valve_handwheel.json"


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def validate(schema_path: Path, example_path: Path) -> int:
    schema = load_json(schema_path)
    instance = load_json(example_path)

    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(instance), key=lambda e: e.path)

    print(f"schema:   {schema_path}")
    print(f"example:  {example_path}")

    if not errors:
        print("result:   VALID")
        return 0

    print(f"result:   INVALID ({len(errors)} error(s))")
    for err in errors:
        path = "/".join(str(p) for p in err.absolute_path) or "<root>"
        print(f"  - {path}: {err.message}")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--example", type=Path, default=DEFAULT_EXAMPLE)
    args = parser.parse_args()
    return validate(args.schema, args.example)


if __name__ == "__main__":
    sys.exit(main())
