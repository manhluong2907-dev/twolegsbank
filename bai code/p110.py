v1, v2 = map(int,input().split())
delta_t = int(input())
d = int(input())
if v1 >= v2:
    print("INF")
else:
    t = delta_t*v1/(v2-v1)
    t_den = d / v2
    print(t, t_den)