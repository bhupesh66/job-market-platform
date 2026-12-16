from confluent_kafka import Producer
import json
producer = Producer({"bootstrap.servers": "localhost:19092"})
with open("exercises/week1/ads.json", "r") as file:
    data = json.load(file)
print(len(data), "ads loaded",data)  
for ad in data:
    value = json.dumps(ad).encode()
    key = ad["id"].encode()
    producer.produce("raw-ads", key=key, value=value)
producer.flush()
print("sent", len(data), "ads")    


