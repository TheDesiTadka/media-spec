# End-to-End Developer Guide (10-Step Integration)

This guide walks through all 10 steps to adopt and implement **Universal Media Specification (`media-spec` v1.0.0)** in an independent client or service.

## 1. Obtain the Specification
Clone the repository or fetch schemas directly from GitHub Raw:
```bash
git clone https://github.com/TheDesiTadka/media-spec.git
cd media-spec
pip install jsonschema
```

## 2. Validate a Manifest
Validate your `configuration-manifest.json` against `schemas/v1.0.0/provider/configuration-manifest.schema.json` using `Draft202012Validator` with `FormatChecker()` enabled (see [tools/validate_examples.py](../tools/validate_examples.py)). Also verify Ed25519 signature, monotonic `config_version`, and `expires_at`.

## 3. Register a Provider
Each entry in `manifest.providers` conforms to `provider-manifest.schema.json`. Check `enabled == true`, validate `base_url` and `mirror_domains` against [specification/security-model.md](../specification/security-model.md), and instantiate the adapter (`json_api`, `wordpress_rest`, `rss`, `html_selector`, `embedded_player`, or `plugin`).

## 4. Browse Categories
Read `manifest.categories` sorted by `sort_order` (filtering `enabled == true`). For each category tab, resolve its `provider_ids` (or all enabled providers when `id == "all"`), and call `getCategories()` / `getCategoryFeed()` on providers advertising `"category"` in `capabilities.operations`.

## 5. Search Media
Dispatch a `SearchRequest` (`search-request.schema.json`) concurrently across all active providers advertising `"search"`, applying per-provider `search_config` (`method`, `query_encoding`, `min_query_length`, `sort_options`, `filters`) and `timeout_ms`. Stream `SearchResponse` events (`provider_result`, `provider_error`, `progress`, `completed`) progressively.

## 6. Fetch Details & Episodic/Related Items
When an item is selected, invoke `getDetails()` (and `getRelatedContent()` if `"related"` is supported). Note: in UMS `v1.0.0`, standalone `MediaItem` (`media-item.schema.json`) is the core contract; episodic `series`/`season`/`episode` schemas are intentionally excluded from `v1.0.0` core and documented as optional future extensions.

## 7. Resolve Authorized Playback Sources
Invoke `getPlayableMedia()` (or a domain-scoped `PluginDescriptor` whose `supported_domains` matches and `integrity.sha256` passes). Normalize results into `MediaSource` descriptors (`hls`, `dash`, `progressive_mp4`, `webm`, `audio`, `embedded_web`) with `headers_required`, `expires_at`, `audio_tracks`, `subtitles`, and optional `drm` declarations.

## 8. Negotiate Player Capabilities
Construct a `PlaybackRequest` (`playback-request.schema.json`) matching `source.type` and `source.drm.system` against `client_capabilities.supported_types` and `supported_drm`. Reject unsupported DRM or expired URLs before initializing the platform player.

## 9. Handle Subtitles & Offline Downloads
- **Subtitles**: Pass `source.subtitles` (`vtt`, `srt`, `ass`, `ssa`, `ttml`) and `preferred_subtitle_language` to the player's track selector, forwarding `subtitle.headers_required` if present.
- **Downloads**: Only allow downloads when provider has `"download"` capability, `item.download_availability == "authorized"`, and `source.can_download == true`. Sanitize `sanitized_filename` (`download-metadata.schema.json`) and track state (`queued -> downloading -> completed/paused/failed`).

## 10. Implement an Independent Compliant Client
Pass all checks in [specification/conformance.md](../specification/conformance.md), validate all URLs against SSRF (including DNS rebinding and `3xx` redirects), never embed DRM-bypass or anti-bot circumvention logic, and run `python -m unittest discover -s tests/schema-validation -v` in CI.
