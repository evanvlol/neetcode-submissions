import random
class Solution:

    def __init__(self, nums: list[int]):
        self.nums = list(nums)
        self.original = list(nums)
        

    def reset(self) -> list[int]:
        return self.original
        

    def shuffle(self) -> list[int]:
        random.shuffle(self.nums)
        return self.nums

        


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.reset()
# param_2 = obj.shuffle()

