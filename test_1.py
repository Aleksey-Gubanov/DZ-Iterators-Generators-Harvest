class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.outer_index = 0
        self.inner_index = 0

    def __iter__(self):
        # Сбрасываем индексы при повторном вызове итератора
        self.outer_index = 0
        self.inner_index = 0
        return self

    def __next__(self):
        # Цикл while нужен для пропуска пустых вложенных списков, если они есть
        while self.outer_index < len(self.list_of_list):
            current_list = self.list_of_list[self.outer_index]

            # Если во внутреннем списке еще есть элементы
            if self.inner_index < len(current_list):
                item = current_list[self.inner_index]
                self.inner_index += 1
                return item

            # Если внутренний список закончился, переходим к следующему внешнему
            self.outer_index += 1
            self.inner_index = 0

        # Если внешние списки закончились, останавливаем итерацию
        raise StopIteration


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
    print("Все тесты успешно пройдены!")