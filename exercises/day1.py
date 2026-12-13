import json

with open("exercises/week1/ads.json", "r") as file:
    data = json.load(file)

for r in data:
    print(r['title'])
    for i,j in r.items():
        print(i,":",type(j))