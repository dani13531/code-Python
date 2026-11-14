n, k = map(int, input().split())

people = list(range(1, n + 1))
eliminated = []
idx = 0

while len(people) > 1:
    idx = (idx + k - 1) % len(people)
    eliminated.append(people.pop(idx))

print(f"{' '.join(map(str, eliminated))} / {people[0]}")
