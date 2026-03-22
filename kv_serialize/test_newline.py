import unittest
import os
from pathlib import Path
from kv_serialize import serialize_chunked, deserialize_chunked, STORE_T

class TestNewline(unittest.TestCase):
    def test_newline(self):
        kv_store: STORE_T = {"key\n1": "value\n1"}
        base_path = os.path.join(Path(__file__).resolve().parent / "data", "test_newline")
        serialize_chunked(kv_store, base_path)
        res = deserialize_chunked(base_path)
        self.assertEqual(kv_store, res)

if __name__ == "__main__":
    unittest.main()
