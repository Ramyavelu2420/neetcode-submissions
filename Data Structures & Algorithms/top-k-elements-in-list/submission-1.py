class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict={}
        for n in nums:
            if n in dict:
                dict[n]=dict[n]+1
            else:
                dict[n]=1
        sorted_count=sorted(dict,key=dict.get,reverse=True)
        return(sorted_count[:k])