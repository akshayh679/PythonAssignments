a=[1,2,3,4,5];k=6;c=0
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==k:c+=1
print(c)