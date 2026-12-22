import pytest

from data_helpers import fill_missing, normalize, remove_duplicates, summarize


def test_remove_duplicates_keeps_order():
    assert remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_fill_missing_replaces_none_only():
    assert fill_missing([1, None, 0], fill=5) == [1, 5, 0]


def test_normalize_scales_values():
    assert normalize([10, 15, 20]) == [0.0, 0.5, 1.0]


def test_normalize_equal_values():
    assert normalize([4, 4]) == [0.0, 0.0]


def test_summarize():
    result = summarize([1, 2, 9])
    assert result["count"] == 3
    assert result["mean"] == 4
    assert result["median"] == 2


@pytest.mark.parametrize("func", [normalize, summarize])
def test_empty_input_raises(func):
    with pytest.raises(ValueError):
        func([])
