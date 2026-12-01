"""
Testing main
"""

import logging

logger = logging.getLogger(name=None)


def test_main_instance():
    import photobooth.__main__

    photobooth.__main__.main([], run_server=False)


def test_main_requires_ssl_certificate_and_key_together():
    import pytest

    import photobooth.__main__

    with pytest.raises(SystemExit) as exc_info:
        photobooth.__main__.main(["--ssl-certfile", "cert.pem"], run_server=False)

    assert exc_info.value.code == 2


def test_main_passes_ssl_certificate_and_key_to_uvicorn(monkeypatch):
    import photobooth.__main__

    captured = {}

    class Server:
        def __init__(self, config):
            captured["config"] = config

    monkeypatch.setattr(photobooth.__main__, "create_db_and_tables", lambda: None)
    monkeypatch.setattr(photobooth.__main__.container.logging_service, "uvicorn", lambda: None)
    monkeypatch.setattr(photobooth.__main__.uvicorn, "Server", Server)

    photobooth.__main__.main(["--ssl-certfile", "cert.pem", "--ssl-keyfile", "key.pem"], run_server=False)

    assert captured["config"].ssl_certfile == "cert.pem"
    assert captured["config"].ssl_keyfile == "key.pem"
