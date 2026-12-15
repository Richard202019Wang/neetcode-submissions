class Trie:
    def __init__(self):
        self.trie = {}
        self.is_end = False
class WordDictionary:

    def __init__(self):
        self.root = Trie()

    def addWord(self, word: str) -> None:
        cur = self.root
        for char in word:
            if char not in cur.trie:
                cur.trie[char] = Trie()
            cur = cur.trie[char]
        cur.is_end = True

    def search(self, word: str) -> bool:
        def dfs(j, root):
            if j == len(word):
                return root.is_end
            
            cur = word[j]
            if cur == ".":
                for char in root.trie.values():
                    if dfs(j + 1, char):
                        return True
                return False
            else:
                if cur not in root.trie:
                    return False
                return dfs(j + 1, root.trie[cur])
        
        return dfs(0, self.root)
