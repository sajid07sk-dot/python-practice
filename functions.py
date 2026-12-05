def fact(n):
    f = 1
    if n == 0 or n== 1:
        return 1
    else:
        for i in range(1,n+1):
            f = f*i
        return f
s = 0
n = int(input())
for i in range(1,n+1):
    s = s+ (i**i /fact(i))
print(s)
# My first edit on GitHub
