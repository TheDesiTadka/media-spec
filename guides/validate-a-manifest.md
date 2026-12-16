# Guide: Validate a Manifest

## 1. Using the Python Validator

Place your manifest JSON in a local file (e.g., `my-manifest.json`) and validate it against `schemas/v1.0.0/provider/configuration-manifest.schema.json` using `tools/validate_examples.py` or a standalone script:

```python
import json
from pathlib import Path
from referencing import Registry, Resource
from jsonschema import Draft202012Validator

schema_root = Path("schemas/v1.0.0").resolve()
registry = Registry()
for path in schema_root.rglob("*.schema.json"):
    data = json.loads(path.read_text(encoding="utf-8"))
    registry = registry.with_resource(data["$id"], Resource.from_contents(data))

target_schema = json.loads((schema_root / "provider/configuration-manifest.schema.json").read_text(encoding="utf-8"))
validator = Draft202012Validator(target_schema, registry=registry)

manifest = json.loads(Path("my-manifest.json").read_text(encoding="utf-8"))
validator.validate(manifest)
print("Manifest is valid!")
```

## 2. Security Checklist Beyond JSON Schema

JSON Schema validates structure, types, and regex patterns, but runtime implementations MUST also verify:
1. Ed25519 signature over canonical payload.
2. Monotonic `config_version` (no rollback).
3. `expires_at` is in the future.
4. No SSRF private/loopback/metadata IPs after DNS resolution.
5. No executable patterns (`javascript:`, `<script`, `eval(`, `__proto__`) inside `selectors`.
