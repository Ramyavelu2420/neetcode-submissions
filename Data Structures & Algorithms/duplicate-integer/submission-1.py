class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash=set()
        for i in range(len(nums)):
            hash.add(nums[i])
        if len(hash)==len(nums):
            return False
        else:
            return True