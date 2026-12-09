from types import SimpleNamespace

from gateway.run_api import _native_ticket_origin_allowed


def _ws(origin: str | None, native_dial: str | None = None):
    headers = {} if origin is None else {'origin': origin}
    query = {} if native_dial is None else {'native_dial': native_dial}
    return SimpleNamespace(headers=headers, query_params=query)


def test_native_ticket_accepts_missing_or_desktop_file_origin():
    assert _native_ticket_origin_allowed(_ws(None))
    assert _native_ticket_origin_allowed(_ws('file://', 'reservation'))
    assert _native_ticket_origin_allowed(_ws('null', 'reservation'))


def test_native_ticket_refuses_web_origin_or_unreserved_file_origin():
    assert not _native_ticket_origin_allowed(_ws('https://example.test', 'reservation'))
    assert not _native_ticket_origin_allowed(_ws('file://'))
