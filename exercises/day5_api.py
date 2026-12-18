import json

import requests

url = "https://jobsearch.api.jobtechdev.se/search"
params = {"q": "data engineer", "limit": 5}

response = requests.get(url, params=params, timeout=10)
print("status:", response.status_code)

data = response.json()
ads = data["hits"]
print("ads received:", len(ads))

for ad in ads:
    print("-", ad["headline"])

with open("data/jobtech_sample.json", "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("saved to data/jobtech_sample.json")
