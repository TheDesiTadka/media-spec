# Migration Guide: From TheDesiTadka (`Mobile/`) to UMS v1.0.0

This guide maps verified structures in `Mobile/` to their platform-agnostic UMS v1.0.0 counterparts.

## 1. Model Field Mapping

| `Mobile/core-model` (`camelCase`) | UMS `v1.0.0` (`snake_case`) | Notes |
| :--- | :--- | :--- |
| `VideoItem` | `MediaItem` (`media-item.schema.json`) | Adds `content_type`, `localized_titles`, `extensions`; excludes movie/series-specific hierarchies in UMS v1.0.0. |
| `MediaSource` | `MediaSource` (`media-source.schema.json`) | Removes duplicate `streamUrl` alias of `url`; adds `audio_tracks`, `subtitles`, `drm`; converts `expiresAt` epoch ms to ISO 8601 UTC. |
| `ProviderConfig` | `ProviderManifest` (`provider-manifest.schema.json`) | Separates `capabilities` into structured `ProviderCapabilities`; renames `domains` -> `mirror_domains`; removes internal `useProxy`. |
| `ProviderManifest` | `ConfigurationManifest` (`configuration-manifest.schema.json`) | Changes `schemaVersion: Int` -> `schema_version: SemVer`; converts `generatedAt`/`expiresAt` to ISO 8601 UTC. |
| `StreamHubError` | `ErrorObject` (`error-object.schema.json`) | Standardizes sealed Kotlin hierarchy into 12 stable string error codes. |
| `HostResolverPlugin` | `PluginDescriptor` (`plugin-descriptor.schema.json`) | Adds declarative `permissions`, `integrity.sha256`, `min_spec_version`, and `lifecycle_hooks`. |
| `DownloadRecordEntity` | `DownloadMetadata` (`download-metadata.schema.json`) | Decouples from Room `@Entity`; adds explicit `sanitized_filename` and `download_type`. |
| `PlaylistNavigationContext` | `Playlist` (`playlist.schema.json`) | Combines navigation context with ordered `items`, `current_index`, `shuffle`, and `repeat_mode`. |

## 2. Key Architectural Cleanups

1. **Deduplicate `MediaSource.url` / `streamUrl`**: UMS uses `url` as the single canonical stream URI.
2. **Decouple `ContentCategoryDefinition.DEFAULT_CATEGORIES`**: UMS moves category/taxonomy catalogs into external `catalogs/*.json` files rather than hardcoding provider IDs in code.
