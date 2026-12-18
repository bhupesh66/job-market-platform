import json

from confluent_kafka import Consumer

consumer = Consumer(
    {
        "bootstrap.servers": "localhost:19092",
        "group.id": "day4-reader",
        "auto.offset.reset": "earliest",
    }
)
consumer.subscribe(["raw-ads"])
try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        ad = json.loads(msg.value().decode())
        print(ad["city"], "-", ad["title"])
except KeyboardInterrupt:
    pass
finally:
    consumer.close()
