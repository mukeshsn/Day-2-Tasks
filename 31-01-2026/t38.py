a=int(input())
b=int(input())
for i in range(b):
    if a>0:
        print("BOOKED")
        a=a-1
    else:
        print("HOUSEFULL")
        break
if a>0:
    print(a)
