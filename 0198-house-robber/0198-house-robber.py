class Solution:
          
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        arr=[-1]*(n)
        def rib(i):
            if i==0:
                return nums[0]
            if i==1:
                return max(nums[0],nums[1])
            if arr[i] !=-1:
                return arr[i]    
            arr[i]=max(nums[i]+rib(i-2),rib(i-1)) 
            return arr[i] 
        return rib(len(nums)-1)

        
        