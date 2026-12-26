class TrieNode:
    def __init__(self):
        self.word = False
        self.children = {}

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def add_word(self, word):
        curr = self.root
        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()
            
            curr = curr.children[w]
        
        curr.word = True
    
    def search(self, word) -> (bool, bool):
        curr = self.root
        for w in word:
            if w not in curr.children:
                return (False, False)
            
            curr = curr.children[w]
        
        return (curr.word, True)

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        rows, cols = len(board), len(board[0])
        result = set()

        for word in words:
            trie.add_word(word)
        
        def dfs(r, c, word):
            if min(r, c) < 0 or r >= rows or c >= cols or (r,c) in visit:
                return 
            
            visit.add((r,c))
            word += board[r][c]
            res = trie.search(word)
            if(res[0]):
                result.add(word)
            elif(not res[1]):
                visit.remove((r,c))
                return
                
            neighbours = [[0,-1], [0, 1], [-1,0], [1,0]]
            for dr, dc in neighbours:
                nr, nc = r + dr, c + dc
                dfs(nr, nc, word)
            
            visit.remove((r,c))

        
        for i in range(len(board)):
            for j in range(len(board[0])):
                visit = set()
                dfs(i, j, "")

        return list(result)
        