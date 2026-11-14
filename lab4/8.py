l1 = input()
n1 = int(input())
l2 = input()
n2 = int(input())
if  abs(n2 - n1) == abs(ord(l2) - ord(l1)):
    print("YES")

else:
    print("NO")