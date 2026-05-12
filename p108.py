r = float(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))
c = list(map(int,input().split()))
d = list(map(int,input().split()))

s_max_hcn = r**2
def khoang_cach(p1, p2):
    return (p1[0] - p2[0])**2 + (p1[1]-p2[1])**2

do_dai = [khoang_cach(a,b), khoang_cach(a,c), khoang_cach(a,d)]
do_dai.sort()

canh1 = do_dai[0]**(1/2)
canh2 = do_dai[1]**(1/2)

s_hcn = canh1 * canh2

if s_max_hcn < s_hcn:
    print(">")
elif s_max_hcn == s_hcn:
    print("=")
else:
    print("<")
