a=input()
b=int(a[::-1])
c=0
for i in range(1,b+1):
    if b%i==0:
        c=c+1
if c==2:
    print("PRIME")
else:
    print("NOT PRIME")
