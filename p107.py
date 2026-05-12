a = list(map(int, input().split()))
cross_product = (a[2]-a[0])*(a[5]-a[1]) - (a[3]-a[1])*(a[4]-a[0])
if cross_product  == 0:
    print(1)
else:
    print(0)