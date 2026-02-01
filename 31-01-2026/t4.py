a=int(input())
b=200
if a<5:
    print(0)
elif a<=12:
    print(b//2)
elif a<=59:
    print(b)
else:
    print(b-(b*30)//100)
