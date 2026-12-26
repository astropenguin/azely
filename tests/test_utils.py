# standard library
from pathlib import Path
from types import SimpleNamespace

# dependencies
import azely
from pytest import MonkeyPatch


# test functions
def test_empty_location_is_not_cached(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    (source := tmp_path / "cache.toml").touch()

    for city in ("Kitami", "Tokyo"):
        response = SimpleNamespace(city=city, longitude=140.0, latitude=40.0)
        handler = SimpleNamespace(getDetails=lambda timeout, r=response: r)
        monkeypatch.setattr("azely.location.getHandler", lambda _, h=handler: h)

        assert azely.get_location("", source=source).name == city

    assert source.read_text() == ""


def test_empty_time_is_not_cached(tmp_path: Path) -> None:
    (source := tmp_path / "cache.toml").touch()

    assert azely.get_time("", source=source) == azely.Time()
    assert source.read_text() == ""
