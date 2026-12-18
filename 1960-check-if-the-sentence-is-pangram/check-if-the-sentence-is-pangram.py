class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        count=0
        sentence=list(set(sentence))
        for i in range(len(sentence)):
            if sentence[i] in "qwertyuiopasdfghjklzxcvbnmqwQWERTYUIOPLKJHGFDSAZXCVBNM":
                count+=1
        if count == 26:
            return True
        return False
