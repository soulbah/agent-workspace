import unittest
from checkout import total


class CheckoutTests(unittest.TestCase):
    def test_normal_order(self):
        self.assertEqual(total(2500, 500, 300), 2300)

    def test_discount_cannot_make_merchandise_negative(self):
        self.assertEqual(total(500, 900, 300), 300)

    def test_rejects_negative_amounts(self):
        with self.assertRaises(ValueError):
            total(100, -1, 0)

    def test_requires_integer_cents(self):
        for order in [(1.5, 0, 0), (500, 1.5, 0), (500, 0, 1.5), (True, 0, 0)]:
            with self.subTest(order=order), self.assertRaises(TypeError):
                total(*order)


if __name__ == "__main__":
    unittest.main()
