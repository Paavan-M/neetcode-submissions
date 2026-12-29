class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums1 = set(nums)
        long = 0
        for num in nums1:
            if num-1 not in nums1:
                count =1 
                while num+count in nums1:
                    count +=1

                long = max(long,count)

        return long