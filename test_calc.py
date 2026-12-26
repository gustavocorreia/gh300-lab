import unittest

from calc import fibonacci


class FibonacciTests(unittest.TestCase):
    def test_returns_first_n_fibonacci_terms(self) -> None:
        self.assertEqual(fibonacci(7), [0, 1, 1, 2, 3, 5, 8])

    def test_zero_terms_returns_empty_list(self) -> None:
        self.assertEqual(fibonacci(0), [])

    def test_rejects_negative_term_count(self) -> None:
        with self.assertRaises(ValueError):
            fibonacci(-1)

    def test_rejects_non_integer_term_count(self) -> None:
        for value in (2.5, "3", True):
            with self.subTest(value=value), self.assertRaises(TypeError):
                fibonacci(value)


if __name__ == "__main__":
    unittest.main()
