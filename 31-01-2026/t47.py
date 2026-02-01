a=int(input())
b=0
for i in range(a):
    c=int(input())
    if c>45:
        b=1
        break
if b==1:
    print("ALERT")
else:
    print("SAFE")
