a=input()
b=0
c=1
for i in a:
    b=b+int(i)
    c=c*int(i)
if b%2==0 and c%3==0:
    print("VALID")
else:
    print("INVALID")
