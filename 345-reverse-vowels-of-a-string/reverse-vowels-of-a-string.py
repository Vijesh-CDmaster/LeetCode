class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        s = list(s)
        emp = []
        for i in range(len(s)):
            if s[i] in "AEIOUaeiou":
                emp.append(i)
        for j in range(len(emp) // 2):
            s[emp[j]], s[emp[-1-j]] = s[emp[-1-j]], s[emp[j]]
        return "".join(s)