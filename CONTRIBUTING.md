# Contributing to Universal Media Specification (media-spec)

Thank you for your interest in contributing to the **Universal Media Specification (UMS)**.

## Core Principles

1. **Platform Independence**: Do not introduce Kotlin, Android, Flutter, Dart, JavaScript, ExoPlayer, or browser-specific dependencies into schemas or normative specifications.
2. **Lawful & Authorized Integration Only**: Contributions MUST NOT include unauthorized provider configurations, scraping targets for copyrighted/paywalled services, DRM circumvention, anti-bot bypasses, or credential-harvesting patterns.
3. **Machine-Validatable Contracts**: Every schema change must adhere to JSON Schema Draft 2020-12 and include both valid and invalid examples.
4. **Backward Compatibility**: Follow [specification/versioning.md](specification/versioning.md) and [specification/compatibility.md](specification/compatibility.md) for additive vs. breaking changes.

## Contribution Workflow

1. Fork the repository and create a feature branch from `main`.
2. Update or add schemas under `schemas/v1.0.0/` (or the next version directory for breaking changes).
3. Add positive fixtures to `examples/valid/` and negative fixtures to `examples/invalid/`.
4. Run local validation scripts:
   ```bash
   python tools/validate_schemas.py
   python tools/validate_examples.py
   ```
5. Update relevant documentation under `specification/`, `guides/`, or `mappings/`.
6. Submit a Pull Request with a clear summary of the change and rationale.
