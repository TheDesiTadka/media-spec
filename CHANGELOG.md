# Changelog

All notable changes to the **Universal Media Specification (UMS)** (`media-spec`) will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-16

### Added
- Initial release of the platform-agnostic **Universal Media Specification (UMS) v1.0.0**.
- Complete JSON Schema Draft 2020-12 contract suite under `schemas/v1.0.0/` covering:
  - Common primitives, identifiers, localization, pagination, and extension namespaces
  - Catalog pages, search requests/responses, and category listings
  - Extensible taxonomies (content types, genres, languages, regions, media formats, qualities)
  - Provider manifests, capabilities, configuration, and health status
  - Plugin descriptors, permissions, and lifecycle contracts
  - Media metadata (`MediaItem` core media items)
  - Source descriptors, subtitles, audio tracks, and DRM declarations
  - Playback requests and capability negotiation
  - Download metadata and offline transfer state
  - Playlists and queue navigation contexts
  - Structured error objects with stable machine codes
- Reference taxonomy catalogs under `catalogs/`.
- Positive and negative validation fixtures under `examples/valid/` and `examples/invalid/`.
- Offline Python validation tooling under `tools/` (`validate_schemas.py`, `validate_examples.py`).
- Conceptual language mappings for Kotlin, Dart, TypeScript, Python, and Java under `mappings/`.
- Normative specification documents under `specification/` and developer guides under `guides/`.
- Forensic research and architecture reports derived from the `Mobile/` reference codebase under `research/` and `reports/`.
