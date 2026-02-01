a=input()
b=0
for i in a:
    b=b+int(i)
if b%9==0:
    print("VALID")
else:
    print("INVALID")
