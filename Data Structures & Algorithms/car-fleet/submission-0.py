class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack=[]
        car=[]
        for i in range (len (position)):
            car.append((position[i], speed[i],(target-position[i])/speed[i]))
        car.sort(reverse=True)
        for i in range (len(car)):
            if not stack or car[i][2]>stack[-1]:
                stack.append(car[i][2])

        return len(stack)