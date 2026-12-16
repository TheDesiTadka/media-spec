# Conceptual Mapping: Java

*Status: Conceptual mapping only (no SDK library is claimed in `media-spec`).*

## 1. Serialization & Types

- Use Java 17+ `record` types or immutable POJOs with Jackson (`@JsonProperty("...")`, `DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES = false`).
- Use `java.time.Instant` for `isoTimestamp` and `java.net.URI` (validated for HTTPS and SSRF) for URLs.

## 2. Example Record

```java
public record MediaItem(
    String id,
    @JsonProperty("provider_id") String providerId,
    @JsonProperty("content_type") String contentType,
    String title,
    String description,
    @JsonProperty("thumbnail_url") String thumbnailUrl,
    @JsonProperty("detail_url") String detailUrl,
    Map<String, Object> extensions
) {}
```
