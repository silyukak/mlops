def accuracy(correct, total):
    """Вычисляет долю правильных ответов. Возвращает 0.0 при total = 0."""
    if total == 0:
        return 0.0

    return correct / total
