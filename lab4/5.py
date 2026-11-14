s=float(input())
v=int(input())
if s <= 0.1 and v <= 100:
    print("wifi")
elif s <= 10 and v <= 150:
    print("LTE")
elif s <= 2 and v <= 1000:
    print("5G")
elif s <= 1000 and v <= 200:
    print("SATELLITE")