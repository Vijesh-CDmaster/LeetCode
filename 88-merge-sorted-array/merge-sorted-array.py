class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        bo=[]
        for i in range(m):
            bo.append(nums1[i])


        for j in range(n):
            bo.append(nums2[j])
        nums1[:] = sorted(bo)