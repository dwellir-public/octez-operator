"""Checks that every built platform is also released."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_release_publishes_every_platform():
    """A platform left out of the matrix or the release files is never published."""
    platforms = set(re.findall(r"^  ubuntu@(\S+):amd64:$", (ROOT / "charmcraft.yaml").read_text(), re.M))
    integration = (ROOT / ".github/workflows/charm-integration.yml").read_text()
    release = (ROOT / ".github/workflows/release.yml").read_text()
    assert set(re.findall(r'- base: "(\S+)"', integration)) == platforms
    assert set(re.findall(r"\./octez_ubuntu@(\S+)-amd64\.charm", release)) == platforms
