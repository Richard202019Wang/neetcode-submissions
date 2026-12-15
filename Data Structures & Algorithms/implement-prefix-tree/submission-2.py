class PrefixTree:
    class Trie:
        def __init__(self):
            self.trie = {}
            self.is_end = False

    def __init__(self):
        self.root = self.Trie()

    def insert(self, word: str) -> None:
        cur = self.root
        for char in word:
            if char not in cur.trie:
                cur.trie[char] = self.Trie()
            cur = cur.trie[char]
        cur.is_end = True
                

    def search(self, word: str) -> bool:
        cur = self.root
        for char in word:
            if char not in cur.trie:
                return False
            cur = cur.trie[char]
        return cur.is_end 

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for char in prefix:
            if char not in cur.trie:
                return False
            cur = cur.trie[char]
        return True

        
        