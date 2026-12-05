#Finding Fabonacci series using recursive funtions

def   Fabonacci(n):
    if n<=1:
        return n
    else:
        return Fabonacci(n-2) + Fabonacci(n-1)
n = int(input())
print("Fabonacci series:",Fabonacci(n))