n=int(input())
ans = []
k = 1
while k*(k+1)//2 <= n:
    tu_so = 2*n - k*(k-1) 
    if tu_so % (2*k) == 0:
        a = tu_so // (2*k)
        if a > 0:
            ans.append(list(range(a, a+k)))
    k += 1
result = ans[-1]
if result[0] == 1:
    print("YES")
else:
    print("NO")
