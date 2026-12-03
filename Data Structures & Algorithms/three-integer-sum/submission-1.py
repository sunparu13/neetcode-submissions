class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        collect = []

        for i, num in enumerate(nums):
            if num>0:
                break
            if i>0 and num == nums[i-1]:
                continue

            l= i +1
            r = len(nums)-1

            while l<r:
                all_sum = num + nums[l] + nums[r]
                if all_sum >0:
                    r-=1
                elif all_sum<0:
                    l+=1
                else:
                    collect.append([num,nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1

        return collect