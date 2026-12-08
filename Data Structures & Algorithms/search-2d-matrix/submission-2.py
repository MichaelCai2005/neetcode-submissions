class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # bs in the m rows then bs in each lsit of size n 
        l,r = 0, len(matrix) - 1
         

        while l <= r:
            m = l + (r-l)//2

            if target > matrix[m][-1]:
                l = m + 1
            elif target < matrix[m][0]:
                r = m -1
            else:
                break
        if l > r:
            return False
        
        L, R = 0, len(matrix[0]) - 1
        while L <= R:
            M = L + (R-L)//2

            if target > matrix[m][M]:
                L = M + 1
            elif target < matrix[m][M]:
                R = M -1
            else:
                return True
        return False
        
