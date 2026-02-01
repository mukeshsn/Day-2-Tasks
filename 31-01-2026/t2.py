a=int(input())
b=int(input())
if b%100==0 and b<=a and a-b>=500:
    print("SUCCESS")
else:
    print("REJECTED")
