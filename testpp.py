class Solution(object):
    def threeSum(self, input):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        leninput = len(input)
        #found = {}
        res = []

        for i in range(leninput-1):
            target = 0 - input[i]
            found = {}
            for  j  in range(i+1, leninput):
                if target-input[j] in found:
                    cur = sorted([input[i], input[j],target-input[j]])
                    #res.append([input[i], input[j],target-input[j]])
                    if cur not in res:
                        res.append(cur)
                    
                else:
                    found[input[j]] = 1

        return res




input=[1,3,-5,6,-8,3,2,5]
target = 11

result = threesums(input)
print(result)

