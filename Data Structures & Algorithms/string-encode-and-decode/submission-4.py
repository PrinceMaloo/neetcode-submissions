class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for string in strs:
            result += (str(len(string)) + '*' + string) 

        return result

    def decode(self, s: str) -> List[str]:
        if(not s):
            return []

        i = 0
        result = []
        while(i < len(s)):
            count = ''
            while(s[i] != '*'):
                count += s[i]
                i += 1
            
            print("count", count)
            word = s[i + 1 :i + int(count) + 1]
            result.append(word)
            i = i + int(count) + 1
        
        return result


            


