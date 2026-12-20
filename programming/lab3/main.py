# Лабораторная 3: подсчёт слов в строке
def count_words(text):
    words = text.split()
    result = {}
    for w in words:
        result[w] = result.get(w, 0) + 1
    return result

if __name__ == "__main__":
    text = "hello world hello"
    print(count_words(text))

# Пример: count_words("hello world hello") -> {'hello': 2, 'world': 1}

# Функция возвращает словарь с количеством вхождений
