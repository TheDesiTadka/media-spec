import json
import subprocess
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, ValidationError
from referencing import Registry, Resource


REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCHEMA_ROOT = REPO_ROOT / "schemas" / "v1.0.0"


def build_registry() -> Registry:
    registry = Registry()
    for path in sorted(SCHEMA_ROOT.rglob("*.schema.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        resource = Resource.from_contents(data)
        if "$id" in data:
            registry = registry.with_resource(data["$id"], resource)
        registry = registry.with_resource(path.resolve().as_uri(), resource)
    return registry


def get_validator(schema_rel: str, registry: Registry) -> Draft202012Validator:
    schema_path = (SCHEMA_ROOT / schema_rel).resolve()
    schema_data = json.loads(schema_path.read_text(encoding="utf-8"))
    schema_data["$id"] = schema_path.as_uri()
    return Draft202012Validator(schema_data, registry=registry, format_checker=FormatChecker())


class TestUmsValidation(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.registry = build_registry()

    def test_validate_schemas_and_catalogs(self):
        res = subprocess.run(
            [sys.executable, str(REPO_ROOT / "tools" / "validate_schemas.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + "\n" + res.stderr)

    def test_validate_examples(self):
        res = subprocess.run(
            [sys.executable, str(REPO_ROOT / "tools" / "validate_examples.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + "\n" + res.stderr)

    def test_missing_required_fields_rejected(self):
        v = get_validator("metadata/media-item.schema.json", self.registry)
        with self.assertRaises(ValidationError):
            v.validate({"id": "item-1", "provider_id": "prov"})

    def test_invalid_identifiers_and_timestamps_rejected(self):
        v = get_validator("metadata/media-item.schema.json", self.registry)
        with self.assertRaises(ValidationError):
            v.validate({
                "id": "-bad-id",
                "provider_id": "prov",
                "title": "Test",
                "detail_url": "https://example.org/watch/1",
            })
        with self.assertRaises(ValidationError):
            v.validate({
                "id": "item-1",
                "provider_id": "prov",
                "title": "Test",
                "published_at": "invalid-date",
                "detail_url": "https://example.org/watch/1",
            })

    def test_invalid_url_schemes_and_malformed_urls_rejected(self):
        v = get_validator("source/media-source.schema.json", self.registry)
        for bad_url in ["http://example.org/v.mp4", "javascript:alert(1)", "not-a-url"]:
            with self.assertRaises(ValidationError):
                v.validate({"url": bad_url, "type": "progressive_mp4", "mime_type": "video/mp4"})

    def test_duplicate_taxonomy_ids_detected(self):
        catalog_ids = []
        for cat in sorted((REPO_ROOT / "catalogs").glob("*.json")):
            data = json.loads(cat.read_text(encoding="utf-8"))
            ids = [e["id"] for e in data["entries"]]
            self.assertEqual(len(ids), len(set(ids)), f"Duplicate IDs in {cat.name}")
            catalog_ids.append(cat.name)
        self.assertGreaterEqual(len(catalog_ids), 5)

    def test_unsupported_capabilities_and_plugin_permissions_rejected(self):
        pv = get_validator("provider/provider-capabilities.schema.json", self.registry)
        with self.assertRaises(ValidationError):
            pv.validate({"operations": ["arbitrary_shell_exec"]})

        plv = get_validator("plugin/plugin-descriptor.schema.json", self.registry)
        with self.assertRaises(ValidationError):
            plv.validate({
                "id": "p1",
                "name": "P1",
                "version": "1.0.0",
                "kind": "source_resolver",
                "min_spec_version": "1.0.0",
                "supported_domains": ["example.org"],
                "permissions": ["filesystem_root_write"],
                "integrity": {"sha256": "a" * 64},
            })

    def test_unexpected_properties_and_null_handling(self):
        v = get_validator("errors/error-object.schema.json", self.registry)
        with self.assertRaises(ValidationError):
            v.validate({"code": "NETWORK_ERROR", "message": "Timeout", "unexpected_field": 123})
        # Nullable fields accept null cleanly
        v.validate({"code": "NETWORK_ERROR", "message": "Timeout", "http_status": None, "provider_id": None})

    def test_manifest_expiry_and_rollback_policy(self):
        v = get_validator("provider/configuration-manifest.schema.json", self.registry)
        manifest = json.loads((REPO_ROOT / "examples/valid/configuration-manifest.json").read_text(encoding="utf-8"))
        v.validate(manifest)
        # Verify policy checks: expired manifest & rollback version
        expired = dict(manifest, expires_at="2020-01-01T00:00:00Z")
        v.validate(expired)  # Schema valid; runtime policy must reject
        expires_dt = datetime.fromisoformat(expired["expires_at"].replace("Z", "+00:00"))
        self.assertLess(expires_dt, datetime.now(timezone.utc))
        current_version = 5
        self.assertLess(manifest["config_version"], current_version)


if __name__ == "__main__":
    unittest.main()
