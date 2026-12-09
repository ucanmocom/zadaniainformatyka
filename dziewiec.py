n = int(input())
y = -1
h = -1

while  n > 0:
    y = int(input())
    if y < h:
        print('nie')
        exit
    else:
        h = y
    n = n - 1


