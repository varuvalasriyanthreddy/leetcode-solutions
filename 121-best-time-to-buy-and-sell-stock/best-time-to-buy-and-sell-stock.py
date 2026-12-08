class Solution:
    def maxProfit(self, prices: list[int]) -> int:
     mini=prices[0]
     ans=0
     for i in range(1,len(prices)):
            temp=prices[i]-mini
            ans=max(ans,temp)
            mini=min(mini,prices[i])
     return ans