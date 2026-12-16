# UMS Terminology

| Term | Definition |
| :--- | :--- |
| **Canonical Identifier (`id`)** | A stable, URL-safe string matching `^[a-zA-Z0-9][a-zA-Z0-9._:-]{0,127}$` uniquely identifying a resource within its scope. |
| **Catalog Page** | A paginated slice of media items returned from a home feed, category feed, or search query. |
| **Capability** | A discrete functional operation declared by a Provider or Plugin (e.g., `home`, `category`, `search`, `details`, `stream`, `download`, `related`, `subtitles`). |
| **Client** | Any application or service consuming UMS contracts (mobile app, desktop app, web app, Smart TV app, or BFF). |
| **Configuration Manifest** | The top-level signed document distributing provider configurations, version constraints, and administrative notices. |
| **Content Type** | High-level classification of a media item (e.g., `video`, `live_stream`, `audio`, `podcast`). |
| **DRM Declaration** | Metadata stating whether a `MediaSource` is unencrypted (`none`) or requires a standard DRM system (`widevine`, `fairplay`, `playready`, `clearkey`) with an authorized license server URL. |
| **Extension Namespace** | A reverse-domain or `x-`-prefixed key inside an `extensions` object allowing vendor-specific metadata without breaking core schemas. |
| **Media Item** | The base normalized unit of discoverable content (title, description, thumbnails, taxonomy refs, availability). |
| **Media Source** | A normalized descriptor for a playable or downloadable stream/file (URI, container/protocol type, MIME type, quality, required headers, expiry, tracks). |
| **Plugin** | An isolated, integrity-verified component that resolves authorized source descriptors from a supported host or API. |
| **Provider** | An upstream content source or API integration defined by a Provider Manifest and exposing catalog, search, metadata, or source operations. |
| **Taxonomy** | A controlled vocabulary mapping stable machine IDs to localized human-readable labels, optional parent IDs, and aliases. |
