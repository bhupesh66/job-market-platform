import json

with open("exercises/week1/ads.json", "r") as file:
    data = json.load(file)
z = set()
for r in data:
    z.add(r["id"])
    print(r["id"])

print(z)
