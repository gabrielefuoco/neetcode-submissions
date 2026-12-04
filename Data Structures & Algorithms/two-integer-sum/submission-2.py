class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visti={}
        for i,num in enumerate(nums):
            if target-num in visti:
                return [visti[target-num],i]
            visti[num]=i
        

            