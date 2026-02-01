a=int(input())
b=0
if a<=5:
    b=a*10
elif a<=15:
    b=(5*10)+(a-5)*8
else:
    b=(5*10)+(10*8)+(a-15)*6
print(b)
