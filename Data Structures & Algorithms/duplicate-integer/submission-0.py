class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numSeen = set()
        for i in nums:
            if i in numSeen:
                return True;
            numSeen.add(i)
        return False
        