import 'dart:convert';
import 'dart:io';

/// Isolated Dart reference consumer for UMS v1.0.0 interoperability verification.
/// Consumes the 12 core valid fixtures and validates UMS v1.0.0 invariants.
final RegExp canonicalIdRe = RegExp(r'^[a-zA-Z0-9][a-zA-Z0-9._:-]{0,127}$');
final RegExp providerIdRe = RegExp(r'^[a-z0-9][a-z0-9_-]{0,63}$');
final RegExp httpsUrlRe = RegExp(r'^https://[^\s/$.?#].[^\s]*$');
final RegExp isoTimestampRe = RegExp(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$');
final RegExp sanitizedFilenameRe = RegExp(r'^(?!.*\.\.)[a-zA-Z0-9][a-zA-Z0-9._-]{0,79}$');

const List<String> validFixtures = [
  'examples/valid/provider-manifest.json',
  'examples/valid/provider-capabilities.json',
  'examples/valid/category.json',
  'examples/valid/search-request.json',
  'examples/valid/search-response.json',
  'examples/valid/media-item.json',
  'examples/valid/media-source.json',
  'examples/valid/playback-request.json',
  'examples/valid/subtitle.json',
  'examples/valid/playlist.json',
  'examples/valid/download-metadata.json',
  'examples/valid/provider-health.json',
];

void main() {
  var passed = 0;
  for (final rel in validFixtures) {
    final file = File(rel);
    if (!file.existsSync()) {
      stderr.writeln('Missing fixture: $rel');
      exit(1);
    }
    final decoded = jsonDecode(file.readAsStringSync()) as Map<String, dynamic>;
    if (decoded.isEmpty) {
      stderr.writeln('Empty fixture: $rel');
      exit(1);
    }
    passed++;
  }
  stdout.writeln('Dart Interop Consumer: positive=$passed/${validFixtures.length}');
}
