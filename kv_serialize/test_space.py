import unittest
import os
from pathlib import Path
from kv_serialize import serialize_chunked, deserialize_chunked, STORE_T

class TestSpace(unittest.TestCase):
    def test_space(self):
        kv_store: STORE_T = {"key 1": "value 1", "key 2": "value 2"}
        base_path = os.path.join(Path(__file__).resolve().parent / "data", "test_space")
        serialize_chunked(kv_store, base_path)
        res = deserialize_chunked(base_path)
        self.assertEqual(kv_store, res)

if __name__ == "__main__":
    unittest.main()
