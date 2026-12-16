# Forensic Inspection Limitations & Boundaries

1. **Selective Deep Inspection**: All core contract, security, config, provider-engine interface, storage, and navigation files were read in full. Very large implementation files (`AppContainer.kt` at 3,355 lines and `HtmlSelectorAdapter.kt` at ~3,600+ lines) and UI screen files (`app/src/main/java/com/thedesitadka/app/ui/screens/*.kt`) were inspected via targeted method/line indexing and partial reads rather than line-by-line UI review, as UI styling is out of scope for a platform-agnostic data specification.
2. **Excluded Sensitive/Unauthorized Artifacts**: Per repository rules, no hardcoded third-party adult/scraping provider configurations, embedded public keys, signing fingerprints, or anti-bot/proxy bypass mechanisms from `Mobile/` were copied into `media-spec/`.
3. **No Runtime Execution of `Mobile/`**: This research documents static source inspection of `Mobile/` without modifying or executing `Mobile/`.
