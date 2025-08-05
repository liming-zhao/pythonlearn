  def countnum(self, strnum):
        #print("strnum=", strnum)
        lenstr = len(strnum)
        
        if lenstr == 1:
            return "1" + strnum
    
        else:
             count  =1
             res=""
             pre = "x"
             for i in range(1,lenstr):
                
                if strnum[i] != strnum[i-1]:
                    res = res + str(count) + strnum[i-1]
                    count = 1
                    
                elif i != lenstr - 1:
                    count = count + 1
                else:
                    count = count + 1
                    res = res + str(count) + strnum[i-1]
    
                print("i=",i)
                print("res=", res)

        return res

