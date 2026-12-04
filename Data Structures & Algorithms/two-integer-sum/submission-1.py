class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visti={}
        for i in range (len(nums)):
            mancante=target-nums[i]
            if mancante in visti:
                return [visti[mancante],i]
            else:
                visti[nums[i]]=i


            