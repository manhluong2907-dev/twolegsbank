def max_digit(s,k):
    stack =[]
    if k > len(s):
        return 0
    
    for digit in s:
        while k > 0 and stack and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)
    
    if k > 0:
        stack = stack[:-k]
    
    result = "".join(stack)
    return result if result else 0

k = int(input())
s = input()
print(max_digit(s,k))