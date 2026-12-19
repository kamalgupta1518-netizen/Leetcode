class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n=len(cost)
        arr=[0]*(n+1)
        arr[0]=arr[1]=0
        for i in range (2,n+1):
            arr[i]=min(cost[i-1]+arr[i-1],cost[i-2]+arr[i-2])
        return arr[-1]    