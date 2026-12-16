# Getting Started with Universal Media Specification (UMS)

This guide explains how to explore, validate, and adopt `media-spec` in any media application.

## 1. Prerequisites

- Python 3.10+
- `jsonschema` (`pip install jsonschema`) for Draft 2020-12 schema and fixture validation

## 2. Validate the Specification Locally

Run the bundled validation scripts from the `media-spec/` root:

```bash
python tools/validate_schemas.py
python tools/validate_examples.py
```

## 3. Understand the Core Workflow

1. **Load & Verify Configuration**: Fetch a `ConfigurationManifest`, verify its Ed25519 signature (if remote), and validate against `schemas/v1.0.0/provider/configuration-manifest.schema.json`.
2. **Discover Categories & Providers**: Read `categories` and `providers` from the manifest; filter by `enabled` and `capabilities.operations`.
3. **Fetch Feeds or Search**: Request `CatalogPage` feeds or dispatch concurrent `SearchRequest`s and stream `SearchResponse` events (`mode: "progressive"`).
4. **Inspect Details**: Fetch full `MediaItem` metadata for a selected item.
5. **Resolve & Play Sources**: Resolve `MediaSource` descriptors (`hls`, `dash`, `progressive_mp4`, etc.), validate URLs against [specification/security-model.md](../specification/security-model.md), and construct a `PlaybackRequest`.
