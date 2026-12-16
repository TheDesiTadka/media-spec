# UMS Architecture

## 1. Layered System Model

UMS organizes a media application into five decoupled layers:

```text
+-------------------------------------------------------------------+
|  5. Client Presentation & Runtime (Android / iOS / Web / Desktop) |
+-------------------------------------------------------------------+
|  4. Playback & Download Execution (Player / Transfer Manager)     |
+-------------------------------------------------------------------+
|  3. Discovery, Search & Playlist Orchestration (Catalog / Queue)  |
+-------------------------------------------------------------------+
|  2. Provider & Plugin Runtime (Adapters + Sandboxed Resolvers)    |
+-------------------------------------------------------------------+
|  1. Security, Config & Trust Layer (Ed25519, SSRF, Rate Limits)   |
+-------------------------------------------------------------------+
```

## 2. Entity Relationship Model

- A **Configuration Manifest** (`configuration-manifest.schema.json`) is a signed, versioned bundle containing zero or more **Provider Manifests** (`provider-manifest.schema.json`) and optional administrative notices.
- Each **Provider** declares its **Capabilities** (`provider-capabilities.schema.json`), **Rate Limits**, **Health Status** (`provider-health.schema.json`), and **Supported Taxonomies**.
- A Provider exposes **Categories** (`category.schema.json`) and returns **Catalog Pages** (`catalog-page.schema.json`) containing **Media Items** (`media-item.schema.json`).
- **Search** operates via a **Search Request** (`search-request.schema.json`) and yields either a batched or progressive **Search Response** (`search-response.schema.json`) as providers complete concurrently.
- Selecting a playable item invokes a **Provider** or **Source Resolver Plugin** (`plugin-descriptor.schema.json`) to produce one or more **Media Source Descriptors** (`media-source.schema.json`) containing **Audio Tracks** (`audio-track.schema.json`), **Subtitles** (`subtitle.schema.json`), and optional **DRM Declarations**.
- The client pairs a selected `MediaSource` with its own **Client Playback Capabilities** inside a **Playback Request** (`playback-request.schema.json`), or—when `download_availability == "authorized"`—creates a **Download Metadata** record (`download-metadata.schema.json`).
- Multi-item playback uses a **Playlist** (`playlist.schema.json`) carrying an ordered list of items and navigation context.

## 3. Data Flow: Discovery to Playback

1. **Bootstrap & Trust**: Client fetches signed `ConfigurationManifest`, verifies Ed25519 signature, checks `schema_version`, `config_version` (anti-rollback), and `expires_at`.
2. **Capability Negotiation**: Client inspects each active Provider's `capabilities` and `taxonomies`.
3. **Catalog / Progressive Search**: Client dispatches parallel `SearchRequest`s or `CatalogPage` requests; providers emit results independently without blocking on the slowest source.
4. **Detail Resolution**: Client fetches full `MediaItem` metadata for a selected item.
5. **Source Resolution**: Client requests `MediaSource[]` from the provider or a sandboxed `HostResolverPlugin`.
6. **Playback / Download**: Client validates `MediaSource.url` against SSRF and HTTPS rules, negotiates format/DRM/headers, and hands off to the platform media engine or download manager.
