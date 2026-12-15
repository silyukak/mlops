def accuracy(correct, total):
    """Вычисляет долю правильных ответов. Возвращает 0.0 при total = 0."""
    if total == 0:
        return 0.0

    return correct / total


def make_batches(data, batch_size):
    """Делит данные на батчи по batch_size элементов."""
    batches = []
    for i in range(0, len(data), batch_size):
        batches.append(data[i : i + batch_size])
    return batches


def scale(values):
    """Масштабирует значения делением на максимальный элемент."""
    biggest = max(values)
    return [v / biggest for v in values]


def download_scores():
    raise ConnectionError("Нет связи с сервером")


def average_score():
    scores = download_scores()
    return sum(scores) / len(scores)
