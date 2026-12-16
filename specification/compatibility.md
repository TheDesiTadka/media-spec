# Compatibility Policy

## 1. Backward Compatibility Guarantees

Within a **MAJOR** schema version (e.g., `1.x.y`):

- **Additive Changes Only**: New optional fields, new enum values (when clients handle unknown values gracefully), and relaxed constraints MAY be added in `MINOR` releases (`1.1.0`).
- **No Breaking Removals**: Existing required fields MUST NOT be removed, renamed, or narrowed in type within `1.x.y`.
- **Unknown Field Tolerance**:
  - **Schemas** use `additionalProperties: false` on strict envelope objects while providing an explicit `extensions` object for forward-compatible vendor data.
  - **Clients** SHOULD ignore unknown fields in runtime deserializers (equivalent to `ignoreUnknownKeys = true`) unless operating in strict validation mode.

## 2. Deprecation Policy

1. A field, capability, or taxonomy ID MUST be marked `deprecated: true` in documentation and schema metadata (`"deprecated": true` in JSON Schema Draft 2020-12) for at least one `MINOR` release before removal in the next `MAJOR` release.
2. Deprecated fields MUST include a `x-deprecation-note` or description explaining the replacement field and target removal version.
3. Providers SHOULD emit both the deprecated field and its replacement during the deprecation window when feasible.

## 3. Capability Negotiation

Clients MUST NOT assume all Providers support all operations. Before invoking an operation (`search`, `category_feed`, `download`, `subtitles`), a client MUST check the Provider's `capabilities` list and fall back gracefully (e.g., disabling download UI when `download` is absent or `download_availability == "not_supported"`).
