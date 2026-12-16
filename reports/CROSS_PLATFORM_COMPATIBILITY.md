# Cross-Platform Compatibility Report (Audit H)

This report audits interoperability across **Kotlin**, **Dart/Flutter**, **TypeScript**, **Python**, and **Java** (`mappings/*.md`).

## 1. Semantic Differences & Normalization Rules

| Concern | UMS JSON Wire Format | Kotlin | Dart | TypeScript | Python | Java |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Field Naming** | `snake_case` | `@SerialName` | `@JsonKey(name:)` | Native `snake_case` | Native `snake_case` | `@JsonProperty` |
| **Timestamps** | RFC 3339 / ISO 8601 string | `String` / `Instant` | `DateTime.parse()` (UTC) | `string` (`Date.parse`) | `datetime.fromisoformat()` | `java.time.Instant` |
| **64-bit Integers** (`size_bytes`, `total_bytes`) | JSON integer (`>= 0`) | `Long` | `int` (64-bit VM; beware JS web 53-bit limit `2^53 - 1`) | `number` (safe up to `Number.MAX_SAFE_INTEGER`) | `int` (arbitrary precision) | `long` / `Long` |
| **Enums** | Lowercase `snake_case` strings | `enum` + unknown fallback | `enum` + unknown fallback | String union + fallback | `str, Enum` | `enum` + `@JsonEnumDefaultValue` |
| **Nullability** | Explicit `["type", "null"]` or omitted | Nullable `?` + defaults | Nullable `?` + defaults | `T \| null \| undefined` | `Optional[T] = None` | `@Nullable` / `Optional` |
| **Extensions** | `"extensions": { "x-...": ... }` | `Map<String, JsonElement>` | `Map<String, dynamic>` | `Record<string, unknown>` | `Dict[str, Any]` | `Map<String, Object>` |
| **Error Handling** | `ErrorObject` (12 codes) | `Result<T>` / sealed class | `Result` / `Future` | Discriminated union / `Error` | `Result` / exception | `Result` / checked wrapper |

## 2. Interoperability Caveat (Web / JavaScript `MAX_SAFE_INTEGER`)
In TypeScript/JavaScript and Flutter Web, JSON integers for `size_bytes` / `total_bytes` are safe up to `9,007,199,254,740,991` (~9 PB), which is more than sufficient for media file sizes.
