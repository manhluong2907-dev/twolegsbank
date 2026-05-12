a = list(map(int,input().split()))
b = list(map(int,input().split()))
c = list(map(int,input().split()))
d = list(map(int,input().split()))
e = list(map(int,input().split()))

def area_tamgiac(p1,p2,p3):
    S = 1/2 * (p1[0]*(p2[1]-p3[1]) + p2[0]*(p3[1]-p1[1]) + p3[0]*(p1[1]-p2[1]))
    return abs(S)
s1 = area_tamgiac(a,b,c) + area_tamgiac(a,c,d)
s2 = area_tamgiac(a,b,d) + area_tamgiac(b,c,d)
s3 = area_tamgiac(a,b,d) + area_tamgiac(a,c,d)
S_tugiac = max([area_tamgiac(a,b,c) + area_tamgiac(a,c,d), area_tamgiac(a,b,d) + area_tamgiac(b,c,d), area_tamgiac(a,b,d) + area_tamgiac(a,c,d)])

if S_tugiac == s1:
    S_e = area_tamgiac(e, a, b) + area_tamgiac(e, b, c) + area_tamgiac(e, c, d) + area_tamgiac(e, d, a)
elif S_tugiac == s2:
    S_e = area_tamgiac(e, b, a) + area_tamgiac(e, a, d) + area_tamgiac(e, d, c) + area_tamgiac(e, c, b)
else:
    S_e = area_tamgiac(e, a, b) + area_tamgiac(e, b, d) + area_tamgiac(e, d, c) + area_tamgiac(e, c, a)

if S_e == S_tugiac:
    print("not outside")
else:
    print("outside")