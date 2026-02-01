a=input()
b=len(a)
c=b//2
d=0
e=0
for i in range(c):
    d=d+int(a[i])
for i in range(c,b):
    e=e+int(a[i])
if d==e:
    print("BALANCED")
else:
    print("NOT BALANCED")
