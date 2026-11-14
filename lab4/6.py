a=int(input())
b=int(input())
c=int(input())
d=int(input())
if 0 <= a <= 255 and 0 <= b <= 255 and 0 <= c <= 255 and 0 <= d <= 255 :
    if a == 0 and b == 0 and c == 0 and d == 0:
        print("UNSPECIFIED")
    elif a == 10 or a == 172 and 16 <= b <= 31 or a == 192 and b == 168:
        print("PRIVATE")
    elif a == 127 and b == 0 and c == 0 and d == 1:
        print("LOOPBACK")
    elif 224 <= a <= 239:
        print("MULTICAST")
    else:
        print("PUBLIC")

else:
    print("INVALID")