#!/usr/bin/env python3
"""Validate all UMS JSON Schemas (Draft 2020-12), local $ref targets, and taxonomy catalogs."""

import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource


REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_ROOT = REPO_ROOT / "schemas" / "v1.0.0"
CATALOG_ROOT = REPO_ROOT / "catalogs"


def load_all_schemas() -> Tuple[Dict[Path, dict], Registry, List[str]]:
    errors: List[str] = []
    schemas: Dict[Path, dict] = {}
    seen_ids: Dict[str, Path] = {}
    registry = Registry()

    for path in sorted(SCHEMA_ROOT.rglob("*.schema.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"JSON parse error in {path.relative_to(REPO_ROOT)}: {exc}")
            continue

        schema_id = data.get("$id")
        if not schema_id:
            errors.append(f"Missing $id in {path.relative_to(REPO_ROOT)}")
            continue
        if schema_id in seen_ids:
            errors.append(
                f"Duplicate $id '{schema_id}' in {path.relative_to(REPO_ROOT)} "
                f"and {seen_ids[schema_id].relative_to(REPO_ROOT)}"
            )
            continue
        seen_ids[schema_id] = path

        try:
            Draft202012Validator.check_schema(data)
        except Exception as exc:
            errors.append(f"Invalid Draft 2020-12 schema {path.relative_to(REPO_ROOT)}: {exc}")
            continue

        schemas[path] = data
        resource = Resource.from_contents(data)
        registry = registry.with_resource(schema_id, resource)
        # Also register by file URI so relative $ref paths resolve locally
        registry = registry.with_resource(path.resolve().as_uri(), resource)

    return schemas, registry, errors


def check_relative_refs(node, current_file: Path, errors: List[str]) -> None:
    if isinstance(node, dict):
        if "$ref" in node and isinstance(node["$ref"], str):
            ref = node["$ref"]
            if ref.startswith("http://") or ref.startswith("https://"):
                errors.append(f"External $ref forbidden in {current_file.relative_to(REPO_ROOT)}: {ref}")
            elif not ref.startswith("#"):
                rel_part, _, pointer = ref.partition("#")
                target_file = (current_file.parent / rel_part).resolve()
                if not target_file.exists():
                    errors.append(
                        f"Unresolved relative $ref '{ref}' in {current_file.relative_to(REPO_ROOT)}"
                    )
                elif pointer:
                    target_data = json.loads(target_file.read_text(encoding="utf-8"))
                    cur = target_data
                    for seg in pointer.lstrip("/").split("/"):
                        if isinstance(cur, dict) and seg in cur:
                            cur = cur[seg]
                        else:
                            errors.append(
                                f"Unresolved JSON pointer '{ref}' in {current_file.relative_to(REPO_ROOT)}"
                            )
                            break
        for val in node.values():
            check_relative_refs(val, current_file, errors)
    elif isinstance(node, list):
        for item in node:
            check_relative_refs(item, current_file, errors)


def validate_catalogs(schemas: Dict[Path, dict], registry: Registry, errors: List[str]) -> int:
    catalog_schema_path = SCHEMA_ROOT / "taxonomy" / "taxonomy-catalog.schema.json"
    catalog_schema = schemas.get(catalog_schema_path)
    if not catalog_schema:
        errors.append("taxonomy-catalog.schema.json not loaded")
        return 0

    # Use file URI as base $id for offline relative $ref resolution
    local_schema = dict(catalog_schema)
    local_schema["$id"] = catalog_schema_path.resolve().as_uri()
    validator = Draft202012Validator(local_schema, registry=registry, format_checker=FormatChecker())

    validated = 0
    for cat_path in sorted(CATALOG_ROOT.glob("*.json")):
        try:
            data = json.loads(cat_path.read_text(encoding="utf-8"))
            validator.validate(data)
            ids = [entry["id"] for entry in data.get("entries", [])]
            if len(ids) != len(set(ids)):
                errors.append(f"Duplicate taxonomy entry IDs in {cat_path.relative_to(REPO_ROOT)}")
            validated += 1
        except Exception as exc:
            errors.append(f"Catalog validation failed for {cat_path.relative_to(REPO_ROOT)}: {exc}")
    return validated


def main() -> int:
    schemas, registry, errors = load_all_schemas()
    for path, schema in schemas.items():
        check_relative_refs(schema, path, errors)

    catalogs_count = validate_catalogs(schemas, registry, errors)

    print(f"Schemas checked: {len(schemas)}")
    print(f"Catalogs validated: {catalogs_count}")

    if errors:
        print("\nVALIDATION ERRORS:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("ALL SCHEMAS, LOCAL $REFS, AND TAXONOMY CATALOGS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
