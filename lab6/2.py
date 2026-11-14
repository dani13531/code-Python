s = input().split()
sh = ''
for i in range(len(s)):
    if s[i] > s[i-1]:
        sh = sh + s[i] + ' '

print(sh)