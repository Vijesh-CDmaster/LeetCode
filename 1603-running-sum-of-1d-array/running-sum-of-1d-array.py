class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        la=[]
        for i in range(len(nums)):
            if i == 0:
                la.append(nums[i])
            else:
                c=la[-1]+nums[i]
                la.append(c)
        return la