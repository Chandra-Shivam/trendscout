import pytest

from trendscout.naming import resource_name


def test_basic():
    assert resource_name("kv", "trendscout", "dev") == "kv-trendscout-dev"


def test_lowercase():
    assert resource_name("KV", "TrendScout", "DEV") == "kv-trendscout-dev"


def test_too_long():
    with pytest.raises(ValueError):
        resource_name("kv", "trendscout-very-long", "dev")
