import unittest

from bill_splitter import split_bill


class SplitBillTests(unittest.TestCase):
    def test_equal_split_is_rounded_to_cents(self):
        result = split_bill(100, ['Ann', 'Bob', 'Joe'])
        self.assertEqual(result, {'Ann': 33.33, 'Bob': 33.33, 'Joe': 33.33})

    def test_equal_split_exact_amount(self):
        result = split_bill(150, ['Ann', 'Bob', 'Joe'])
        self.assertEqual(result, {'Ann': 50.0, 'Bob': 50.0, 'Joe': 50.0})

    def test_lucky_friend_pays_nothing(self):
        result = split_bill(100, ['Ann', 'Bob', 'Joe'], lucky='Bob')
        self.assertEqual(result, {'Ann': 50.0, 'Bob': 0, 'Joe': 50.0})

    def test_lucky_friend_with_negative_bill(self):
        result = split_bill(-60, ['Ann', 'Bob', 'Joe'], lucky='Ann')
        self.assertEqual(result, {'Ann': 0, 'Bob': -30.0, 'Joe': -30.0})

    def test_single_lucky_friend_pays_nothing(self):
        self.assertEqual(split_bill(100, ['Ann'], lucky='Ann'), {'Ann': 0})

    def test_duplicate_names_are_merged(self):
        self.assertEqual(split_bill(90, ['Ann', 'Bob', 'Ann']), {'Ann': 45.0, 'Bob': 45.0})


if __name__ == "__main__":
    unittest.main()
