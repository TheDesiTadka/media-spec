# Universal Media Specification (`media-spec`)

**Version:** `1.0.0` | **JSON Schema:** Draft 2020-12 | **Status:** Normative Release (`v1.0.0`)

`media-spec` is a **platform-agnostic, open-source specification** for media discovery, catalog taxonomy, search, provider manifests, plugin source resolution, playback capability negotiation, offline downloads, and structured error handling.

It was designed by forensically analyzing the production architecture of the `TheDesiTadka` Android reference implementation (`Mobile/`) and distilling its reusable domain contracts into a clean, technology-neutral standard that can be implemented independently in **Android/Kotlin, Flutter/Dart, iOS/Swift, Web/TypeScript, Desktop (Windows/Linux/macOS), Smart TV, and backend services**.

---

## Why `media-spec`?

Media streaming clients, desktop apps, and web portals repeatedly reinvent the same contracts:
- How a **Provider** declares its identity, capabilities, rate limits, and navigation templates.
- How **Categories & Taxonomies** separate stable machine IDs from localized display labels.
- How **Catalog Pages & Progressive Search** stream paginated results across heterogeneous providers.
- How **Content Metadata** models normalized media items (`MediaItem`) with localized titles, thumbnails, and availability.
- How **Plugins & Source Resolvers** separate declarative configuration from sandboxed, least-privilege resolution logic.
- How **Media Sources & Playback Requests** describe HLS, DASH, progressive MP4, audio tracks, subtitles, headers, expiry, and DRM declarations without tying to ExoPlayer, AVPlayer, or HTML5 `<video>`.

---

## Repository Structure

```text
media-spec/
  specification/   # Normative architecture, versioning, security model, conformance
  schemas/v1.0.0/  # Machine-validatable JSON Schema Draft 2020-12 contracts
  catalogs/        # Reference extensible taxonomy catalogs (content-types, languages, formats, etc.)
  examples/        # Positive (valid/) and negative (invalid/) JSON fixtures
  mappings/        # Conceptual type mappings (Kotlin, Dart, TypeScript, Python, Java)
  guides/          # Practical developer implementation & migration guides
  research/        # Source forensics, capability matrix, and evidence index
  reports/         # Executive summary, deep forensic report, and readiness audit
  tools/           # Offline Python schema & fixture validators
  tests/           # Validation test suite & fixtures
```

---

## Quick Start

Validate all schemas and example fixtures locally (requires Python 3.10+ and `jsonschema`):

```bash
python tools/validate_schemas.py
python tools/validate_examples.py
```

Read the normative specification starting at [specification/overview.md](specification/overview.md) or jump straight into [guides/getting-started.md](guides/getting-started.md).

---

## Non-Goals & Lawful Use Boundary

`media-spec` defines **lawful, permission-based integration contracts** for provider-authorized APIs and media resources. It explicitly **excludes** DRM circumvention, anti-bot/CAPTCHA bypasses, credential harvesting, unauthorized private endpoints, and hardcoded third-party provider configurations. See [specification/security-model.md](specification/security-model.md).

---

## License

Proposed under the **Apache License 2.0** ([LICENSE](LICENSE)) — chosen for permissive commercial and open-source adoption alongside explicit patent grant and contributor protection. *(Note: Proposed license choice; not reviewed by legal counsel.)*
