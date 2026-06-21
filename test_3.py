class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.stack = []

    def __iter__(self):
        # При каждом новом вызове итератора сбрасываем стек и кладем туда итератор от главного списка
        self.stack = [iter(self.list_of_list)]
        return self

    def __next__(self):
        # Крутим цикл, пока в стеке есть активные итераторы
        while self.stack:
            try:
                # Берем следующий элемент из итератора, который находится на вершине стека (самый глубокий уровень)
                item = next(self.stack[-1])

                # Если попался список, значит, нужно пойти глубже
                if isinstance(item, list):
                    # Кладем итератор этого нового списка в стек
                    self.stack.append(iter(item))
                else:
                    # Если элемент не список (скаляр), просто возвращаем его
                    return item

            except StopIteration:
                # Если итератор на вершине стека исчерпан (внутренний список закончился),
                # удаляем его из стека, чтобы вернуться на уровень выше
                self.stack.pop()

        # Если стек полностью пуст, значит, мы обошли все уровни вложенности
        raise StopIteration


def test_3():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()
    print("Тест 3 успешно пройден! Итератор работает с любой вложенностью.")