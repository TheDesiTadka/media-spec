# Schema Coverage Report (`schemas/v1.0.0/`)

**Total Schemas:** `23` | **Draft:** JSON Schema Draft 2020-12 | **Catalogs:** `5` | **Valid Fixtures:** `15` | **Invalid Fixtures:** `12`

| Schema Path | `$id` Updated | Local `$ref`s | Strict Object (`additionalProperties` / `unevaluatedProperties`) | Direct Fixture Coverage |
| :--- | :--- | :--- | :--- | :--- |
| `common/identifiers.schema.json` | Yes | None | `$defs` library | Indirect (all schemas) |
| `common/primitives.schema.json` | Yes | None | `$defs` library | Indirect (all schemas) |
| `common/pagination.schema.json` | Yes | None | `additionalProperties: false` | `catalog-page.json` |
| `taxonomy/taxonomy-entry.schema.json` | Yes | `identifiers`, `primitives` | `additionalProperties: false` | `catalogs/*.json` |
| `taxonomy/taxonomy-catalog.schema.json` | Yes | `identifiers`, `taxonomy-entry`, `primitives` | `additionalProperties: false` | `catalogs/*.json` (5) |
| `taxonomy/taxonomy-ref.schema.json` | Yes | `identifiers` | `additionalProperties: false` | `media-item.json` |
| `errors/error-object.schema.json` | Yes | `identifiers`, `primitives` | `additionalProperties: false` | `error-object.json` + invalid + unittest |
| `metadata/media-item.schema.json` | Yes | `identifiers`, `primitives`, `taxonomy-ref` | `unevaluatedProperties: false` | `media-item.json` + 2 invalid + unittest |
| `catalog/category.schema.json` | Yes | `identifiers`, `primitives` | `additionalProperties: false` | `category.json` |
| `catalog/catalog-page.schema.json` | Yes | `identifiers`, `media-item`, `pagination`, `primitives` | `additionalProperties: false` | `catalog-page.json` |
| `catalog/search-request.schema.json` | Yes | `identifiers`, `primitives` | `additionalProperties: false` | `search-request.json` + invalid |
| `catalog/search-response.schema.json` | Yes | `identifiers`, `media-item`, `pagination`, `error-object`, `primitives` | `additionalProperties: false` | `search-response.json` |
| `provider/provider-capabilities.schema.json` | Yes | `primitives` | `additionalProperties: false` | `provider-manifest.json` + unittest |
| `provider/provider-manifest.schema.json` | Yes | `identifiers`, `provider-capabilities`, `primitives` | `additionalProperties: false` | `provider-manifest.json` + invalid |
| `provider/provider-health.schema.json` | Yes | `identifiers`, `primitives`, `error-object` | `additionalProperties: false` | `provider-health.json` + invalid |
| `provider/configuration-manifest.schema.json` | Yes | `identifiers`, `primitives`, `category`, `provider-manifest` | `additionalProperties: false` | `configuration-manifest.json` + `tabbed-*` + invalid |
| `plugin/plugin-descriptor.schema.json` | Yes | `identifiers`, `primitives` | `additionalProperties: false` | `plugin-descriptor.json` + invalid + unittest |
| `source/audio-track.schema.json` | Yes | `identifiers`, `primitives` | `additionalProperties: false` | `media-source.json` |
| `source/subtitle.schema.json` | Yes | `identifiers`, `primitives` | `additionalProperties: false` | `media-source.json` |
| `source/media-source.schema.json` | Yes | `identifiers`, `primitives`, `audio-track`, `subtitle` | `additionalProperties: false` | `media-source.json` + invalid + unittest |
| `playback/playback-request.schema.json` | Yes | `identifiers`, `media-source`, `primitives` | `additionalProperties: false` | `playback-request.json` + invalid |
| `download/download-metadata.schema.json` | Yes | `identifiers`, `primitives`, `error-object` | `additionalProperties: false` | `download-metadata.json` + invalid |
| `playlist/playlist.schema.json` | Yes | `identifiers`, `media-item`, `primitives` | `additionalProperties: false` | `playlist.json` + invalid |
