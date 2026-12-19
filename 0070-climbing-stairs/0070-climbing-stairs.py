class Solution:
    def climbStairs(self, n: int) -> int:
        arr=[0]*(n+2)
        arr[n+1]=0
        arr[n]=1
        for i in range (n-1,-1,-1):
            arr[i]=arr[i+1]+arr[i+2]
        return arr[0]    