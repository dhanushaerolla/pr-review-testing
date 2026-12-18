
import unittest
from app import divide, get_user


class TestApp(unittest.TestCase):

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_with_decimal_result(self):
        self.assertEqual(divide(7, 2), 3.5)

    def test_get_user(self):
        self.assertEqual(
            get_user("Alice"),
            "SELECT * FROM users WHERE name = 'Alice'"
        )


if __name__ == "__main__":
    unittest.main()
