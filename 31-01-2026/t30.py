a=int(input())
if a<10000:
    b=a*0.03/12
elif a<=50000:
    b=a*0.05/12
else:
    b=a*0.07/12
print(b)
