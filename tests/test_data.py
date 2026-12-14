from mlops.ml import make_batches


def test_batches():
    assert make_batches([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_batches_count():
    assert len(make_batches([1, 2, 3, 4, 5], 2)) == 3
