# Implementation Guide: End-to-End Request & Response Flows

## 1. End-to-End Flow: Discovery to Playback

### Step 1: Bootstrap `ConfigurationManifest`
Client loads `configuration-manifest.schema.json`-compliant bundle, verifies Ed25519 signature, checks `config_version`, and activates enabled `ProviderManifest` entries.

### Step 2: Progressive Search
Client sends a `SearchRequest`:
```json
{
  "query": "documentary",
  "content_types": ["movie", "video"],
  "page": 1,
  "page_size": 20,
  "mode": "progressive",
  "timeout_ms": 15000
}
```
Providers emit incremental `SearchResponse` events (`provider_result`, `progress`, `completed`).

### Step 3: Resolve Playable Media
Client invokes the provider (or `PluginDescriptor` matching `supported_domains`) to obtain `MediaSource` descriptors (`hls`, `dash`, `progressive_mp4`) with `audio_tracks`, `subtitles`, `headers_required`, and optional `drm`.

### Step 4: Capability Negotiation (`PlaybackRequest`)
Client pairs the chosen `MediaSource` with `client_capabilities` (`supported_types`, `supported_drm`, `max_resolution`) and passes it to the native player engine.
