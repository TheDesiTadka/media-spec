# Security Audit (`media-spec` v1.0.0)

## 1. Threat Controls Verified & Hardened

| Control Area | Normative Requirement (`specification/security-model.md`) | Schema / Validator Enforcement |
| :--- | :--- | :--- |
| **Transport Security** | Strict `https://` required for all remote URLs. | `identifiers.schema.json#/$defs/httpsUrl` (`pattern: ^https://...`) |
| **SSRF (IPv4 & IPv6)** | Block loopback (`127.0.0.0/8`, `::1`), RFC 1918, link-local (`169.254.0.0/16`, `fe80::/10`), IPv6 ULA (`fc00::/7`), IPv4-mapped IPv6 (`::ffff:...`), CGNAT (`100.64.0.0/10`), cloud metadata, `.local`/`.internal`. | Runtime requirement (cannot be checked via static JSON Schema). |
| **DNS Rebinding & Redirects** | Validate resolved IP at socket connect time and re-validate every `3xx` redirect target. | Runtime requirement in `security-model.md`. |
| **Manifest Integrity & Anti-Rollback** | Ed25519 signature + `key_id` rotation + `config_version >= current` + `expires_at` + `generated_at`. | `configuration-manifest.schema.json` + unit test policy check. |
| **Plugin Least Privilege** | Domain-scoped networking (`supported_domains`), explicit `permissions` enum, mandatory `integrity.sha256`. | `plugin-descriptor.schema.json` + negative fixture & unit test. |
| **Header & Credential Isolation** | `headers_required` (`Referer`, `Origin`) scoped to target media host; no cross-domain cookie/token leakage. | `primitives.schema.json#/$defs/httpHeaders`. |
| **Download Path Safety** | `sanitized_filename` blocks `/`, `\`, `..` (`(?!.*\.\.)`), length > 80; runtime blocks Windows reserved names (`CON`, `PRN`, `AUX`, `NUL`, `COM1`–`9`, `LPT1`–`9`). | `download-metadata.schema.json` + negative fixture (`../../etc/passwd`). |
| **Resource Exhaustion** | 5 MB response ceiling and bounded timeouts (e.g., 15s search, 20s read). | `search-request.schema.json` (`timeout_ms` max `60000`, `page_size` max `100`). |
| **Lawful Boundary** | Zero DRM circumvention, zero anti-bot/CAPTCHA bypasses, zero unauthorized scraping configs. | Verified across all 93+ files in `media-spec/`. |
