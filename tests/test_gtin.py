"""Tests for Phase 1. Remove the skip marker once gtin_is_valid() is implemented."""
import pytest

from udi_check.gtin import gtin_is_valid

pytestmark = pytest.mark.skip(reason="Phase 1 not implemented yet")


@pytest.mark.parametrize("gtin", ["4006381333931", "96385074"])
def test_valid_gtins(gtin):
    assert gtin_is_valid(gtin)


@pytest.mark.parametrize("gtin", ["4006381333932", "abc", "", "123"])
def test_invalid_gtins(gtin):
    assert not gtin_is_valid(gtin)
