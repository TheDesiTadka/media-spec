# Defects and Remediations Log

This report strictly separates **Confirmed Defects (Remediated)**, **Design Recommendations**, and **Optional Future Features**.

---

## 1. Confirmed Defects Found & Remediated

| ID | Category | Defect Description | Remediation Applied |
| :--- | :--- | :--- | :--- |
| **DEF-01** | Validation | `isoTimestamp` in `primitives.schema.json` relied solely on `"format": "date-time"`, which `jsonschema.FormatChecker()` did not enforce without optional `rfc3339-validator`, allowing `"not-an-iso-timestamp"` to pass. | Added explicit RFC 3339 / ISO 8601 `pattern` to `isoTimestamp` in `schemas/v1.0.0/common/primitives.schema.json` and enabled `FormatChecker()` in `tools/validate_schemas.py` and `tools/validate_examples.py`. |
| **DEF-02** | Release Eng | `README.md` stated `Status: Normative Draft` while `VERSION` and `CHANGELOG.md` declared `1.0.0`. | Updated `README.md` status to `Normative Release (v1.0.0)`. |
| **DEF-03** | Schemas | All 23 schemas used placeholder `https://ums.example.org/schemas/v1.0.0/...` in `$id`. | Updated all 23 `$id` URIs to canonical `https://raw.githubusercontent.com/TheDesiTadka/media-spec/main/schemas/v1.0.0/...` and updated `specification/versioning.md`. |
| **DEF-04** | Security | `download-metadata.schema.json` `sanitized_filename` regex allowed `..` sequences (e.g., `a..b.mp4`). | Added negative lookahead `(?!.*\.\.)` to `sanitized_filename` pattern. |
| **DEF-05** | Validation | `search-request.schema.json` allowed empty `provider_ids: []` and `content_types: []` arrays. | Added `"minItems": 1` on `provider_ids` and `content_types`. |
| **DEF-06** | Traceability | `research/capability-matrix.md` still listed `series`/`season`/`episode` as `Standardized` after they were removed from `v1.0.0`. | Updated `research/capability-matrix.md` to reflect exclusion from `v1.0.0` core. |
| **DEF-07** | CI & Tests | No `.github/workflows/validate.yml` existed and negative tests did not cover timestamps, missing required fields, capability enums, or plugin permissions. | Added `.github/workflows/validate.yml`, 4 new negative fixtures, and 7 new unit test methods in `tests/schema-validation/test_ums_validation.py`. |

---

## 2. Design Recommendations (Non-Breaking / Runtime Responsibility)

1. **Conditional DRM License URL**: When `drm.system` is `"widevine"`, `"fairplay"`, or `"playready"`, clients should require `drm.license_url` to be a non-null HTTPS URL at runtime (ClearKey may use inline keys).
2. **Windows Reserved Names**: JSON Schema regexes cannot cleanly enumerate all OS reserved filenames (`CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`) across case variants; clients MUST enforce `FileNameSanitizer`-style checks in runtime code.
3. **DNS Rebinding & Redirect Re-Validation**: Clients MUST validate resolved IP addresses at socket-connection time and re-validate `3xx` redirect targets.

---

## 3. Optional Future Features (`v1.1.0+`)

- Optional `audiobook`, `music`, `local_media`, and `live_channel` (EPG) content types.
- Optional compiled SDK reference packages for Kotlin, Dart, TypeScript, and Python.
