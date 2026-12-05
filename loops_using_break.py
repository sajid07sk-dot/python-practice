neg = 0
pos = 0
zero = 0
while 1:
    num = int(input())
    if num == -1:
        break
    if num>0:
        pos+=1
    elif num < 0:
        neg += 1
    else:
        zero += 1
print(pos)
print(neg)
print(zero)