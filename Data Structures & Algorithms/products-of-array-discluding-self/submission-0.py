class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre =[]
        suff = []
        p=1 
        for i in range(len(nums)):
            pre.append(p)
            p *= nums[i]
        
        s=1
        for k in range(len(nums)-1,-1,-1):
            suff.append(s)
            s *= nums[k]

        suff.reverse()
        prod=[]
        for i in range(len(nums)):
            prod.append(suff[i]*pre[i])
        
        return prod
