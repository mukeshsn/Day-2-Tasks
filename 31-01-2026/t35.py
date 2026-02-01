a=input()
b=0
for i in a:
    b=b+int(i)
if len(a)==4 and b>15:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")
