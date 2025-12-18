def f(N,S):
    o=set();a=N;w=0
    for c in S:
        if c not in o and a>0:o.add(c);a-=1
        elif c not in o:w+=1
        else:o.remove(c);a+=1
    return w
print(f(3,"GACCBDDBAGEE"))