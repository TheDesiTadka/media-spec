# Module Analysis (`Mobile/`)

## 1. `:core-model` (Pure Kotlin + `kotlinx.serialization`)
- **Platform Independence**: High. Contains no Android imports.
- **Verified Models**: `VideoItem`, `EpisodeItem`, `SeriesSeason`, `FeedPage`, `Category`, `MediaSource`, `MediaSourceType`, `DownloadType`, `PlaybackCapability`, `DownloadCapability`, `MediaResolutionResult`, `ProviderInfo`, `ContentPolicy`, `ProviderCapability`, `ProviderStatus`, `ProviderManifest`, `ProviderConfig`, `NavigationConfig`, `SelectorConfig`, `ApiConfig`, `SignedPayload`, `ContentCategoryDefinition`, `StreamHubError`, `AdminNotice`.
- **Interface-Only / Unimplemented Stubs**: `FutureExtensions.kt` defines `AlternativeMediaResolver` (`NoOpAlternativeMediaResolver`), `TorrentSearchProvider` (`UnsupportedTorrentSearchProvider`), `SeedrClient` (`MockSeedrClient`), and `ProxyProvider`/`ProxyHealthChecker`/`ProxySelector` interfaces.
- **Technical Debt Found**:
  - `VideoItem.kt` (lines 78–132) embeds domain-specific URL heuristics (`isCategoryUrl`) inside `:core-model`.
  - `ContentCategoryDefinition.kt` (lines 16–95) hardcodes 74 provider IDs in `DEFAULT_CATEGORIES`.
  - `MediaSource.kt` (lines 43, 50) duplicates `url` and `streamUrl`.

## 2. `:core-security` (Pure Kotlin + BouncyCastle)
- **Verified Capabilities**:
  - `Ed25519Verifier.kt`: Verifies RFC 8032 Ed25519 signatures (32-byte raw or 44-byte X.509 SPKI public key, 64-byte signature).
  - `UrlSecurityValidator.kt`: Enforces `https://` only and blocks loopback, RFC 1918, link-local, CGNAT `100.64.0.0/10`, cloud metadata `169.254.169.254`, and local TLDs.
  - `FileNameSanitizer.kt`: Normalizes NFKD Unicode, strips illegal/traversal chars, guards Windows reserved names (`CON`..`LPT9`), caps at 60 chars.
  - `ApkIntegrityManager.kt` & `IntegrityChecker.kt`: Non-destructive package/cert/root checks.

## 3. `:core-config` (Kotlin + Coroutines)
- **Verified Capabilities**:
  - `ConfigVerifier.kt`: Decodes `SignedPayload`, checks Ed25519 signature, decodes `ProviderManifest`, invokes `ConfigValidator.validate()`.
  - `ConfigValidator.kt`: Enforces `schemaVersion >= 1`, anti-rollback `configVersion >= currentVersion`, expiration `expiresAt`, `minimumAppVersion` when `forceUpdate == true`, allowed adapters (`html_selector`, `wordpress_rest`, `rss`, `json_api`, `embedded_player`), SSRF URL checks, and forbids script patterns in selectors.
  - `ConfigCache.kt`: Atomic temp-file write + rotation (`current_config.json`, `previous_config.json`, `last_known_good_config.json`) + rollback.
  - `DomainResolver.kt`: Per-provider `Mutex`, 24-hour TTL cache, `isDomainAllowed` anti-collision check, parking/block page marker detection.

## 4. `:core-network` (OkHttp + Custom DNS)
- **Verified Capabilities**: `NetworkClient.kt` configures OkHttp (`maxRequests = 128`, `maxRequestsPerHost = 10`, 15s/20s timeouts, `SmartBypassDns`, `CookieProvider` bridge, 5 MB ceiling `MAX_RESPONSE_BYTES`).

## 5. `:provider-engine` (Kotlin + Jsoup + Coroutines)
- **Verified Capabilities**:
  - `ProviderEngine.kt`: Dynamic manifest sync (`updateFromManifest`), `ProviderHealthMonitor` integration, and `searchFlow()` launching parallel coroutines per search-capable adapter with 15s `withTimeoutOrNull` and emitting `SearchEvent` (`ProviderResult`, `ProviderError`, `Progress`, `Completed`).
  - `ProviderHealthMonitor.kt`: Tracks consecutive errors (`>= 2` -> `DEGRADED`, `>= 5` -> `UNAVAILABLE`, parser flag -> `PARSER_ERROR`).
  - `HostResolverEngine.kt`: Registers 10 built-in `HostResolverPlugin` implementations (`Vixeo`, `Firestream`, `Luluvdo`, `Mydaddy`, `Streamoupload`, `Playmate`, `Uqload`, `Mixdrop`, `Vidara`, `Upns`) and scans `iframe`, `meta`, and `a[href]` tags.
  - Adapters: `HtmlSelectorAdapter`, `WordPressRestAdapter`, `RssFeedAdapter`, `JsonApiAdapter`, `EmbeddedPlayerAdapter`.

## 6. `:app` (Android / Jetpack Compose / Room / WorkManager / Media3)
- **Platform-Coupled Components**: `AppDatabase` (Room), `PreferenceStore` (DataStore), `MediaPlayerManager` (Media3 ExoPlayer), `DownloadRepository` / `DownloadWorker` (WorkManager), Compose UI screens, `AppUpdateManager` (GitHub Releases APK download & SHA-256 verification), `AdWebView` / monetization adapters.
