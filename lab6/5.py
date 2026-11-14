depths = list(map(int, input().split()))
real = []
for i  in range(1,len(depths) - 1):
    if depths[i] > depths[i - 1] and depths[i] > depths[i + 1]:
        real.append(i)

if real:
    max_treasure = max(depths[i] for i in real)

    depths.remove(max_treasure)

print(depths)