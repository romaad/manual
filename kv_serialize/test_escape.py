import unittest
from kv_serialize import des_str

class TestEscape(unittest.TestCase):
    def test_invalid_escape(self):
        with self.assertRaises(AssertionError) as context:
            des_str('{"a":"\\z"}')
        print(context.exception)

if __name__ == "__main__":
    unittest.main()
