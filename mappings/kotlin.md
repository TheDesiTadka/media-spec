# Conceptual Mapping: Kotlin

*Status: Conceptual mapping only (no SDK library is claimed in `media-spec`).*

## 1. Serialization & Types

- Use `kotlinx.serialization` with `Json { ignoreUnknownKeys = true; encodeDefaults = true }`.
- Map UMS `snake_case` JSON properties via `@SerialName("...")`.
- Map `httpsUrl` and `canonicalId` to `String` (validated at boundaries).
- Map `isoTimestamp` to `String` or `kotlinx.datetime.Instant`.

## 2. Example Data Models

```kotlin
@Serializable
data class MediaItem(
    val id: String,
    @SerialName("provider_id") val providerId: String,
    @SerialName("content_type") val contentType: String = "video",
    val title: String,
    val description: String = "",
    @SerialName("thumbnail_url") val thumbnailUrl: String = "",
    @SerialName("detail_url") val detailUrl: String,
    @SerialName("playback_availability") val playbackAvailability: String = "available",
    @SerialName("download_availability") val downloadAvailability: String = "not_supported",
    val extensions: Map<String, JsonElement> = emptyMap()
)
```

## 3. Progressive Search Flow

Map UMS `SearchResponse` (`mode = "progressive"`) to `kotlinx.coroutines.flow.Flow<SearchEvent>`:
- `provider_result` -> `SearchEvent.ProviderResult`
- `provider_error` -> `SearchEvent.ProviderError`
- `progress` -> `SearchEvent.Progress`
- `completed` -> `SearchEvent.Completed`
