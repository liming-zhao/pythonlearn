class Solution(object):
    def longestValidParentheses(self, s):
        """
        :type s: str
        :rtype: int
        """
        cl = 0
        cr = 0
        maxcount = 0
        curcount = 0
        lens = len(s)
        stack = []
        for i in range(lens):
            if i == 0:
                if s[i] == '(':
                   stack.append('(')
            elif s[i] == ')': 
                   if len(stack) >= 1:
                      stack.pop()
                      curcount = curcount + 2
                   else:
                      if curcount > maxcount:
                          maxcount = curcount
                      curcount = 0
            elif s[i] == '(':
                   stack.append('(')
        if curcount > maxcount:
            maxcount = curcount

        return maxcount
                    