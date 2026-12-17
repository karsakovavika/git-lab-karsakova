from main import sum_array

def test_sum_array():
    assert sum_array([1, 2, 3]) == 6
    assert sum_array([]) == 0
    print("Все тесты пройдены")

if __name__ == "__main__":
    test_sum_array()
