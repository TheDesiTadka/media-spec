# Evidence Index (`Mobile/`)

Every factual claim about `Mobile/` in `media-spec` is anchored to inspected source files:

- **Module layout**: `Mobile/settings.gradle.kts:24-29`
- **Root plugins**: `Mobile/build.gradle.kts:1-9`
- **App version & SDK**: `Mobile/app/build.gradle.kts:15-18` (`minSdk=26`, `targetSdk=35`, `versionCode=25`, `versionName="1.3.1"`)
- **Core media models**: `Mobile/core-model/src/main/java/com/thedesitadka/core/model/VideoItem.kt:6-132`
- **Media source & resolution**: `Mobile/core-model/src/main/java/com/thedesitadka/core/model/MediaSource.kt:6-66`, `MediaResolutionResult.kt:6-112`
- **Provider manifest & capabilities**: `Mobile/core-model/src/main/java/com/thedesitadka/core/model/ProviderManifest.kt:6-81`, `ProviderCapability.kt:6-25`, `ProviderInfo.kt:6-25`
- **Hardcoded category definitions**: `Mobile/core-model/src/main/java/com/thedesitadka/core/model/ContentCategoryDefinition.kt:6-97`
- **Error hierarchy**: `Mobile/core-model/src/main/java/com/thedesitadka/core/model/StreamHubError.kt:3-11`
- **Future/unsupported stubs**: `Mobile/core-model/src/main/java/com/thedesitadka/core/model/FutureExtensions.kt:9-123`
- **Security validators**: `Mobile/core-security/src/main/java/com/thedesitadka/core/security/Ed25519Verifier.kt:8-63`, `UrlSecurityValidator.kt:6-94`, `FileNameSanitizer.kt:16-83`, `ApkIntegrityManager.kt:10-131`, `IntegrityChecker.kt:5-61`
- **Config verification & caching**: `Mobile/core-config/src/main/java/com/thedesitadka/core/config/ConfigValidator.kt:9-107`, `ConfigVerifier.kt:10-81`, `ConfigCache.kt:9-129`, `ConfigRepository.kt:16-129`, `DomainResolver.kt:19-205`
- **Provider engine & adapters**: `Mobile/provider-engine/src/main/java/com/thedesitadka/provider/ProviderAdapter.kt:10-31`, `ProviderEngine.kt:34-285`, `ProviderHealthMonitor.kt:7-43`, `HostResolverPlugin.kt:9-19`, `HostResolverEngine.kt:14-115`
- **Storage & navigation**: `Mobile/app/src/main/java/com/thedesitadka/app/storage/entities.kt:6-59`, `daos.kt:10-80`, `AppDatabase.kt:8-53`, `PreferenceStore.kt:15-100`, `Screen.kt:3-37`, `PlaylistNavigationContext.kt:5-54`
- **Playback & downloads**: `Mobile/app/src/main/java/com/thedesitadka/app/media/PlayerPlaybackState.kt:5-33`, `MediaPlayerManager.kt:35-120`, `DashboardRepository.kt:26-120`, `DownloadRepository.kt:30-120`
