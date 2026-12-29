class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        combos, curSet = [], []


        def helper(x, c):
            if len(c) >= k:
                combos.append(c.copy())
                return
            if x > n:
                return

            c.append(x)
            helper(x+1, c)
            c.pop()
            helper(x+1, c)
            



        helper(1, curSet)

        return combos

            
        