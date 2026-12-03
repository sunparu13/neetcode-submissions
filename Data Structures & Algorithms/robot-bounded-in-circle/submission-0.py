class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        direction = [(0,1), (1, 0), (0,-1), (-1,0)]
        x, y=0,0
        d = 0
        for ins in instructions:
            if ins == "G":
                x += direction[d][0]
                y += direction[d][1]
            elif ins == "L":
                d=(d+3)%4
            else:
                d=(d+1)%4
        return (x,y)==(0,0) or d!=0
        
