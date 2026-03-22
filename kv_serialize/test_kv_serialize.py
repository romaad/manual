from pathlib import Path
import unittest
import os

# import shutil

# import tempfile
from kv_serialize import STORE_T, serialize_chunked, deserialize_chunked


class TestKVSerialize(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for test output
        # self.test_dir = tempfile.mkdtemp()
        self.test_dir = Path(__file__).resolve().parent / "data"

        self.base_path = os.path.join(self.test_dir, "test_store")

    def tearDown(self):
        # Clean up the temporary directory
        # shutil.rmtree(self.test_dir)
        pass

    def test_basic_serialization(self):
        # Small dictionary (fits in one chunk)
        kv_store: STORE_T = {"key1": "value1", "key2": 42, "key3": "[1, 2, 3]"}

        serialize_chunked(kv_store, self.base_path)
        result = deserialize_chunked(self.base_path)

        self.assertEqual(kv_store, result)
        self.assertTrue(os.path.exists(f"{self.base_path}_metadata.json"))
        self.assertTrue(os.path.exists(f"{self.base_path}_chunk_0"))

    def test_large_serialization_chunking(self):
        # Large dictionary to force multiple chunks (CHUNK_SIZE is 1024)
        kv_store: STORE_T = {f"key_{i}": "A" * 100 for i in range(50)}

        serialize_chunked(kv_store, self.base_path)
        result = deserialize_chunked(self.base_path)

        self.assertEqual(kv_store, result)

        # Verify that multiple chunks were actually created
        self.assertTrue(os.path.exists(f"{self.base_path}_metadata.json"))
        self.assertTrue(os.path.exists(f"{self.base_path}_chunk_0"))
        self.assertTrue(os.path.exists(f"{self.base_path}_chunk_1"))


if __name__ == "__main__":
    unittest.main()
