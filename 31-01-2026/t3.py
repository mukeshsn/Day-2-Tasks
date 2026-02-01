a=input()
b=0
for i in a:
    b=b+int(i)
if b%3==0 and int(a[-1])%2==0:
    print("VALID")
else:
    print("INVALID")
