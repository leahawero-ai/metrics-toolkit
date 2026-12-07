import pytest
from metrics import moving_average, weighted_average


def test_moving_average_basic():
    assert moving_average([10.0, 20.0, 30.0, 40.0], 2) == [15.0, 25.0, 35.0]


def test_moving_average_short_list():
    assert moving_average([5.0], 3) == []


def test_moving_average_invalid_window():
    with pytest.raises(ValueError):
        moving_average([1.0, 2.0], 0)


def test_weighted_average():
    assert weighted_average([80.0, 90.0, 100.0], [0.2, 0.3, 0.5]) == 93.0
