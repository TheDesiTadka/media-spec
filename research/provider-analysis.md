# Provider & Adapter Analysis (`Mobile/`)

## 1. Adapter Strategies Verified in `ProviderEngine.kt`

`ProviderEngine.createAdapter()` (`Mobile/provider-engine/.../ProviderEngine.kt:275-284`) dispatches 5 concrete adapter strategies:
1. `html_selector` -> `HtmlSelectorAdapter(config, domainResolver)`
2. `wordpress_rest` -> `WordPressRestAdapter(config)`
3. `rss` -> `RssFeedAdapter(config)`
4. `json_api` -> `JsonApiAdapter(config)`
5. `embedded_player` -> `EmbeddedPlayerAdapter(config)`

## 2. Observations & Coupling Found

- **Fallback Coupling**: `WordPressRestAdapter` (`lines 83–93`), `RssFeedAdapter` (`lines 75–86`), `JsonApiAdapter` (`lines 78–82`), and `EmbeddedPlayerAdapter` (`lines 17–32`) all instantiate and delegate `getDetails`, `getPlayableMedia`, and `getRelatedContent` to `HtmlSelectorAdapter`.
- **`JsonApiAdapter` Search Stub**: `JsonApiAdapter.search()` (`line 76`) delegates directly to `getHomeFeed(page)` without applying `query`.
- **Site-Specific Branches in `HtmlSelectorAdapter`**: `HtmlSelectorAdapter.kt` (3,600+ lines) contains both generic CSS-selector parsing and site-specific resolution helpers (e.g., `resolveMovieNerdsMedia`, `resolveCineapseMedia`, `resolveNuVidMedia`, `resolveDrTuberMedia`, `resolveAyloMedia`, `resolveXhamsterMedia`, `resolveSpankBangMedia`, `resolveFreeonesMedia`).
- **Built-in Manifest Scale**: `AppContainer.kt` (`line 145`, `ProviderConfig(` count = 74) bundles 74 provider definitions at `configVersion = 176`.

## 3. How UMS Generalizes This

UMS v1.0.0:
1. Keeps the declarative adapter taxonomy (`json_api`, `wordpress_rest`, `rss`, `html_selector`, `embedded_player`) and adds `plugin` for isolated, sandboxed resolvers.
2. Excludes all 74 hardcoded third-party adult/scraping provider entries from `media-spec` (per Rule 7 & Rule 8).
3. Replaces site-specific Kotlin branches with declarative `api_config` endpoints (`details_endpoint`, `sources_endpoint`) or versioned `PluginDescriptor`s scoped to `supported_domains`.
