class Solution(object):
    def majorityElement(self, nums):
        maj = {}
        maxi = 0
        ans = 0
        
        for i in range(len(nums)):
            if nums[i] not in maj:
                maj[nums[i]] = 1
            else:
                maj[nums[i]] += 1
                
        for key in maj:
            if maj[key] > maxi:
                maxi = maj[key]
                ans = key
                
        return ans