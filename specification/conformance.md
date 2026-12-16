# UMS Conformance Levels

Implementations MAY claim conformance to one of three progressive profiles:

## Level 1: Core Catalog & Metadata (`UMS-Core`)
An implementation MUST:
- Validate and emit `MediaItem`, `Category`, `CatalogPage`, `SearchRequest`, `SearchResponse`, and `ErrorObject` conforming to `schemas/v1.0.0/`.
- Support canonical `id` formatting, ISO 8601 UTC timestamps, and `taxonomy` ID-vs-label separation.
- Enforce HTTPS and SSRF rules on all external URLs.

## Level 2: Provider, Playback & Source Resolution (`UMS-Playback`)
Includes all Level 1 requirements, plus an implementation MUST:
- Support `ProviderManifest`, `ProviderCapabilities`, and `ProviderHealth`.
- Support `MediaSource`, `AudioTrack`, `Subtitle`, `DrmDeclaration`, and `PlaybackRequest` capability negotiation.
- Enforce `ConfigurationManifest` signature verification (Ed25519) and anti-rollback (`config_version`) when consuming remote manifests.

## Level 3: Full Ecosystem (`UMS-Full`)
Includes all Level 2 requirements, plus an implementation MUST:
- Support `PluginDescriptor` integrity verification and least-privilege domain scoping.
- Support `DownloadMetadata` state machine with filename sanitization and `Playlist` queue navigation.
- Support progressive/streaming search events (`SearchResponse` with `mode: "progressive"`).
