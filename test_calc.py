import unittest

from calc import media


class MediaTests(unittest.TestCase):
    def test_calculates_arithmetic_mean(self) -> None:
        self.assertEqual(media([1, 2, 3]), 2)
        self.assertEqual(media([1.5, 2.5]), 2)

    def test_accepts_iterables(self) -> None:
        self.assertEqual(media(value for value in [2, 4, 6]), 4)

    def test_empty_iterable_returns_zero(self) -> None:
        self.assertEqual(media([]), 0)
        self.assertEqual(media(iter(())), 0)

    def test_rejects_boolean_values(self) -> None:
        with self.assertRaisesRegex(TypeError, "integers or floats"):
            media([1, True])

    def test_rejects_non_numeric_values(self) -> None:
        with self.assertRaisesRegex(TypeError, "integers or floats"):
            media([1, "2"])

    def test_rejects_non_iterable_input(self) -> None:
        with self.assertRaisesRegex(TypeError, "iterable"):
            media(42)


if __name__ == "__main__":
    unittest.main()
