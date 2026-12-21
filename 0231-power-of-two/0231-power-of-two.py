class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        condition = True
        increase = 0
        while condition:
            if pow(2, increase) < n:
                increase+=1
                continue
            elif pow(2, increase) == n:
                return True
            else: return False