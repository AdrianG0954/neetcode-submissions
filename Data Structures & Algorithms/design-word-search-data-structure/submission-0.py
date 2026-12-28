class TrieNode():
    def __init__(self):
        self.children = {}
        self.isEnd = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.isEnd = True
        

    def search(self, word: str) -> bool:
        def helper(currWord, curr):
            for i, c in enumerate(currWord):
                if c == ".":
                    for node in curr.children.values():
                        if helper(currWord[i+1:], node):
                            return True
                if c not in curr.children:
                    return False
                curr = curr.children[c]

            return curr.isEnd

        return helper(word, self.root)
