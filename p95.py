n = int(input())
dodai=0
a = 0
for i in range(2,int((2*n)**(1/2)+1)):
    b = n - i*(i-1)//2
    if b % i == 0 and b>0:
        k = b//i
        if i > dodai:
            dodai = i
            a = k
for i in range (a, dodai+1):
    print(i, end = " ")