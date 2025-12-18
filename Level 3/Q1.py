with open("doc.txt") as f:
    print([w for w in f.read().split() if len(w)%2==0])