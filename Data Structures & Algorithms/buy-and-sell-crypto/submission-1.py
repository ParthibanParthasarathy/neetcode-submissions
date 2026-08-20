class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max = 0
        maxLoc = 0
        min = 101
        for index, i in enumerate(prices):
            if i<min:
                min = i

            elif i-min > max:
                maxLoc = index
                max = i-min

        return max

            

        