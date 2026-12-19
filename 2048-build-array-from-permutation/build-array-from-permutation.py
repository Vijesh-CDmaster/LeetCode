class Solution(object):
    def buildArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        empty=[]
        for i in range(len(nums)):
            empty.append(nums[nums[i]])
        return empty

