class Time:
    def __init__(s,h,m):s.h=h;s.m=m
    def addTime(s,t):
        m=s.m+t.m;h=s.h+t.h+m//60
        return Time(h,m%60)
    def displayTime(s):print(s.h,"hr",s.m,"min")
    def displayMinute(s):print(s.h*60+s.m)