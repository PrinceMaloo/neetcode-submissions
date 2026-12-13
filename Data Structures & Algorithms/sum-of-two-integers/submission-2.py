class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xffffffff
        a = a & mask
        b = b & mask
        carry = 0
        res, i = 0, 0
        while a or b:
            val = carry ^ (a&1) ^ (b&1)
            if(((carry & 1) and (1 & a)) or ((carry & 1) and (1 & b)) or ((a & 1) and (b & 1))):
                carry = 1
            else:
                carry = 0
            res += (2**i)*val
            i += 1
            a = a >> 1
            b = b >> 1

        res += (2**i)*carry
                
        while res >= 2**31:
            res -= 2**32

        return res

        