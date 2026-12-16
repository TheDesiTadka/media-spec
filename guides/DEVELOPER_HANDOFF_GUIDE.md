# Developer Handoff Guide: Building a Media Streaming App with `media-spec`

This guide is a complete technical handoff for any developer building a **mobile (Android / iOS / Flutter), desktop (Windows / macOS / Linux), web, or Smart TV** media streaming application powered by the **Universal Media Specification (`media-spec` v1.0.0)** hosted on GitHub.

---

## 1. GitHub Resources & Endpoints

- **Specification Repository**: `https://github.com/TheDesiTadka/media-spec`
- **Raw Schema Base (`v1.0.0`)**:
  `https://raw.githubusercontent.com/TheDesiTadka/media-spec/main/schemas/v1.0.0/`
- **Raw Taxonomy Catalogs**:
  - `https://raw.githubusercontent.com/TheDesiTadka/media-spec/main/catalogs/content-types.json`
  - `https://raw.githubusercontent.com/TheDesiTadka/media-spec/main/catalogs/languages.json`
  - `https://raw.githubusercontent.com/TheDesiTadka/media-spec/main/catalogs/regions.json`
  - `https://raw.githubusercontent.com/TheDesiTadka/media-spec/main/catalogs/media-formats.json`
  - `https://raw.githubusercontent.com/TheDesiTadka/media-spec/main/catalogs/qualities.json`

> **Best Practice**: Bundle a fallback copy of your `configuration-manifest.json` and `catalogs/*.json` inside your app binary so the app works offline or on first launch if GitHub is temporarily unreachable, then sync updates in the background.

---

## 2. Single-Category Screen UX & Data Flow (e.g., Loading One Category on a Screen)

When a client opens a single category screen (for example, `desi_panu` or any selected category from `manifest.categories`), the recommended streaming app flow is:

1. **Hero / Featured Section (Top)**:
   - Displays featured items collected from providers in that category where `provider.presentation.featured_in_hero == true`.
   - Renders high-resolution backdrop/thumbnail (`thumbnail_url` / `poster_url`) with quick **Play** and **Details** actions.
2. **Horizontal Site Selector Bar (Below Hero)**:
   - Renders a horizontal scrollable row of site buttons: `[All]` + one button per enabled provider in `category.provider_ids` (e.g., `provider.name` + `provider.icon_url`).
3. **Parallel All-Site Loading (`[All]` Selected)**:
   - Launches concurrent `getHomeFeed(page = start_page)` requests across **all** providers in that category in parallel (bounded concurrency, e.g. 4–6 workers, per-provider timeout `15000ms`).
   - Streams items into the UI grid **as soon as each provider responds** (progressive rendering — never wait for the slowest site).
4. **Specific Site Selection (Clicking Any Site Button)**:
   - Switches the feed to that single provider (`getHomeFeed` / `getCategoryFeed`) using that provider's own `presentation` (`orientation`, `poster_aspect_ratio`, `poster_size`), `pagination` (`mode`, `start_page`, `supports_infinite_scroll`), and `search_config`.
   - Scrolling to the bottom triggers **Infinite Scroll** by requesting `page + 1` (or `next_cursor`) whenever `pagination.has_next_page == true`.
5. **Item Click -> Details & Playback**:
   - **Details Screen**: Calls `getDetails()` to display full title, description, tags, duration, related items (`getRelatedContent()`), quality/format switches, and download button (when authorized).
   - **Player Screen**: Calls `getPlayableMedia()` to resolve `MediaSource[]`, applies `playback_config` (`requires_referer`, `requires_origin`, `default_quality`), and starts playback with live quality/format switching.

---

## 3. Per-Provider Configuration Library (Handling Heterogeneous Sites)

Because every site differs in how content is fetched, paginated, searched, rendered, and played, `provider-manifest.schema.json` provides dedicated per-provider configuration blocks:

| Block | Purpose & What Differs Per Provider |
| :--- | :--- |
| `adapter` & `plugin_id` | Content grabbing mechanism (`html_selector`, `json_api`, `wordpress_rest`, `rss`, `embedded_player`, `plugin`). |
| `navigation` & `api_config` | Site-specific URL templates (`home`, `search`, `page`, `categories`, `category_page`) or REST endpoints + custom headers. |
| `selectors` | Site-specific CSS selectors for listing cards, thumbnails (`thumbnail_attr`), detail pages, player embeds, and related items. |
| `pagination` | `mode` (`page_number`, `cursor`, `offset`, `none`), `start_page` (`0` or `1`), `page_size`, `page_param`, `next_page_selector`, and `supports_infinite_scroll`. |
| `search_config` | `method` (`GET`/`POST`), `query_encoding` (`form_url`, `path_slug`, `raw`), `min_query_length`, `search_page_template`, `sort_options`, and `filters`. |
| `presentation` | `orientation` (`landscape`, `portrait`, `square`), `poster_aspect_ratio` (`16:9`, `4:3`, `2:3`, `3:4`, `1:1`), `poster_size` (`compact`, `medium`, `large`), and `featured_in_hero`. |
| `playback_config` | `supports_quality_switch`, `supports_format_switch`, `default_quality`, `preferred_formats`, `requires_referer`, `requires_origin`. |
| `download_config` | `enabled`, `supported_download_types` (`direct_http`, `hls_offline`, `dash_offline`), `preferred_format`. |

---

## 2. High-Level App Architecture

Your application should implement 5 cleanly separated layers:

```text
+-----------------------------------------------------------------------+
| 5. UI Layer (Home Feed, Categories, Search, Details, Player, Downloads) |
+-----------------------------------------------------------------------+
| 4. Playback & Transfer Layer (ExoPlayer / AVPlayer / HLS.js / Downloader)|
+-----------------------------------------------------------------------+
| 3. Orchestration Layer (Dashboard Cache, Progressive Search, Queue)   |
+-----------------------------------------------------------------------+
| 2. Provider & Plugin Runtime (Adapters + Domain-Scoped Resolvers)     |
+-----------------------------------------------------------------------+
| 1. Config & Security Layer (GitHub Sync, Ed25519, SSRF, Sanitizer)    |
+-----------------------------------------------------------------------+
```

---

## 3. Step-by-Step Implementation

### Step 1: Fetch, Verify & Cache the GitHub Configuration Manifest

Your app MUST treat the remote GitHub JSON configuration as the **single source of truth** for tabs, providers, endpoints, selectors, and maintenance/update notices — so you can add, disable, or fix providers from GitHub without rebuilding the app.

1. **Fetch** your hosted `configuration-manifest.json` from GitHub Raw / Releases (e.g., `https://raw.githubusercontent.com/<org>/<repo>/main/config/configuration-manifest.json`).
2. **Validate Structure** against [configuration-manifest.schema.json](../schemas/v1.0.0/provider/configuration-manifest.schema.json).
3. **Verify Signature (Recommended for Production)**:
   If using a signed envelope (`signature.algorithm == "ed25519"`), verify the Base64 Ed25519 signature against your app's pinned public key before trusting the payload.
4. **Enforce Anti-Rollback & Expiry**:
   - Reject if `incoming.config_version < local.config_version`.
   - Reject if `expires_at` is in the past.
   - Check `minimum_client_version` and `force_update` to prompt in-app updates when required.
   - Handle `maintenance_mode` and optional `admin_notice` (respecting `dismissible` and `show_once`).
5. **Atomic Cache & Rollback**:
   Write the verified config to a temporary file first, then atomically replace `current_config.json` while keeping `last_known_good_config.json` for automatic fallback if a future sync fails.

#### Dynamic Tabs & Category-to-Provider Mapping

Do **not** hardcode dashboard tabs or site lists in app code. Read `manifest.categories` (sorted by `sort_order`, filtered by `enabled == true`) directly from the GitHub config:

- If `category.provider_ids` is non-empty (e.g., `desi_panu`, `english_panu`, `tube_site`, `premium_content`), that tab loads and aggregates **only** the enabled providers matching those IDs.
- If `category.id == "all"` (or `provider_ids` is empty), load all enabled providers.
- If `category.id == "downloadable"`, filter items where `download_availability == "authorized"`.

See the complete multi-tab manifest template at [examples/valid/tabbed-configuration-manifest.json](../examples/valid/tabbed-configuration-manifest.json) (includes `all`, `desi_panu`, `english_panu`, `tube_site`, `premium_content`, and `downloadable` tabs plus `html_selector`, `json_api`, and `rss` provider configs).

#### Minimal Valid `ConfigurationManifest` Example
```json
{
  "schema_version": "1.0.0",
  "config_version": 1,
  "generated_at": "2026-12-16T07:30:00Z",
  "expires_at": "2027-01-16T07:30:00Z",
  "minimum_client_version": "1.0.0",
  "force_update": false,
  "maintenance_mode": false,
  "categories": [
    {
      "id": "documentary",
      "name": "Documentaries",
      "provider_ids": ["open_cinema_archive"]
    }
  ],
  "providers": [
    {
      "id": "open_cinema_archive",
      "name": "Open Cinema Archive",
      "enabled": true,
      "base_url": "https://archive.example.org",
      "adapter": "json_api",
      "capabilities": {
        "operations": ["home", "category", "search", "details", "stream", "download"],
        "supported_content_types": ["video", "live_stream"],
        "supported_formats": ["hls", "progressive_mp4"],
        "auth_mode": "none",
        "supports_progressive_search": true
      },
      "api_config": {
        "posts_endpoint": "/api/v1/items",
        "search_endpoint": "/api/v1/search?q={query}&page={page}",
        "categories_endpoint": "/api/v1/categories"
      }
    }
  ]
}
```

---

### Step 2: Enforce Security Guardrails (Mandatory)

Before issuing any HTTP request or saving any downloaded file, implement the rules in [specification/security-model.md](../specification/security-model.md):

1. **URL & SSRF Validator**:
   - Allow `https://` only (reject `http://`, `file://`, `javascript:`, `data:`).
   - Block `localhost`, `127.0.0.1`, `::1`, `0.0.0.0`, RFC 1918 private subnets (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), link-local (`169.254.0.0/16`), CGNAT (`100.64.0.0/10`), cloud metadata (`169.254.169.254`), and `.local` / `.internal` / `.lan` / `.home` domains.
2. **Selector Safety**:
   - Reject CSS selectors containing `javascript:`, `<script`, `eval(`, `document.cookie`, `window.`, or `__proto__`.
3. **Download Filename Sanitization**:
   - Strip path traversal (`../`, `./`), OS-illegal characters (`\ / : * ? " < > |`), control chars, and Windows reserved names (`CON`, `PRN`, `AUX`, `NUL`, `COM1`-`COM9`, `LPT1`-`LPT9`). Keep filenames <= 80 characters.

---

### Step 3: Build the Provider Engine & Adapters

Every provider in `manifest.providers` (where `enabled == true`) is instantiated according to `provider.adapter`:

| Adapter | When to Use |
| :--- | :--- |
| `json_api` | Partner/first-party REST APIs returning JSON |
| `wordpress_rest` | Standard `/wp-json/wp/v2/` endpoints |
| `rss` | XML/RSS 2.0 feeds (`<item>`, `<enclosure>`, `<media:thumbnail>`) |
| `html_selector` | Authorized structured HTML pages using declarative CSS `selectors` |
| `embedded_player` | Authorized web player iframe fallback |
| `plugin` | Delegates to a verified [PluginDescriptor](../schemas/v1.0.0/plugin/plugin-descriptor.schema.json) |

#### Standard Provider Interface
```text
getCategories()                        -> Result<List<Category>>
getHomeFeed(page = 1)                  -> Result<CatalogPage>
getCategoryFeed(categoryId, page = 1)  -> Result<CatalogPage>
search(query, filters, page = 1)       -> Result<CatalogPage>
getDetails(itemId, detailUrl)          -> Result<MediaItem>
getPlayableMedia(itemId, detailUrl)    -> Result<List<MediaSource>>
getRelatedContent(itemId, detailUrl)   -> Result<List<MediaItem>>
```

- **Health Tracking**: Track per-provider errors (`enabled` -> `degraded` -> `unavailable` -> `parser_error`) using [provider-health.schema.json](../schemas/v1.0.0/provider/provider-health.schema.json).
- **Mirror Failover**: If `base_url` fails health checks, test `mirror_domains` in order (only domains explicitly listed in the signed manifest).

---

### Step 4: Implement Dashboard & Multi-Threaded Progressive Search

1. **Dashboard Aggregation**:
   - Group providers by `manifest.categories` (e.g., matching `category.provider_ids`).
   - Use bounded concurrency (e.g., max 4 concurrent provider requests) and a 10-minute in-memory cache so the home screen opens instantly.
2. **Progressive Parallel Search** (do **not** wait for all providers before rendering):
   - Filter active providers that declare `"search"` in `capabilities.operations`.
   - Launch one concurrent task/coroutine/worker per provider with a per-provider timeout (default `15000` ms).
   - As each provider finishes, emit a [SearchResponse](../schemas/v1.0.0/catalog/search-response.schema.json) event (`provider_result`, `provider_error`, `progress`, `completed`) directly to the UI stream so results appear immediately.

---

### Step 5: Details, Source Resolution & Playback

1. When a user taps a [MediaItem](../schemas/v1.0.0/metadata/media-item.schema.json):
   - Fetch `getDetails()` (if needed) and `getPlayableMedia()`.
   - If the provider returns an external host embed URL, route it through a domain-scoped **Source Resolver Plugin** whose `supported_domains` matches the host and whose `integrity.sha256` is verified.
2. **Inspect the Returned [MediaSource](../schemas/v1.0.0/source/media-source.schema.json) List**:
   - `type`: `hls` (`.m3u8`), `dash` (`.mpd`), `progressive_mp4`, `webm`, `audio`, or `embedded_web`.
   - `quality` / `resolution`: Offer quality selection (`auto`, `1080p`, `720p`, `480p`, etc.).
   - `audio_tracks` & `subtitles`: Expose language/track selectors when present.
   - `headers_required`: **Critical** — forward `Referer`, `Origin`, or custom headers from `headers_required` to **both** your media player HTTP data source and your download worker.
   - `drm`: Check `drm.system` (`none`, `widevine`, `fairplay`, `playready`, `clearkey`) and `license_url` before initializing playback.
3. **Capability Negotiation ([PlaybackRequest](../schemas/v1.0.0/playback/playback-request.schema.json))**:
   Match `MediaSource.type` and `drm.system` against your client's `supported_types` and `supported_drm`.
4. **Queue / Next-Previous Playback ([Playlist](../schemas/v1.0.0/playlist/playlist.schema.json))**:
   Maintain `items`, `current_index`, `shuffle`, and `repeat_mode` (`none`, `one`, `all`).

---

### Step 6: Offline Downloads (When Authorized)

Only enable download UI when:
- Provider declares `"download"` in `capabilities.operations`, **AND**
- `mediaItem.download_availability == "authorized"`, **AND**
- `mediaSource.can_download == true`.

Track transfers using [download-metadata.schema.json](../schemas/v1.0.0/download/download-metadata.schema.json):
- `status`: `queued` -> `downloading` -> `completed` | `paused` | `retrying` | `failed` | `cancelled` | `deleted`.
- Support `direct_http` (range-resumable MP4) and `hls_offline` (playlist + segment download forwarding `headers_required`).

---

### Step 7: Structured Error Handling

Normalize all network, config, parser, playback, download, and security failures into [error-object.schema.json](../schemas/v1.0.0/errors/error-object.schema.json) using the 12 standard codes (`NETWORK_ERROR`, `CONFIGURATION_ERROR`, `PROVIDER_UNAVAILABLE`, `PARSING_ERROR`, `PLAYBACK_ERROR`, `DOWNLOAD_ERROR`, `SECURITY_ERROR`, `RATE_LIMITED`, `AUTH_REQUIRED`, `NOT_FOUND`, `UNSUPPORTED_CAPABILITY`, `VALIDATION_ERROR`).

---

## 4. Language-Specific Mapping Guides

- **Android / Kotlin**: [mappings/kotlin.md](../mappings/kotlin.md)
- **Flutter / Dart**: [mappings/dart.md](../mappings/dart.md)
- **Web / Node / TypeScript**: [mappings/typescript.md](../mappings/typescript.md)
- **Backend / CLI / Python**: [mappings/python.md](../mappings/python.md)
- **JVM / Java**: [mappings/java.md](../mappings/java.md)

---

## 5. Validate Your Configs & Payloads Locally

Before deploying any new `configuration-manifest.json` or provider output, validate against the repository tools:

```bash
git clone https://github.com/TheDesiTadka/media-spec.git
cd media-spec
pip install jsonschema
python tools/validate_schemas.py
python tools/validate_examples.py
python -m unittest discover -s tests/schema-validation -v
```
