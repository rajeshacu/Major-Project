import json
import time
import random

while True:
    for device_id in ["p1", "p2"]:
        data = {
            "id": device_id,
            "latitude": round(random.uniform(12.90, 12.99), 6),
            "longitude": round(random.uniform(77.50, 77.60), 6),
            "temperature": round(random.uniform(20, 30), 1),
            "pressure": random.randint(900, 1100),
            "altitude": random.randint(700, 900),
            "battery": random.randint(50, 100),
            "alert": random.choice([0, 1])
        }

        with open("latest.txt", "w") as f:
            json.dump(data, f)

        print(f"Updated latest.txt with {device_id.upper()} data: {data}")
        time.sleep(10)
