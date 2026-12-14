class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        l, r = 0, len(matrix[0]) - 1
        top, bottom = 0, len(matrix) - 1
        result = []
        while l <= r and top <= bottom:
            for i in range(l, r):
                result.append(matrix[top][i])
            
            for j in range(top, bottom):          
                result.append(matrix[j][r])
            
            for k in range(r, l, -1):      
                result.append(matrix[bottom][k])
                if top == bottom:
                    break
            
            for m in range(bottom, top, -1):              
                result.append(matrix[m][l])
                if l == r:
                    break
            
            if l == r and top == bottom:
                result.append(matrix[l][r])
            l += 1
            r -= 1
            top += 1
            bottom -= 1
        
        return result


        