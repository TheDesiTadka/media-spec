# Architecture Analysis (`Mobile/` vs. UMS `v1.0.0`)

## 1. Strengths Identified in `Mobile/`
- **Clean Core Separation**: `:core-model`, `:core-security`, `:core-config`, and `:provider-engine` are pure JVM Kotlin modules without Android framework dependencies (except `:app`).
- **Cryptographic Config Trust**: `ConfigVerifier` + `Ed25519Verifier` + `ConfigValidator` + `ConfigCache` implement atomic writes, Ed25519 signature verification, anti-rollback `configVersion`, expiration checks, and automatic rollback to `last_known_good_config.json`.
- **Progressive Concurrent Search**: `ProviderEngine.searchFlow()` uses Kotlin `channelFlow` + per-provider `withTimeoutOrNull(15_000L)` to emit results immediately as each provider finishes.
- **Defense-in-Depth**: `UrlSecurityValidator` blocks SSRF ranges; `FileNameSanitizer` blocks path traversal and reserved Windows device names.

## 2. Architectural Gaps & Coupling in `Mobile/`
- **Monolithic `HtmlSelectorAdapter` & `AppContainer`**: Site-specific logic and 74 provider configs are compiled directly into Kotlin code.
- **Missing First-Class Subtitles, Audio Track Objects & DRM**: `VideoItem` only has `languages: List<String>`; `MediaSource` has `language: String = "Default"`, with no subtitle track schema or DRM declaration.
- **Duplicate/Ambiguous Fields**: `MediaSource` has both `url` and `streamUrl`; `VideoItem` carries `seasons` directly rather than separating `Series`.
- **Platform-Coupled Persistence & Playback**: `DownloadRecordEntity` (Room), `PreferenceStore` (DataStore), and `PlayerPlaybackState` (`Player.STATE_IDLE` from Media3) leak Android/ExoPlayer types into domain state.

## 3. UMS Architectural Resolution
UMS v1.0.0 extracts the pure domain contracts, normalizes naming to `snake_case`, removes Android/ExoPlayer/Room coupling, promotes `Subtitle`, `AudioTrack`, `DrmDeclaration`, `PlaybackRequest`, and `PluginDescriptor` to first-class JSON Schemas, and isolates vendor extensions behind `extensions`.
