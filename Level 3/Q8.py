def d(x):
    p=[i for i in x.split("0") if i]
    return {"first_name":p[0],"last_name":p[1],"id":p[2]}
print(d("Robert000Smith000123"))