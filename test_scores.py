from scores import LSTM, RNN, accuracy, recall


def test_reported_scores() -> None:
    assert accuracy(RNN) == 5952 / 6006
    assert accuracy(LSTM) == 5971 / 6006
    assert recall(RNN, 1) == 27 / 41
    assert recall(LSTM, 1) == 29 / 41
    assert recall(LSTM, 2) == 297 / 308
