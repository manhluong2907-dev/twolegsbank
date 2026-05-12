s =input()
dic = {"I":1, "V":5, "X":10, "L":50, "C":100, "D":500, "M":1000}
total = 0
for i in s:
    if i in dic:
        total += dic[i]
print(total)