from main import logger

import os
import types


# ========== FlatIterator (один уровень вложенности) ==========

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.outer = 0
        self.inner = 0
        return self

    def __next__(self):
        while self.outer < len(self.list_of_list):
            if self.inner < len(self.list_of_list[self.outer]):
                item = self.list_of_list[self.outer][self.inner]
                self.inner += 1
                return item
            self.inner = 0
            self.outer += 1
        raise StopIteration


# ========== flat_generator (один уровень вложенности) с @logger ==========

@logger('previous_homework.log')
def flat_generator(list_of_lists):
    for sublist in list_of_lists:
        for item in sublist:
            yield item


# ========== FlatIterator (любой уровень вложенности) ==========

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.stack = [(self.list_of_list, 0)]
        return self

    def __next__(self):
        while self.stack:
            current_list, pos = self.stack[-1]
            if pos >= len(current_list):
                self.stack.pop()
                continue
            self.stack[-1] = (current_list, pos + 1)
            item = current_list[pos]
            if isinstance(item, list):
                if item:
                    self.stack.append((item, 0))
                continue
            return item
        raise StopIteration


# ========== flat_generator (любой уровень вложенности) с @logger ==========

@logger('previous_homework.log')
def flat_generator(list_of_list):
    for elem in list_of_list:
        if isinstance(elem, list):
            yield from flat_generator(elem)
        else:
            yield elem


# ========== Тесты из предыдущего ДЗ ==========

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


def test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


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
    if os.path.exists('previous_homework.log'):
        os.remove('previous_homework.log')

    print('Запуск тестов с @logger...')
    test_1()
    test_2()
    test_3()
    test_4()
    print('Все тесты пройдены!')

    print('\nСодержимое лога (previous_homework.log):')
    print('=' * 60)

    with open('previous_homework.log', encoding='utf-8') as f:
        print(f.read())