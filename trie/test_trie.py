import unittest
from trie import Trie


class TestTrie(unittest.TestCase):
    def test_basic_insert_and_search(self):
        trie = Trie([])
        trie.insert("apple")
        self.assertTrue(trie.search("apple"))
        self.assertFalse(trie.search("app"))  # Prefix exists, but not the full word

    def test_init_with_list(self):
        trie = Trie(["hello", "world"])
        self.assertTrue(trie.search("hello"))
        self.assertTrue(trie.search("world"))
        self.assertFalse(trie.search("hell"))

    def test_delete_existing_word(self):
        trie = Trie(["bat", "batman"])
        self.assertTrue(trie.search("batman"))
        trie.delete("batman")
        self.assertFalse(trie.search("batman"))
        self.assertTrue(trie.search("bat"))  # "bat" should still be there

    def test_delete_non_existent_word(self):
        trie = Trie(["cat"])
        trie.delete("dog")  # Should not raise an error
        self.assertTrue(trie.search("cat"))

    def test_insert_overlapping_words(self):
        trie = Trie([])
        trie.insert("car")
        trie.insert("card")
        self.assertTrue(trie.search("car"))
        self.assertTrue(trie.search("card"))

    def test_delete_prefix_word_preserves_longer_word(self):
        trie = Trie(["car", "card"])
        trie.delete("car")
        self.assertFalse(trie.search("car"))
        self.assertTrue(trie.search("card"))  # "card" should still be intact

    def test_search_empty_string(self):
        trie = Trie([])
        self.assertFalse(trie.search(""))
        trie.insert("")
        # Depending on implementation, empty string might be supported or ignored.
        # Usually, it's considered terminal at root.
        self.assertFalse(trie.search(""))


if __name__ == "__main__":
    unittest.main()
