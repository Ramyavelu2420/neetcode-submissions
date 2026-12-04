class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i,n in enumerate(nums):
            new=target-n
            if new in seen:
                return [seen[new],i]
            seen[nums[i]]=i
        