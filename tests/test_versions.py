# Unit tests for software version parsing and comparison
#
# Copyright (C) 2026  manantlerio <223027124+manantlerio@users.noreply.github.com>
#
# This file may be distributed under the terms of the GNU GPLv3 license.
from __future__ import annotations
import itertools
import pytest
from moonraker.utils.versions import BaseVersion, GitVersion, PyVersion

# Each list is in ascending order
GIT_VERSIONS = [
    "v0.9.3",
    "v0.9.3-120-g0123abcd",
    "v0.10.0-alpha1",
    "v0.10.0-beta1-4-g0123abcd",
    "v0.10.0-rc1",
    "v0.10.0",
    "v0.10.0-2-g0123abcd",
    "v1.0.0",
]

PY_VERSIONS = [
    "0.9.3",
    "0.10.0a1",
    "0.10.0rc1",
    "0.10.0rc2.dev1",
    "0.10.0",
    "0.10.0.post1",
    "1.0.0.dev1",
    "1.0.0",
]


@pytest.mark.parametrize(
    "ver_cls, versions",
    [(GitVersion, GIT_VERSIONS), (PyVersion, PY_VERSIONS)],
    ids=["git", "python"]
)
def test_compare_versions(
    ver_cls: type[BaseVersion], versions: list[str]
) -> None:
    parsed = [ver_cls(ver) for ver in versions]
    for ver in parsed:
        assert ver <= ver, str(ver)
        assert ver >= ver, str(ver)
    for lower, higher in itertools.combinations(parsed, 2):
        pair = f"{lower}, {higher}"
        assert lower < higher, pair
        assert higher > lower, pair
        assert lower <= higher, pair
        assert higher >= lower, pair
        assert not higher <= lower, pair
        assert not lower >= higher, pair
