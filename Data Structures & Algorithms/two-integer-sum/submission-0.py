class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        validNums = {}
        for i,n in enumerate(nums):
            diff = target-n
            if diff in validNums:
                return [validNums[diff], i]
            validNums[n]=i

            

        