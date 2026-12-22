class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        # if len(s)==len(t):
        #     if sorted(s) == sorted(t):
        #         return True
        # return False
        a = {}
        b = {}
        if len(s) == len(t):
            for i in s:
                if i not in a:
                    a[i] = 1
                else:
                    a[i] += 1
            for j in t:
                if j not in b:
                    b[j] = 1
                else:
                    b[j] += 1
            return a == b
        return False
            

        
                    

                

