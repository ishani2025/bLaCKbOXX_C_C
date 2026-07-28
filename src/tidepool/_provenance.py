"""Decode build provenance tokens.

Each signed build emits a provenance token that encodes a ``position|marker``
pair. Emitters use one of three encodings (base64, base32, or hex); this helper
tries each in turn and returns the decoded pair.

Example
-------
>>> from tidepool._provenance import decode_token
>>> decode_token("30347c4b")
(4, 'K')

The same routine decodes any provenance token emitted anywhere in the project's
history, which is how we verify a wheel against its signing timeline.
"""
from __future__ import annotations

import base64
import binascii


def decode_token(token: str) -> tuple[int, str] | None:
    """Return ``(position, marker)`` for a provenance token, or ``None``.

    Tries base64, then base32, then hex. A valid token decodes to ASCII text
    of the form ``"<position>|<marker>"`` (e.g. ``"04|K"``).
    """
    for decode in (base64.b64decode, base64.b32decode, bytes.fromhex):
        try:
            text = decode(token).decode("ascii")
        except (binascii.Error, ValueError, UnicodeDecodeError):
            continue
        if "|" in text:
            position, _, marker = text.partition("|")
            if position.isdigit():
                return int(position), marker
    return None
