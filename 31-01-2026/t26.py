a=int(input())
b=0
if a<=2:
    b=a*20
elif a<=5:
    b=(2*20)+(a-2)*15
else:
    b=(2*20)+(3*15)+(a-5)*10
print(b)
