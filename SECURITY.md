# Security Policy

## Reporting
Email security@tidepool.dev. Please do not open public issues for undisclosed vulnerabilities.

## Supply-chain provenance
Every signed build emits a short **provenance token** pinning the build to a position
in our signing timeline. A token encodes a `position|marker` pair (base64, base32 or hex
depending on the emitter). Decoding a token reveals where in the sequence it sits and
which marker was active.

After the 2024 signing-key incident the retired key's markers were preserved this way
across the project's history. Auditors reconstruct the retired key by collecting the
provenance tokens, decoding each to `position|marker`, discarding anything whose position
is out of range or duplicated, then reading the markers in position order. Positions run
consecutively from the first with no gaps.
