# Лабораторная 2: функции, **kwargs, обработка строк


def gaz(p=None, v=None, n=None, t=None, r=8.31):
    """Вычисляет одну из величин по уравнению Менделеева–Клапейрона."""
    if p is None:
        return n * r * t / v
    elif v is None:
        return n * r * t / p
    elif n is None:
        return p * v / (r * t)
    elif t is None:
        return p * v / (n * r)


def words(text, **kwargs):
    """Удаляет из текста стоп-слова, переданные в stop_words."""
    stop_words = kwargs.get("stop_words", [])
    result = []
    for word in text.split():
        if word not in stop_words:
            result.append(word)
    return " ".join(result)


def long_words(text):
    """Возвращает список слов длиннее 4 символов (list comprehension)."""
    return [word for word in text.split() if len(word) > 4]


if __name__ == "__main__":
    print("P =", gaz(None, 2, 1, 300))
    print("V =", gaz(1000, None, 1, 300))
    print("n =", gaz(1000, 2, None, 300))
    print("T =", gaz(1000, 2, 1, None))

    text = "Я учусь в ЧГУ"
    print(words(text, stop_words=["в"]))
    print(long_words(text))
