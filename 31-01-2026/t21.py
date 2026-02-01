a=float(input())
b=float(input())
c=a*b
d=int(c)%10
if d<=4:
    c=c-d
else:
    c=c+(10-d)
print(int(c))
