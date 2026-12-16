# Guide: Implement a UMS-Compliant Client

Whether building an Android app, Flutter app, desktop app, or web portal, follow these steps:

## 1. Security & Trust Bootstrap
- Validate every URL (`base_url`, `detail_url`, `media_source.url`, `thumbnail_url`) using strict HTTPS + SSRF rules ([specification/security-model.md](../specification/security-model.md)).
- When loading remote `ConfigurationManifest` bundles, verify the Ed25519 signature, check `config_version >= local_config_version`, and reject expired manifests.

## 2. Progressive Multi-Provider Search
- Never block UI rendering on the slowest provider.
- Dispatch `SearchRequest` concurrently across providers advertising `"search"` in `capabilities.operations`.
- Apply a per-provider timeout (default `15000` ms) and emit `SearchResponse` events (`provider_result`, `provider_error`, `progress`, `completed`) incrementally.

## 3. Capability-Driven UI
- Show **Download** action only when the provider advertises `"download"` AND `item.download_availability == "authorized"` AND `source.can_download == true`.
- Select the best `MediaSource` matching `client_capabilities.supported_types` and `supported_drm`.
- Forward `source.headers_required` (e.g., `Referer`) to both the media player and download worker.

## 4. Safe Offline Downloads
- Sanitize `DownloadMetadata.sanitized_filename` to prevent path traversal and OS-reserved names.
- Track download state transitions: `queued -> downloading -> completed | paused | retrying | failed | cancelled | deleted`.
