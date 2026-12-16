#!/usr/bin/env python3
"""Validate positive and negative example fixtures against UMS v1.0.0 schemas."""

import json
import sys
from pathlib import Path
from typing import Dict, List

from jsonschema import Draft202012Validator, FormatChecker, ValidationError
from referencing import Registry, Resource


REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_ROOT = REPO_ROOT / "schemas" / "v1.0.0"
FIXTURE_MAP_PATH = REPO_ROOT / "tests" / "fixtures" / "fixture-mapping.json"


def build_registry() -> Registry:
    registry = Registry()
    for path in sorted(SCHEMA_ROOT.rglob("*.schema.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        resource = Resource.from_contents(data)
        if "$id" in data:
            registry = registry.with_resource(data["$id"], resource)
        registry = registry.with_resource(path.resolve().as_uri(), resource)
    return registry


def validate_fixture(fixture_path: Path, schema_rel: str, registry: Registry) -> None:
    schema_path = (SCHEMA_ROOT / schema_rel).resolve()
    schema_data = json.loads(schema_path.read_text(encoding="utf-8"))
    schema_data["$id"] = schema_path.as_uri()
    validator = Draft202012Validator(schema_data, registry=registry, format_checker=FormatChecker())
    instance = json.loads(fixture_path.read_text(encoding="utf-8"))
    validator.validate(instance)


def main() -> int:
    if not FIXTURE_MAP_PATH.exists():
        print(f"Missing fixture mapping: {FIXTURE_MAP_PATH}")
        return 1

    registry = build_registry()
    mapping: Dict[str, List[dict]] = json.loads(FIXTURE_MAP_PATH.read_text(encoding="utf-8"))
    failures: List[str] = []
    valid_count = 0
    invalid_count = 0

    for entry in mapping.get("valid", []):
        fpath = REPO_ROOT / entry["file"]
        try:
            validate_fixture(fpath, entry["schema"], registry)
            valid_count += 1
        except Exception as exc:
            failures.append(f"VALID fixture failed [{entry['file']} -> {entry['schema']}]: {exc}")

    for entry in mapping.get("invalid", []):
        fpath = REPO_ROOT / entry["file"]
        try:
            validate_fixture(fpath, entry["schema"], registry)
            failures.append(f"INVALID fixture unexpectedly passed [{entry['file']} -> {entry['schema']}]")
        except ValidationError:
            invalid_count += 1
        except Exception as exc:
            failures.append(f"INVALID fixture raised non-validation error [{entry['file']}]: {exc}")

    print(f"Valid fixtures passed:   {valid_count}")
    print(f"Invalid fixtures caught: {invalid_count}")

    if failures:
        print("\nFIXTURE FAILURES:")
        for f in failures:
            print(f"  - {f}")
        return 1

    print("ALL POSITIVE AND NEGATIVE FIXTURE CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
