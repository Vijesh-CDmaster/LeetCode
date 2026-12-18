class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        uni={}
        for i in range(len(s)):
            if s[i] not in uni:
                uni[s[i]]=1
            else:
                uni[s[i]]+=1
        for j in range(len(s)):
            if uni[s[j]] == 1:
                return j
        return -1