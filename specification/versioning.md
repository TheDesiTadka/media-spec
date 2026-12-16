# Versioning Policy

## 1. Specification & Schema Versioning

UMS uses **Semantic Versioning 2.0.0** (`MAJOR.MINOR.PATCH`, e.g., `1.0.0`):

- **MAJOR** (`1.0.0 -> 2.0.0`): Breaking structural changes, removed required fields, or incompatible semantic shifts. Stored under a new schema directory (`schemas/v2.0.0/`).
- **MINOR** (`1.0.0 -> 1.1.0`): Backward-compatible additions (new optional properties, new schemas, new taxonomy entries).
- **PATCH** (`1.0.0 -> 1.0.1`): Documentation fixes, editorial clarifications, and non-breaking constraint bugfixes.

## 2. Configuration Manifest Versioning

Every `ConfigurationManifest` carries two distinct version numbers (informed by `Mobile/core-model/.../ProviderManifest.kt` and `ConfigValidator.kt`):

- `schema_version` (SemVer string, e.g., `"1.0.0"`): Identifies the UMS schema contract used by the manifest.
- `config_version` (strictly increasing integer `>= 1`): Monotonic revision counter for anti-rollback protection. Clients MUST reject incoming manifests where `incoming.config_version < current.config_version`.

## 3. Schema `$id` Convention

Every schema in UMS `v1.0.0` declares:
- `"$schema": "https://json-schema.org/draft/2020-12/schema"`
- `"$id": "https://raw.githubusercontent.com/TheDesiTadka/media-spec/v1.0.0/schemas/v1.0.0/<domain>/<filename>.schema.json"`

All `$ref` references between UMS schemas use relative paths (e.g., `../common/identifiers.schema.json`) so validators can resolve every schema locally without network access.
