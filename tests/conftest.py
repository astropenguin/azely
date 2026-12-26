# standard library
from typing import Any

# dependencies
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.utils import iers
from pytest import MonkeyPatch, fixture

# constants
ADDRESSES = {
    "ALMA AOS": ("-67d45m14.14476s", "-23d01m23.03688s"),
    "Atacama Large Millimeter/submillimeter Array": (
        "-67d45m11.06028s",
        "-23d01m21.97704s",
    ),
    "Nobeyama Radio Astronomy Observatory": (
        "138d28m25.28616s",
        "35d56m34.76364s",
    ),
}
"""Longitude and latitude returned by the fake location search."""

NAMES = {
    "3C 273": ("187d16m40.497384s", "2d03m08.597628s"),
    "3C 345": ("250d44m42.149544s", "39d48m36.99396s"),
    "NGC1068": ("02h42m40.7091s", "-00d00m47.859s"),
}
"""Longitude and latitude returned by the fake object search."""


def of_address(address: str, **_: Any) -> EarthLocation:
    """Fake EarthLocation.of_address without network access."""
    return EarthLocation.from_geodetic(*ADDRESSES[address])


def from_name(name: str, frame: str = "icrs", **_: Any) -> SkyCoord:
    """Fake SkyCoord.from_name without network access."""
    return SkyCoord(*NAMES[name], frame=frame)


@fixture(autouse=True)
def offline(monkeypatch: MonkeyPatch) -> None:
    """Replace online services by fixed responses."""
    monkeypatch.setattr(EarthLocation, "of_address", of_address)
    monkeypatch.setattr(SkyCoord, "from_name", from_name)
    monkeypatch.setattr(iers.conf, "auto_download", False)
