class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        steps = [len(matrix[0]), len(matrix)-1]
        r, c, d = 0, -1, 0
        res=[]
        while steps[d%2]:
            for i in range(steps[d%2]):

                r+=directions[d][0]
                c+=directions[d][1]
                res.append(matrix[r][c])
            steps[d%2]-=1
            d+=1
            d%=4
        return res






        