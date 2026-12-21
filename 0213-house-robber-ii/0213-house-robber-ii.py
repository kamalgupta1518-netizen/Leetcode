class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums)==1:
            return nums[0]
        def rib(i,a:list[int],arr:list[int]):
            
            if i ==0:
                return a[0]
            if i==1:
                return max(a[0],a[1])
            if arr[i]!=-1:
                return arr[i]
            arr[i]=max(a[i]+rib(i-2,a,arr),rib(i-1,a,arr))
            return arr[i]  
        nums1=nums[0:-1]
        nums2=nums[1:]              
        ans1=rib(len(nums1)-1,nums1,[-1]*len(nums1))
        ans2=rib(len(nums2)-1,nums2,[-1]*len(nums2))
        return max(ans1,ans2)