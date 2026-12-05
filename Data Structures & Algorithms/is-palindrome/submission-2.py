class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1

        def isAlphanumeric(s):
            return (ord('A') <= ord(s) <= ord('Z') or ord('a') <= ord(s) <= ord('z') or ord('0') <= ord(s) <= ord('9'))


        while(i < j):
            if(not isAlphanumeric(s[i])):
                i += 1
                continue
            elif(not isAlphanumeric(s[j])):
                j -= 1
                continue
            else:
                if(s[i].lower() != s[j].lower()):
                    return False
                
            i += 1
            j -= 1
        
        return True
                