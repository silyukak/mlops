import pytest

from mlops.ml import make_batches


@pytest.fixture(scope="function")
def dataset():
    print("dataset fixture")
    return [1, 2, 3, 4, 5]


def test_batches(dataset):
    assert make_batches(dataset, 2) == [[1, 2], [3, 4], [5]]


def test_batches_count(dataset):
    assert len(make_batches(dataset, 2)) == 3
