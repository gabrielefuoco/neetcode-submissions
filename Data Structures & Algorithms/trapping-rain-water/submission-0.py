class Solution:
    def trap(self, height: List[int]) -> int:
        l,r=0,len(height)-1
        m=0
        maxL,maxR=height[l],height[r]
        while l<r:
            
            if maxL<maxR:
                l+=1
                maxL = max(maxL, height[l])
                m += maxL - height[l]
            else:
                r-=1
                maxR = max(maxR, height[r])
                m += maxR - height[r]
      

        return m