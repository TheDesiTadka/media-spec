# Conceptual Mapping: TypeScript

*Status: Conceptual mapping only (no SDK library is claimed in `media-spec`).*

## 1. Types & Validation

- Use TypeScript interfaces matching the `snake_case` JSON wire format directly (or transform at the API boundary).
- Runtime validation can use `ajv` (with Draft 2020-12 support) against `schemas/v1.0.0/`.

## 2. Example Interfaces

```typescript
export type ContentType =
  | 'video'
  | 'live_stream'
  | 'audio'
  | 'podcast'
  | 'category_ref';

export interface MediaItem {
  id: string;
  provider_id: string;
  content_type?: ContentType;
  title: string;
  description?: string;
  thumbnail_url?: string;
  detail_url: string;
  playback_availability?: 'available' | 'geo_restricted' | 'auth_required' | 'unavailable';
  download_availability?: 'authorized' | 'restricted' | 'not_supported';
  extensions?: Record<string, unknown>;
}
```

## 3. Progressive Search

- Server-Sent Events (SSE), WebSockets, or `ReadableStream` of NDJSON frames each conforming to `search-response.schema.json`.
