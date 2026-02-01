a=int(input())
b=int(input())
c=int(input())
b=b+c
a=a+(b//60)
b=b%60
a=a%24
print(a,b)
