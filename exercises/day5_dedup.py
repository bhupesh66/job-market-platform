import json

with open("exercises/week1/ads.json", "r") as file:
    data = json.load(file)
z=set()
clean=[]
print(data)
for r in data:
    if r["id"] in z:
        continue
    z.add(r["id"])
    clean.append(r)
    
print(clean,len(clean))

import csv   # put this at the top, next to import json

with open("data/ads_clean.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "title", "city", "skills"])
    writer.writeheader()
    for ad in clean:
        row = dict(ad)                             # copy of the ad
        row["skills"] = ", ".join(ad["skills"])    # list → text
        writer.writerow(row)