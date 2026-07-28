from tidepool._provenance import decode_token


def test_decode_hex_token():
    assert decode_token("30347c4b") == (4, "K")


def test_bad_token_returns_none():
    assert decode_token("not-a-token") is None
