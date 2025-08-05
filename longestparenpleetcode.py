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
        stack = []li
        for i in range(lens):
            if i == 0:
                stack.append((s[i],i))
            elif len(stack) > 0 and s[i] == ')':
                if stack[-1][0] == '(':
                      stack.pop()
                else:
                   stack.append((s[i],i))
            else:
                 stack.append((s[i],i))
        print(stack)

        if len(stack) == 0:
            return lens
 
        maxlen = 0
        pre = -1
        for i in range(len(stack)):
            if stack[i][1] - pre -1 > maxlen:
                maxlen =  stack[i][1] - pre -1
            pre = stack[i][1]

        res = maxlen if (maxlen > lens - pre -1) else lens-pre -1


        return res
                    




           

        