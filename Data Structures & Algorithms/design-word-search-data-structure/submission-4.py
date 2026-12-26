class TrieNode:
    def __init__(self):
        self.word = False
        self.children = {}

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()
            
            curr = curr.children[w]
        
        curr.word = True
        

    def search(self, word: str) -> bool:
        def dfs(node, index):
            for i in range(index, len(word)):
                w = word[i]
                if  w == '.':
                    if not node.children:
                        return False

                    for n in node.children.values():
                        if(dfs(n, i + 1)):
                            return True

                    return False              
                elif(w not in node.children):
                    return False
                else:
                    node = node.children[w]
                      
            return node.word
        
        return dfs(self.root, 0)
                    

                


        
