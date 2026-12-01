class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        stack = []

        for a in asteroids:
            survived = True
            while stack and (a < 0 and stack[-1] > 0):
                if abs(a) > abs(stack[-1]):
                    stack.pop()
                elif abs(a) == abs(stack[-1]):
                    stack.pop()
                    survived = False
                    break
                elif abs(a) < abs(stack[-1]):
                    survived = False
                    break 
            if survived:
                stack.append(a)    
        
        return stack


                    
        