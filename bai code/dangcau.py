a, b = map(str,input().split())
def dang_cau(a: str, b: str):
    if len(a) != len(b):
        return False
    anhxa ={}
    used = []
    for i in range(len(a)):
        char_a = a[i]
        char_b = b[i]
        if char_a not in anhxa:
            if char_b in used:
                return False
            anhxa[char_a] = char_b
            used.append(char_b)
        else:
            if anhxa[char_a] != char_b:
                return False
    return True
print(dang_cau(a, b))
