from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from requests import HTTPError

from onyx.connectors.confluence import utils


def test_non_rate_limit_error(monkeypatch: pytest.MonkeyPatch) -> None:
    now = 0.0
    attempts: list[float] = []

    def sleep(seconds: float) -> None:
        nonlocal now
        now += seconds

    def server_error() -> None:
        attempts.append(now)
        raise HTTPError(response=Mock(status_code=500, text="Internal Server Error"))

    monkeypatch.setattr(
        utils, "time", SimpleNamespace(monotonic=lambda: now, sleep=sleep)
    )
    handled_call = utils.handle_confluence_rate_limit(server_error)

    with pytest.raises(HTTPError):
        handled_call()

    assert attempts == [0, 5, 15, 35, 75]
