# UMS Security Model

## 1. Threat Model & Trust Boundaries

A media aggregation client consumes untrusted or semi-trusted remote data: configuration manifests, provider responses, media stream URLs, and third-party plugins. UMS enforces defense-in-depth at every boundary.

## 2. Normative Security Requirements

### 2.1 Transport & Endpoint Validation (SSRF Prevention)
Clients and servers implementing UMS MUST validate every remote URL (`base_url`, `media_source.url`, `subtitle.url`, `thumbnail_url`, `plugin.package_url`) before issuing a network request:
- **HTTPS Required**: Non-HTTPS schemes (`http://`, `file://`, `javascript:`, `data:`) MUST be rejected for remote provider and media endpoints.
- **Blocked Destinations (IPv4 & IPv6)**: Loopback (`127.0.0.0/8`, `::1`, `localhost`), RFC 1918 private networks (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), link-local (`169.254.0.0/16`, `fe80::/10`), IPv6 Unique Local Addresses (`fc00::/7`), IPv4-mapped IPv6 addresses (`::ffff:127.0.0.0/104`, `::ffff:10.0.0.0/104`, etc.), Carrier-Grade NAT (`100.64.0.0/10`), multicast, cloud metadata IPs (`169.254.169.254`), and local TLDs (`.local`, `.internal`, `.lan`, `.home`) MUST be rejected.
- **DNS Rebinding & Redirect Re-Validation**: Implementations MUST validate the resolved IP address at socket-connection time (not only before DNS lookup) and MUST re-run URL/SSRF validation on every `3xx` HTTP redirect target.
- **Resource Exhaustion Bounds**: Clients SHOULD enforce bounded response sizes (e.g., 5 MB for HTML/JSON metadata) and per-request timeouts (e.g., 15–20 seconds).

### 2.2 Manifest Integrity & Anti-Rollback
Remote `ConfigurationManifest` payloads distributed to clients SHOULD be wrapped in a `SignedPayload` envelope containing:
- `payload`: Canonical JSON string of the manifest.
- `signature`: Base64-encoded **Ed25519** (RFC 8032) signature.
- `key_id`: Key identifier enabling safe key rotation (clients SHOULD pin a set of active trusted `key_id -> public_key` pairs and support graceful rotation without breaking existing manifests).
Clients MUST verify the signature against pinned public keys, enforce `config_version >= current_config_version` (anti-rollback), check `generated_at` freshness, and reject manifests past `expires_at` (replay/stale-config protection).

### 2.3 Declarative Selector & Template Safety
When a provider uses declarative selectors (e.g., CSS selectors for authorized HTML ingestion) or URL templates (`/{query}`), implementations MUST reject executable or injection tokens (`javascript:`, `<script`, `eval(`, `document.cookie`, `window.`, `__proto__`).

### 2.4 Plugin Least-Privilege & Integrity
- Plugins MUST declare required `permissions` (`network`, `storage_read`, `headers_custom`) and `supported_domains`.
- Distributed plugin packages MUST include a `sha256` integrity digest and SHOULD include a cryptographic signature.
- Clients MUST NOT grant plugins unrestricted arbitrary code execution, arbitrary filesystem access, or access to unrelated domain cookies/credentials.

### 2.5 Download Path Traversal Defense
Clients persisting downloaded media MUST sanitize titles and IDs to strip path traversal sequences (`../`, `./`), OS-forbidden characters, control characters, and reserved device names (`CON`, `PRN`, `AUX`, `NUL`, `COM1`-`COM9`, `LPT1`-`LPT9`), and enforce bounded filename lengths.

### 2.6 Lawful Integration Boundary
UMS explicitly prohibits and does not specify:
- DRM circumvention or key extraction.
- Anti-bot, CAPTCHA, or access-control bypasses.
- Credential theft, session hijacking, or unauthorized scraping of private/paywalled systems.
