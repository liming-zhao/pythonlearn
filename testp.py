def TwoSums(input,target):
    leninput = len(input)
    found = {}
    res = []
    for i in range(leninput):
        if target-input[i] in found:
            res.append([input[i], target-input[i]])
        else:
            found[input[i]] = 1
    return res


input=[1,2,5,6,8,3,12,15]
target = 11

result = TwoSums(input,target)
print(result)