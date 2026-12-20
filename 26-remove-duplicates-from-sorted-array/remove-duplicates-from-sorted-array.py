class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        re=[]
        for i in range(len(nums)):
            if nums[i] not in re :
                re.append(nums[i])
        nums[:]=re
        return len(re)