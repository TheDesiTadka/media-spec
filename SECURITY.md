# Security Policy

## Scope

The **Universal Media Specification (`media-spec`)** defines declarative data contracts, JSON Schemas, and security requirements for lawful media aggregation clients, providers, and plugins.

## Security Requirements in the Specification

Implementations claiming conformance to UMS v1.0.0 MUST enforce:

1. **Transport Security**: Strict HTTPS (`https://`) for all remote endpoints, manifests, media sources, and plugin packages.
2. **SSRF Prevention**: Rejection of loopback (`127.0.0.1`, `::1`, `localhost`), RFC 1918 private networks, link-local (`169.254.0.0/16`), Carrier-Grade NAT (`100.64.0.0/10`), and cloud metadata endpoints.
3. **Cryptographic Manifest & Plugin Integrity**: Ed25519 signature verification for signed manifests and SHA-256 digest verification for distributed plugin bundles.
4. **Anti-Rollback & Expiry**: Monotonic `config_version` checks and `expires_at` enforcement.
5. **Safe Selector & Query Guardrails**: Rejection of executable script schemes (`javascript:`), inline scripts, or prototype-pollution tokens in declarative selector fields.
6. **Path Traversal Defense**: Strict filename sanitization for offline download targets.
7. **Lawful Boundaries**: No DRM circumvention, no anti-bot/CAPTCHA bypasses, no unauthorized credential extraction.

## Reporting a Vulnerability

If you discover a security flaw in a schema constraint, validation script, or specification requirement:

- Do **not** open a public issue with exploit details.
- Report privately to the repository maintainers with a clear description, affected schema/document path, and reproduction steps.
- Maintainers will acknowledge receipt and coordinate a specification patch and advisory.
