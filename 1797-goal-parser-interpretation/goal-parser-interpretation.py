class Solution(object):
    def interpret(self, command):
        """
        :type command: str
        :rtype: str
        """
        string=""
        for i in range(len(command)):
            if command[i].isalpha():
                string+=command[i]
            if command[i]=='(' and command[i+1] == ')':
                string+='o'
        return string