n = int(input())
l = 0 
r = 0
h = 0 
s = 1
#l - ostatnio podana liczba
#r - nowa licba
#h - najdluzszy streak
#s - aktualny - streak 
 


while n > 0:
    r = int(input())
    if l == r:
        s = s + 1
    else:
        s = 1
    if s > h:
        h = s
    l = r
    n = n - 1


print(h)
