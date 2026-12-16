# Capability Matrix: Verified vs. Proposed vs. Unsupported

| Capability / Concept | Status in `Mobile/` | Evidence (`Mobile/` Path) | Status in UMS `v1.0.0` |
| :--- | :--- | :--- | :--- |
| Media Item (`VideoItem` -> `MediaItem`) | **Verified** | `core-model/.../VideoItem.kt:41-61` | **Standardized** (`media-item.schema.json`) |
| Movie Metadata (`release_year`, `cast`, `directors`) | **Partial** (only `metadata` map) | `core-model/.../VideoItem.kt:54` | **Proposed** (`movie.schema.json`) |
| Series / Season / Episode | **Verified** | `core-model/.../VideoItem.kt:21-38, 56-57` | **Excluded in v1.0.0** (removed per repository scope; proposed for optional extension) |
| Categories & Taxonomy Separation | **Partial** (hardcoded IDs in code) | `core-model/.../ContentCategoryDefinition.kt:16-95` | **Proposed** (`taxonomy/*.schema.json`, `catalogs/*.json`) |
| Paginated Catalog Feeds | **Verified** | `core-model/.../VideoItem.kt:64-69` | **Standardized** (`catalog-page.schema.json`) |
| Progressive Parallel Search | **Verified** | `provider-engine/.../ProviderEngine.kt:146-226` | **Standardized** (`search-request/response`) |
| Provider Manifest & Capabilities | **Verified** | `core-model/.../ProviderManifest.kt:20-37` | **Standardized** (`provider-manifest.schema.json`) |
| Provider Health Monitoring | **Verified** | `provider-engine/.../ProviderHealthMonitor.kt:7-43` | **Standardized** (`provider-health.schema.json`) |
| Signed Config & Anti-Rollback | **Verified** | `core-config/.../ConfigVerifier.kt`, `ConfigValidator.kt` | **Standardized** (`configuration-manifest.schema.json`) |
| Source Resolver Plugins | **Verified** (hardcoded Kotlin list) | `provider-engine/.../HostResolverEngine.kt:18-30` | **Proposed** (`plugin-descriptor.schema.json` w/ SHA-256 & perms) |
| Media Sources (HLS, DASH, MP4, WebM, Embed) | **Verified** | `core-model/.../MediaSource.kt:6-66` | **Standardized** (`media-source.schema.json`) |
| Subtitles & Multi-Audio Track Objects | **Absent** (`languages: List<String>` only) | `core-model/.../VideoItem.kt:58` | **Proposed** (`subtitle.schema.json`, `audio-track.schema.json`) |
| DRM System Declarations | **Absent** | — | **Proposed** (`media-source.schema.json#properties/drm`) |
| Playback Capability Negotiation | **Absent** | — | **Proposed** (`playback-request.schema.json`) |
| Offline Download State Machine | **Verified** (Room + WorkManager) | `app/.../storage/entities.kt:28-59` | **Standardized** (`download-metadata.schema.json`) |
| Playlist & Queue Navigation | **Verified** | `app/.../navigation/PlaylistNavigationContext.kt` | **Standardized** (`playlist.schema.json`) |
| Structured Error Codes | **Verified** (Kotlin `sealed class`) | `core-model/.../StreamHubError.kt:3-11` | **Standardized** (`error-object.schema.json`) |
| Torrent / Seedr Integration | **Unsupported** (No-op/Mock stubs) | `core-model/.../FutureExtensions.kt:24-83` | **Excluded** from UMS v1.0.0 |
| Proxy / Anti-Bot / Cloudflare Bypass | **Verified** (App-specific) | `core-network/.../NetworkClient.kt`, `DomainResolver.kt` | **Excluded** (non-normative; lawful APIs only) |
