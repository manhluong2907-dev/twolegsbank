def chia_mang(n, k, arr):
    if n % (1+k) == 0:
        n1 = n//(1+k)
        n2 = n - n1
        print(n1, n2)
    else:
        print("NO")

n, k = map(int,input().split())
arr = list(map(int,input().split()))
chia_mang(n, k, arr)