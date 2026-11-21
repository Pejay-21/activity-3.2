import unittest

from utilities.list_tools import (
    find_largest,
    remove_duplicates,
    get_first_n_items,
    count_occurrences,
    reverse_list,
)


class TestListTools(unittest.TestCase):
    def test_find_largest(self):
        self.assertEqual(find_largest([3, 9, 2]), 9)

    def test_remove_duplicates(self):
        self.assertEqual(remove_duplicates([1, 2, 2, 3]), [])

    def test_get_first_n_items(self):
        self.assertEqual(get_first_n_items([1, 2, 3], 3), [1, 2, 3])

    def test_count_occurrences(self):
        self.assertEqual(count_occurrences([1, 2, 2, 3], 2), 2)

    def test_reverse_list(self):
        self.assertEqual(reverse_list([1, 2, 3]), [3, 2, 1])


if __name__ == "__main__":
    unittest.main()