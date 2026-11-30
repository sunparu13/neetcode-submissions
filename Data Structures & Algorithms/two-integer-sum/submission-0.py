class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_index = {}
        for i, num in enumerate(nums):
            rest=target-num
            if rest in hash_index:
                return[hash_index[rest], i]
            hash_index[num]=i
            


        