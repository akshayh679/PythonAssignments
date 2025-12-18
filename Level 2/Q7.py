l=[7,2,5,1,9,3];l.sort()
n=len(l)
print((l[n//2]+l[n//2-1])/2 if n%2==0 else l[n//2])