# Specification Design Report: UMS `v1.0.0`

## 1. Design Decisions
1. **JSON Schema Draft 2020-12 with Relative `$ref`**: Enables 100% offline validation using `jsonschema` + `referencing` in Python, `ajv` in Node/TS, or any Draft 2020-12 validator.
2. **Unified `snake_case` Wire Format**: Eliminates mixed Kotlin `camelCase` / JSON conventions and maps cleanly to all 5 target languages (`mappings/*.md`).
3. **Explicit Composition over God Objects**: Splits `VideoItem` into base `MediaItem`, `Movie`, `Series`, `Season`, and `Episode`; promotes `Subtitle`, `AudioTrack`, `DrmDeclaration`, and `PlaybackRequest` to dedicated schemas.
4. **Lawful & Least-Privilege Plugin Contract**: `PluginDescriptor` separates declarative metadata/permissions/integrity (`sha256`, `supported_domains`) from runtime execution, preventing unrestricted network or filesystem access.
5. **Extensible Taxonomy Catalogs**: `catalogs/*.json` decouple machine IDs from localized display labels, parent-child hierarchies, and aliases.
