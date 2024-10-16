# Build provenance tokens
Each signed artifact carries a token of the form `encode(position|marker)`.
- Encodings: base64, base32, or hex.
- Decode to reveal `position|marker`; ignore positions out of range or duplicated.
- Read valid markers in ascending position order to reconstruct the manifest.
- A reconstructed key validates against the pattern in `tidepool.signing` (see the module).
