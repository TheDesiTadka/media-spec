import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..', '..', '..');

const CANONICAL_ID_RE = /^[a-zA-Z0-9][a-zA-Z0-9._:-]{0,127}$/;
const PROVIDER_ID_RE = /^[a-z0-9][a-z0-9_-]{0,63}$/;
const HTTPS_URL_RE = /^https:\/\/[^\s/$.?#].[^\s]*$/;
const ISO_TS_RE = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$/;
const SANITIZED_FILENAME_RE = /^(?!.*\.\.)[a-zA-Z0-9][a-zA-Z0-9._-]{0,79}$/;

const CONTENT_TYPES = new Set(['video', 'live_stream', 'audio', 'podcast', 'category_ref']);
const MEDIA_FORMATS = new Set(['hls', 'dash', 'progressive_mp4', 'webm', 'audio', 'embedded_web']);
const OPERATIONS = new Set(['home', 'category', 'search', 'details', 'stream', 'download', 'related', 'subtitles']);
const HEALTH_STATUSES = new Set(['enabled', 'disabled', 'degraded', 'unavailable', 'config_error', 'network_error', 'parser_error']);
const DOWNLOAD_STATUSES = new Set(['queued', 'downloading', 'paused', 'retrying', 'completed', 'failed', 'cancelled', 'deleted']);
const ERROR_CODES = new Set([
  'NETWORK_ERROR', 'CONFIGURATION_ERROR', 'PROVIDER_UNAVAILABLE', 'PARSING_ERROR',
  'PLAYBACK_ERROR', 'DOWNLOAD_ERROR', 'SECURITY_ERROR', 'RATE_LIMITED',
  'AUTH_REQUIRED', 'NOT_FOUND', 'UNSUPPORTED_CAPABILITY', 'VALIDATION_ERROR',
]);

function loadJson(relPath: string): Record<string, unknown> {
  return JSON.parse(fs.readFileSync(path.join(repoRoot, relPath), 'utf8'));
}

function validateMediaItem(obj: Record<string, unknown>): void {
  assert.equal(typeof obj.id, 'string');
  assert.match(obj.id as string, CANONICAL_ID_RE);
  assert.match(obj.provider_id as string, PROVIDER_ID_RE);
  assert.equal(typeof obj.title, 'string');
  assert.ok((obj.title as string).length >= 1);
  assert.match(obj.detail_url as string, HTTPS_URL_RE);
  if (obj.content_type !== undefined) assert.ok(CONTENT_TYPES.has(obj.content_type as string));
  if (obj.published_at !== undefined && obj.published_at !== null) {
    assert.match(obj.published_at as string, ISO_TS_RE);
  }
}

function validateProviderCapabilities(obj: Record<string, unknown>): void {
  assert.ok(Array.isArray(obj.operations) && obj.operations.length >= 1);
  for (const op of obj.operations) assert.ok(OPERATIONS.has(op as string));
}

function validateProviderManifest(obj: Record<string, unknown>): void {
  assert.match(obj.id as string, PROVIDER_ID_RE);
  assert.equal(typeof obj.name, 'string');
  assert.match(obj.base_url as string, HTTPS_URL_RE);
  assert.ok(['json_api', 'wordpress_rest', 'rss', 'html_selector', 'embedded_player', 'plugin'].includes(obj.adapter as string));
  validateProviderCapabilities(obj.capabilities as Record<string, unknown>);
}

function validateMediaSource(obj: Record<string, unknown>): void {
  assert.match(obj.url as string, HTTPS_URL_RE);
  assert.ok(MEDIA_FORMATS.has(obj.type as string));
  assert.equal(typeof obj.mime_type, 'string');
  if (obj.expires_at !== undefined && obj.expires_at !== null) {
    assert.match(obj.expires_at as string, ISO_TS_RE);
  }
}

function validatePlaybackRequest(obj: Record<string, unknown>): void {
  assert.match(obj.media_item_id as string, CANONICAL_ID_RE);
  assert.match(obj.provider_id as string, PROVIDER_ID_RE);
  validateMediaSource(obj.source as Record<string, unknown>);
  const caps = obj.client_capabilities as Record<string, unknown>;
  assert.ok(Array.isArray(caps.supported_types) && caps.supported_types.length >= 1);
  if (obj.playback_speed !== undefined) {
    assert.ok((obj.playback_speed as number) >= 0.25 && (obj.playback_speed as number) <= 4.0);
  }
}

function validateSubtitle(obj: Record<string, unknown>): void {
  assert.match(obj.url as string, HTTPS_URL_RE);
  assert.equal(typeof obj.language, 'string');
  assert.ok(['vtt', 'srt', 'ass', 'ssa', 'ttml'].includes(obj.format as string));
}

function validatePlaylist(obj: Record<string, unknown>): void {
  assert.match(obj.id as string, CANONICAL_ID_RE);
  assert.ok(['category', 'provider_feed', 'dashboard', 'search', 'related', 'user_custom'].includes(obj.source_type as string));
  assert.ok(Array.isArray(obj.items));
  for (const item of obj.items) validateMediaItem(item as Record<string, unknown>);
}

function validateDownloadMetadata(obj: Record<string, unknown>): void {
  assert.match(obj.id as string, CANONICAL_ID_RE);
  assert.match(obj.sanitized_filename as string, SANITIZED_FILENAME_RE);
  assert.match(obj.media_url as string, HTTPS_URL_RE);
  assert.ok(DOWNLOAD_STATUSES.has(obj.status as string));
}

function validateProviderHealth(obj: Record<string, unknown>): void {
  assert.match(obj.provider_id as string, PROVIDER_ID_RE);
  assert.ok(HEALTH_STATUSES.has(obj.status as string));
  if (obj.error_count !== undefined) assert.ok((obj.error_count as number) >= 0);
}

// Positive Interoperability Tests (12 core contracts)
let positivePassed = 0;
validateProviderManifest(loadJson('examples/valid/provider-manifest.json')); positivePassed++;
validateProviderCapabilities(loadJson('examples/valid/provider-capabilities.json')); positivePassed++;
const category = loadJson('examples/valid/category.json');
assert.match(category.id as string, CANONICAL_ID_RE); positivePassed++;
const searchReq = loadJson('examples/valid/search-request.json');
assert.ok(typeof searchReq.query === 'string' && searchReq.query.length >= 1); positivePassed++;
const searchRes = loadJson('examples/valid/search-response.json');
assert.ok(['progressive', 'batch'].includes(searchRes.mode as string)); positivePassed++;
validateMediaItem(loadJson('examples/valid/media-item.json')); positivePassed++;
validateMediaSource(loadJson('examples/valid/media-source.json')); positivePassed++;
validatePlaybackRequest(loadJson('examples/valid/playback-request.json')); positivePassed++;
validateSubtitle(loadJson('examples/valid/subtitle.json')); positivePassed++;
validatePlaylist(loadJson('examples/valid/playlist.json')); positivePassed++;
validateDownloadMetadata(loadJson('examples/valid/download-metadata.json')); positivePassed++;
validateProviderHealth(loadJson('examples/valid/provider-health.json')); positivePassed++;
const errObj = loadJson('examples/valid/error-object.json');
assert.ok(ERROR_CODES.has(errObj.code as string));

// Negative Interoperability Tests
let negativeCaught = 0;
const negativeCases: Array<[string, () => void]> = [
  ['media-item-insecure-url', () => validateMediaItem(loadJson('examples/invalid/media-item-insecure-url.json'))],
  ['media-item-invalid-timestamp', () => validateMediaItem(loadJson('examples/invalid/media-item-invalid-timestamp.json'))],
  ['provider-manifest-invalid', () => validateProviderManifest(loadJson('examples/invalid/provider-manifest-invalid.json'))],
  ['download-metadata-traversal', () => validateDownloadMetadata(loadJson('examples/invalid/download-metadata-traversal.json'))],
  ['playback-request-invalid', () => validatePlaybackRequest(loadJson('examples/invalid/playback-request-invalid.json'))],
  ['playlist-invalid', () => validatePlaylist(loadJson('examples/invalid/playlist-invalid.json'))],
  ['provider-health-invalid', () => validateProviderHealth(loadJson('examples/invalid/provider-health-invalid.json'))],
];

for (const [name, fn] of negativeCases) {
  assert.throws(fn, `Expected negative case ${name} to be rejected`);
  negativeCaught++;
}

console.log(`TypeScript/Node Interop Consumer: positive=${positivePassed}/12, negative_rejected=${negativeCaught}/${negativeCases.length}`);
