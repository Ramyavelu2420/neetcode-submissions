class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        new=set(nums)
        longest=0
        for ch in nums:
            if ch-1 not in new:
                start=ch
                count=1
                while start+1 in new:
                    start+=1
                    count+=1
                longest=max(longest,count)
        return longest