# Conceptual Mapping: Dart / Flutter

*Status: Conceptual mapping only (no SDK library is claimed in `media-spec`).*

## 1. Serialization & Types

- Use `json_serializable` or `freezed` with `@JsonKey(name: '...')` for `snake_case` fields.
- Map `isoTimestamp` to `DateTime` (UTC) via `DateTime.parse(...)`.
- Map `extensions` to `Map<String, dynamic>`.

## 2. Example Model

```dart
class MediaItem {
  final String id;
  final String providerId;
  final String contentType;
  final String title;
  final String description;
  final String thumbnailUrl;
  final String detailUrl;
  final Map<String, dynamic> extensions;

  const MediaItem({
    required this.id,
    required this.providerId,
    this.contentType = 'video',
    required this.title,
    this.description = '',
    this.thumbnailUrl = '',
    required this.detailUrl,
    this.extensions = const {},
  });
}
```

## 3. Progressive Search & Playback

- Map progressive `SearchResponse` events to a `Stream<SearchEvent>`.
- Map `MediaSource` to platform-neutral player adapters (e.g., `media_kit`, `video_player`, or `better_player`) by inspecting `type` (`hls`, `dash`, `progressive_mp4`) and forwarding `headersRequired`.
