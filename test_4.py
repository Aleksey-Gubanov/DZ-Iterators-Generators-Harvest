import types


def flat_generator(list_of_list):
    for item in list_of_list:
        # Если элемент - список, рекурсивно вызываем генератор и делегируем ему yield
        if isinstance(item, list):
            yield from flat_generator(item)
        # Если элемент - скаляр (не список), просто отдаем его
        else:
            yield item


def test_4():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    assert isinstance(flat_generator(list_of_lists_2), types.GeneratorType)


if __name__ == '__main__':
    test_4()
    print("Тест 4 успешно пройден! Генератор работает с любой вложенностью.")