# Source Inventory (`Mobile/`)

**Source Root Analyzed:** `Mobile/` (TheDesiTadka Android project)  
**Inspection Method:** Direct directory enumeration (`Get-ChildItem`) excluding `build/`, `.gradle/`, `bin/`, and `.kotlin/`, followed by direct file inspection of core contracts, security, config, networking, provider engine, storage, player, download, and navigation modules.

## 1. Gradle Module Summary

`Mobile/settings.gradle.kts` (lines 24–29) declares 6 Gradle modules:
1. `:core-model` — 10 main Kotlin files, 1 unit test file
2. `:core-security` — 6 main Kotlin files, 4 unit test files
3. `:core-network` — 8 main Kotlin files, 5 unit test files
4. `:core-config` — 5 main Kotlin files, 2 unit test files
5. `:provider-engine` — 21 main Kotlin files, 25 unit test files
6. `:app` — 54 main Kotlin files, 10 unit test files, 1 instrumented test file, plus Android XML/drawable resources

## 2. Directly Inspected Source Files

| Module | File (relative to `Mobile/`) | Lines | Inspection Scope |
| :--- | :--- | :--- | :--- |
| Root | `settings.gradle.kts` | 1–30 | Full |
| Root | `build.gradle.kts` | 1–9 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/VideoItem.kt` | 1–134 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/MediaSource.kt` | 1–67 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/MediaResolutionResult.kt` | 1–112 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/ProviderInfo.kt` | 1–25 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/ProviderCapability.kt` | 1–25 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/ProviderManifest.kt` | 1–81 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/ContentCategoryDefinition.kt` | 1–97 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/StreamHubError.kt` | 1–11 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/AdminNotice.kt` | 1–23 | Full |
| `:core-model` | `core-model/src/main/java/com/thedesitadka/core/model/FutureExtensions.kt` | 1–123 | Full |
| `:core-security` | `core-security/src/main/java/com/thedesitadka/core/security/Ed25519Verifier.kt` | 1–63 | Full |
| `:core-security` | `core-security/src/main/java/com/thedesitadka/core/security/UrlSecurityValidator.kt` | 1–94 | Full |
| `:core-security` | `core-security/src/main/java/com/thedesitadka/core/security/FileNameSanitizer.kt` | 1–83 | Full |
| `:core-security` | `core-security/src/main/java/com/thedesitadka/core/security/IntegrityChecker.kt` | 1–61 | Full |
| `:core-security` | `core-security/src/main/java/com/thedesitadka/core/security/ApkIntegrityManager.kt` | 1–131 | Full |
| `:core-config` | `core-config/src/main/java/com/thedesitadka/core/config/ConfigValidator.kt` | 1–107 | Full |
| `:core-config` | `core-config/src/main/java/com/thedesitadka/core/config/ConfigVerifier.kt` | 1–81 | Full |
| `:core-config` | `core-config/src/main/java/com/thedesitadka/core/config/ConfigRepository.kt` | 1–129 | Full |
| `:core-config` | `core-config/src/main/java/com/thedesitadka/core/config/DomainResolver.kt` | 1–205 | Full |
| `:core-config` | `core-config/src/main/java/com/thedesitadka/core/config/ConfigCache.kt` | 1–129 | Full |
| `:core-network` | `core-network/src/main/java/com/thedesitadka/core/network/NetworkClient.kt` | 1–120 | Partial (header/cookie interceptor) |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/ProviderAdapter.kt` | 1–32 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/ProviderEngine.kt` | 1–285 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/ProviderHealthMonitor.kt` | 1–43 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/plugins/HostResolverPlugin.kt` | 1–20 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/plugins/HostResolverEngine.kt` | 1–115 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/adapters/EmbeddedPlayerAdapter.kt` | 1–44 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/adapters/JsonApiAdapter.kt` | 1–83 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/adapters/RssFeedAdapter.kt` | 1–134 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/adapters/WordPressRestAdapter.kt` | 1–125 | Full |
| `:provider-engine` | `provider-engine/src/main/java/com/thedesitadka/provider/adapters/HtmlSelectorAdapter.kt` | Indexed | Method index (`Select-String`) |
| `:app` | `app/build.gradle.kts` | 15–75 | Partial (SDK, version, lint, KSP) |
| `:app` | `app/src/main/java/com/thedesitadka/app/AppContainer.kt` | 1–120 + count | Partial (init, manifest count=74, v176) |
| `:app` | `app/src/main/java/com/thedesitadka/app/storage/entities.kt` | 1–59 | Full |
| `:app` | `app/src/main/java/com/thedesitadka/app/storage/daos.kt` | 1–81 | Full |
| `:app` | `app/src/main/java/com/thedesitadka/app/storage/AppDatabase.kt` | 1–53 | Full |
| `:app` | `app/src/main/java/com/thedesitadka/app/storage/PreferenceStore.kt` | 1–100 | Full |
| `:app` | `app/src/main/java/com/thedesitadka/app/navigation/Screen.kt` | 1–37 | Full |
| `:app` | `app/src/main/java/com/thedesitadka/app/navigation/PlaylistNavigationContext.kt` | 1–54 | Full |
| `:app` | `app/src/main/java/com/thedesitadka/app/media/PlayerPlaybackState.kt` | 1–33 | Full |
| `:app` | `app/src/main/java/com/thedesitadka/app/media/MediaPlayerManager.kt` | 1–120 | Partial (ExoPlayer init & listener) |
| `:app` | `app/src/main/java/com/thedesitadka/app/data/DashboardRepository.kt` | 1–120 | Partial (cache TTL, state flows) |
| `:app` | `app/src/main/java/com/thedesitadka/app/download/DownloadRepository.kt` | 1–120 | Partial (enqueue, duplicate guard) |
| `:app` | `app/src/main/java/com/thedesitadka/app/update/AppUpdateManager.kt` | 80–140 | Partial (release JSON parsing) |
