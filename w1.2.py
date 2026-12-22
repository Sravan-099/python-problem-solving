s = "success"
d = {}

for i in s:
    d[i] = d.get(i, 0) + 1

maximum = max(d, key=d.get)

print(maximum)
