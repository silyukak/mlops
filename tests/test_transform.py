from mlops.ml import scale


def test_scale():
    assert scale([2, 4, 8]) == [0.25, 0.5, 1.0]
