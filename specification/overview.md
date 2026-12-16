# Universal Media Specification (UMS) — Overview

**Version:** `1.0.0`  
**Schema Standard:** JSON Schema Draft 2020-12  
**Encoding:** UTF-8 JSON

## 1. Purpose

The **Universal Media Specification (UMS)** defines a vendor-neutral, platform-independent contract layer for media aggregation, discovery, catalog browsing, search, source resolution, playback negotiation, offline downloads, and playlist management.

UMS enables any client runtime (Android, iOS, Flutter, Web, Windows/Linux/macOS desktop, Smart TV, or backend BFF) to interoperate with any compliant **Provider** or **Resolver Plugin** using standardized, machine-validatable JSON contracts.

## 2. Design Principles

1. **Contract-First & Machine-Validatable**: Every domain object has a normative JSON Schema Draft 2020-12 definition under `schemas/v1.0.0/`.
2. **Separation of Concerns**:
   - **Taxonomy** separates stable machine IDs from localized display labels.
   - **Declarative Provider Manifests** are separated from **Executable Plugin Descriptors**.
   - **Source Discovery** (resolving a `MediaSource` descriptor) is separated from **Playback Execution** (ExoPlayer, AVPlayer, Shaka Player, MPV, etc.).
3. **Zero Runtime Coupling**: No schema or normative rule assumes Android, Kotlin, Jetpack Compose, Media3/ExoPlayer, Room, WorkManager, Dart, or browser DOM APIs.
4. **Security by Default**: Strict HTTPS, SSRF prevention, cryptographic manifest verification (Ed25519), anti-rollback versioning, and least-privilege plugin permissions are first-class requirements.
5. **Extensible without Breaking**: All extensible objects support a namespaced `extensions` map (e.g., `"x-vendor": { ... }`) alongside strict core validation.

## 3. Contract Domains

| Domain | Schema Directory | Core Responsibility |
| :--- | :--- | :--- |
| **Common** | `schemas/v1.0.0/common/` | Canonical IDs, timestamps, localized strings, pagination, extension bags |
| **Taxonomy** | `schemas/v1.0.0/taxonomy/` | Categories, genres, content types, languages, regions, formats, qualities |
| **Catalog** | `schemas/v1.0.0/catalog/` | Category trees, paginated feeds, search requests, streaming search responses |
| **Metadata** | `schemas/v1.0.0/metadata/` | Normalized media item metadata (`MediaItem`) |
| **Provider** | `schemas/v1.0.0/provider/` | Provider identity, capabilities, manifest, configuration, health status |
| **Plugin** | `schemas/v1.0.0/plugin/` | Plugin descriptors, permissions, integrity digests, lifecycle hooks |
| **Source** | `schemas/v1.0.0/source/` | Playable media sources, subtitles, audio tracks, DRM declarations |
| **Playback** | `schemas/v1.0.0/playback/` | Playback requests, client capability profiles, session negotiation |
| **Download** | `schemas/v1.0.0/download/` | Authorized offline download descriptors, progress, state machine |
| **Playlist** | `schemas/v1.0.0/playlist/` | Ordered media queues and navigation context |
| **Errors** | `schemas/v1.0.0/errors/` | Structured error envelopes with stable machine codes |

## 4. Document Conventions

The key words **"MUST"**, **"MUST NOT"**, **"REQUIRED"**, **"SHALL"**, **"SHALL NOT"**, **"SHOULD"**, **"SHOULD NOT"**, **"RECOMMENDED"**, **"MAY"**, and **"OPTIONAL"** in this specification are to be interpreted as described in RFC 2119.
