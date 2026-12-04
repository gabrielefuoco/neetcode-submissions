class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r=0,len(nums)

        while l<r:
            i=l+(r-l)//2
            if nums[i]==target:
                return i
            elif nums[i]>target:
                r=i
            else:
                l=i+1
        return -1