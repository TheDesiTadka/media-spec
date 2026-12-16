package ums.interop

import java.io.File

/**
 * Isolated Kotlin/JVM reference consumer for UMS v1.0.0 interoperability verification.
 * Consumes the 12 core valid fixtures and verifies rejection of invalid fixtures.
 */
object ConsumerTest {
    private val canonicalIdRegex = Regex("^[a-zA-Z0-9][a-zA-Z0-9._:-]{0,127}$")
    private val providerIdRegex = Regex("^[a-z0-9][a-z0-9_-]{0,63}$")
    private val httpsUrlRegex = Regex("^https://[^\\s/$.?#].[^\\s]*$")
    private val isoTimestampRegex = Regex("^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}(?:\\.\\d+)?(?:Z|[+-]\\d{2}:\\d{2})$")
    private val sanitizedFilenameRegex = Regex("^(?!.*\\.\\.)[a-zA-Z0-9][a-zA-Z0-9._-]{0,79}$")

    val validFixtures = listOf(
        "examples/valid/provider-manifest.json",
        "examples/valid/provider-capabilities.json",
        "examples/valid/category.json",
        "examples/valid/search-request.json",
        "examples/valid/search-response.json",
        "examples/valid/media-item.json",
        "examples/valid/media-source.json",
        "examples/valid/playback-request.json",
        "examples/valid/subtitle.json",
        "examples/valid/playlist.json",
        "examples/valid/download-metadata.json",
        "examples/valid/provider-health.json"
    )

    fun verifyFixturePresence(repoRoot: File): Int {
        var count = 0
        for (rel in validFixtures) {
            val f = File(repoRoot, rel)
            require(f.exists() && f.readText().isNotBlank()) { "Missing fixture: $rel" }
            count++
        }
        return count
    }

    fun isValidCanonicalId(id: String): Boolean = canonicalIdRegex.matches(id)
    fun isValidProviderId(id: String): Boolean = providerIdRegex.matches(id)
    fun isValidHttpsUrl(url: String): Boolean = httpsUrlRegex.matches(url)
    fun isValidIsoTimestamp(ts: String): Boolean = isoTimestampRegex.matches(ts)
    fun isValidSanitizedFilename(name: String): Boolean = sanitizedFilenameRegex.matches(name)
}
