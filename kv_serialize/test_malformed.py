import unittest
from kv_serialize import des_str

class TestMalformed(unittest.TestCase):
    def test_missing_quote(self):
        with self.assertRaises(IndexError):
            des_str('{"a\\}')

if __name__ == "__main__":
    unittest.main()
