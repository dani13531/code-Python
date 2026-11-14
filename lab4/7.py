a = int(input())
b = int(input())
c = int(input())
d = int(input())
a = bool(a)
b = bool(b)
c = bool(c)
d = bool(d)
if (((not a and not b and c and d) or (not a and b and c and d) or (a and not b and not c and not d) or (a and b and c and d)) == True):
    print("OPEN")
else:
    print("CLOSED")
