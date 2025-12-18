def r(s):
    o="";c=1
    for i in range(1,len(s)):
        if s[i]==s[i-1]:c+=1
        else:o+=s[i-1]+str(c);c=1
    return o+s[-1]+str(c)
print(r("wwwwaaadebbbbbw"))