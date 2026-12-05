import paho.mqtt.client as mqtt
import random
import time
import json

# Loop for temp reads


m = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="readings")
m.connect("192.168.14.1", 1883, 10) 
m.loop_start()

try:
    while True:
        t: float = random.uniform(25.0,35.0)
        payload: dict = {
            "temp": round(t, 2)
        }

        m.publish(
            "cold/ac/env",
            json.dumps(payload),
            retain=True
        )
        print("Publishing...")

        time.sleep(5)
except KeyboardInterrupt:
    print("Stopping")
finally:
    m.loop_stop()
    m.disconnect()


# Loop for disconnecting

"""
c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="will-test")
c.will_set("cold/ac/status", "offline", qos=1, retain=True)
c.connect("192.168.14.1", 1883, 10)                    # keepalive 10 s
c.publish("cold/ac/status", "online", qos=1, retain=True)
try:
    c.loop_forever()
except KeyboardInterrupt:
    c.disconnect()                             # comment this line out for case 2
"""