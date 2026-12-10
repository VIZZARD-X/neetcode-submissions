from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        cou=Counter(nums)
        for i in cou.values():
            if i>=2:
                return True
        return False