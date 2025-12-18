n=7;p=[];i=1
while True:
    v=2*i-1
    if sum(p)+v>n:break
    p.append(v);i+=1
print(p)