from mlops import ml


def fake_download():
    return [4, 5, 3]


def test_average_score(monkeypatch):
    monkeypatch.setattr(ml, "download_scores", fake_download)
    assert ml.average_score() == 4.0
