class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total=0
        set_sum = 0
        hash_sum = {0:1}
        for num in nums:
            set_sum += num
            diff = set_sum-k

            total += hash_sum.get(diff, 0)
            hash_sum[set_sum]= 1+hash_sum.get(set_sum, 0)   #update hash sum
        return total
        