class Solution:
    def isHappy(self, n: int) -> bool:
        #check the cyclic
        slow, fast = n, self.sum_value(n)
        while slow!=fast:
            fast = self.sum_value(fast)
            fast = self.sum_value(fast)
            slow = self.sum_value(slow)
        if fast==1:
            return True
        else:
            return False


    def sum_value(self, n:int) -> int:
        out = 0
        while n:
            digit = n%10
            digit = digit**2
            out +=digit
            n= n//10
        return out

        