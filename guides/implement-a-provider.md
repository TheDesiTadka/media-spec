# Guide: Implement a UMS-Compliant Provider

## 1. Choose an Adapter Strategy

UMS defines six standard provider adapter modes in `provider-manifest.schema.json`:
- `json_api` — Authorized REST/JSON API endpoints (recommended for first-party or partner APIs)
- `wordpress_rest` — Standard `/wp-json/wp/v2/` feeds
- `rss` — XML/RSS 2.0 feeds with `<enclosure>` or `<media:thumbnail>`
- `html_selector` — Declarative CSS selectors for authorized structured pages
- `embedded_player` — Authorized web player fallback
- `plugin` — Delegates to an integrity-verified `PluginDescriptor`

## 2. Define Your Provider Manifest

Create a JSON object conforming to `schemas/v1.0.0/provider/provider-manifest.schema.json`:
- Use a stable lowercase `id` (e.g., `"open_cinema_archive"`).
- Specify an `https://` `base_url`.
- Declare exact `capabilities.operations` (`home`, `category`, `search`, `details`, `stream`, `download`, `related`, `subtitles`).
- Declare `rate_limit` (`requests_per_minute`, `max_concurrent_requests`) and `content_policy.rights_status`.

## 3. Language-Neutral Behavioral Contract

Every provider implementation MUST expose:
```text
getCategories()                      -> Result<List<Category>>
getHomeFeed(page)                    -> Result<CatalogPage>
getCategoryFeed(categoryId, page)    -> Result<CatalogPage>
search(query, filters, page)         -> Result<CatalogPage> | Stream<SearchResponse>
getDetails(itemId, detailUrl)        -> Result<MediaItem>
getPlayableMedia(itemId, detailUrl)  -> Result<List<MediaSource>>
getRelatedContent(itemId, detailUrl) -> Result<List<MediaItem>>
```

On failure, return a structured `ErrorObject` (`schemas/v1.0.0/errors/error-object.schema.json`) rather than throwing untyped exceptions.
