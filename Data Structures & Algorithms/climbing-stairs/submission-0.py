class Solution:
    def climbStairs(self, n: int) -> int:
        fib = [0, 1]

        
        i = 2
        while i <= n+2:
            temp = fib[1]
            fib[1] += fib[0]
            fib[0] = temp
            i+=1
        
        return fib[0]





        