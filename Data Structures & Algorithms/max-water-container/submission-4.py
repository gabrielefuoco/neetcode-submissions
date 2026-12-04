class Solution:
    def calculateAmount (self, i: (int,int), j:(int,int) )->int:
        width=j[0]-i[0]
        heights=min(i[1],j[1])
        return heights*width

    def maxArea(self, heights: List[int]) -> int:
        m=0

        l,r=0,len(heights)-1
        while l<r:
            m = max(m, self.calculateAmount((l, heights[l]), (r, heights[r])))
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1


        return m