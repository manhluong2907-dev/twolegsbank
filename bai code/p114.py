def sang_eratos(n):
    is_prime = [True]*(n+1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(n**0.5)+1):
        if is_prime[i]:
            for j in range(i*i, n+1, i):
                is_prime[j] = False
    
    primes = [i for i, prime in enumerate(is_prime) if prime]
    return primes

def nhuan(y):
    return y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)

def count_prime(d, m, y):
    so_ngay = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if nhuan(y):
        so_ngay[2] = 29
    
    ngay = sum(so_ngay[:m]) + d
    if ngay < 2:
        return 0
    else:
        result = len(sang_eratos(ngay))
        return result

d, m, y = map(int,input().split("/"))
print(count_prime(d,m,y))


