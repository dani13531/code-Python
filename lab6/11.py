grades = list(map(lambda x:x.strip("\"").strip(), input().strip('[').strip(']').split(', ')))
clean = []

for i in range(len(grades)):
    grd = grades[i]
    if grd == 'отл':
       clean.append(5) 
    elif grd == 'хор':
        clean.append(4)
    elif grd == 'уд':
        clean.append(3)
    elif grd == 'неуд':
        clean.append(2)
    elif grd.isdigit() and 2 <= int(grd) <= 5:
        clean.append(int(grd))

clean.sort(reverse=True)
print(clean)