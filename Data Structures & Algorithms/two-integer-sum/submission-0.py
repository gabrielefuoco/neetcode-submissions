class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range (len(nums)):
            mancante=target-nums[i]
            for j in range(i,len(nums)):
                if j!=i and nums[j]==mancante:
                    return [i,j]
            