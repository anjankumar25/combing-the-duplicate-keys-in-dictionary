a = {
    "anjan": 79,
    "batista": 61,
    "john": 89
}

b = {
    "anjan": 85,
    "john": 89,
    "roman": 95
}
h={}
for i,j in a.items():
    if i in b.keys():
        c=j+b[i]
        h[i]=c
    else:
        h[i]=j

for i,j in b.items():
    if i not in h:
        h[i]=j
print(h)