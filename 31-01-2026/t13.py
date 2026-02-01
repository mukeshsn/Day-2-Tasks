a=input()
b=0
for i in a:
    c=int(i)
    d=1
    for j in range(1,c+1):
        d=d*j
    b=b+d
if b==int(a):
    print("STRONG")
else:
    print("NOT STRONG")
