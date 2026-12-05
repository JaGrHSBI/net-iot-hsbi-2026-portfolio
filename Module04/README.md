# Module 4

## Learning Goals

<a id="lg1"></a>
### LG1

Explain the MQTT mechanisms — topic hierarchy, QoS levels, retained messages, and the Last Will and Testament — and place MQTT against CoAP and HTTP on the wire: what each costs in transport, latency, and security posture. The layer model itself is Module 1's job, not a second lecture here.  

**Evidence:** [Task 1](#task-1) [Task 2](#task-2) [Task 3](#task-3)  

<a id="lg2"></a>
### LG2

Build a command-and-dashboard flow on your pod's Node-RED on the class cluster.  

**Evidence:** [Task 1](#task-1) [Task 4](#task-4)  

<a id="lg3"></a>
### LG3

Write an event-driven integration service in Python on your own machine with paho-mqtt, and a small one in MicroPython on the router where the service fits.  

**Evidence:** [Task 4](#task-4)  

<a id="lg4"></a>
### LG4

Simulate a device before it exists — a fake AC unit with a temperature and an on/off HVAC — and then swap the simulation for another publisher without changing a line downstream.  

**Evidence:** [Task 4](#task-4)  

## Tasks

<a id="task-1"></a>
### Task 1 — Reach the warehouse over HTTP

I've been reading up on curl at [the official documentation](https://curl.se/docs/httpscripting.html).  

Our notes are over at [Sven's portfolio](https://github.com/Svenjjamin/net-iot-hsbi-2026-portfolio/tree/main/Module04/README.md)  

**Proves:** [LG1](#lg1) [LG2](#lg2)


<a id="task-2"></a>
### Task 2 — MQTT deep dive

Well, we're obviously subscribing to `temp/ac/+` since we want to retrieve all information that gets written regarding our AC. If all pods were to share a single broker, we'd have to separate the tree for each pod, as in `temp/acNN/+`.  
![mqtt_temp](./pictures/task2_2.png)  

Regarding the last will:  
1. No offline-message was sent
2. The message was sent immediately
3. The massage was sent after the keepalive. 
![status_readings](https://github.com/Svenjjamin/net-iot-hsbi-2026-portfolio/tree/main/Module04/pictures/task02-4_status_reading.png)   

I remember reading about QoS earlier (during the PreStudy or Module 1 even), I think it was somewhere around here:  
[MQTT](https://www.hivemq.com/blog/mqtt-essentials-part-6-mqtt-quality-of-service-levels/)   

You can see python-script [here](./mqtt.py)  

**Proves:** [LG1](#lg1)


<a id="task-3"></a>
### Task 3 — A little bit of CoAP

Sven elaborated on how we couldn't get this to work in his [portfolio](https://github.com/Svenjjamin/net-iot-hsbi-2026-portfolio/blob/main/Module04/README.md#task-03)

**Proves:** [LG1](#lg1)


<a id="task-4"></a>
### Task 4 — Bridges: build at least three


Sending a goal temperature via
`curl.exe -X POST "NODERED/ac/set" -H "Content-Type: application/json" -d '{\"temp\":22}'`  
We built two of the bridges, no intention of connecting them since we couldn't even figure out how to properly read CoAP in Node RED.  
[Bridges](#bridges)  

**Proves:** [LG2](#lg2) [LG3](#lg3) [LG4](#lg4)



## Bridges

You really want the json here? Ok, I guess.  
  
`[{"id":"d7f393aa04787830","type":"tab","label":"MQTT-HTTP","disabled":false,"info":"","env":[]},{"id":"88e38516bcb78785","type":"mqtt in","z":"d7f393aa04787830","name":"","topic":"cold/ac/env","qos":"2","datatype":"auto-detect","broker":"9a0c33b3adf5e183","nl":false,"rap":true,"rh":0,"inputs":0,"x":110,"y":140,"wires":[["d35149509964dc27","628e17e9c4fe73dd"]]},{"id":"bcb7e293e221daa0","type":"http request","z":"d7f393aa04787830","name":"","method":"POST","ret":"txt","paytoqs":"ignore","url":"https://webhook.site/f5929057-5613-4133-b5f8-cf28b3f0300c","tls":"","persist":false,"proxy":"","insecureHTTPParser":false,"authType":"","senderr":false,"headers":[],"x":650,"y":140,"wires":[[]]},{"id":"628e17e9c4fe73dd","type":"switch","z":"d7f393aa04787830","name":"Gate","property":"payload.temp","propertyType":"msg","rules":[{"t":"gt","v":"28","vt":"num"}],"checkall":"true","repair":false,"outputs":1,"x":450,"y":140,"wires":[["bcb7e293e221daa0","41d0585faa5e416d"]]},{"id":"41d0585faa5e416d","type":"debug","z":"d7f393aa04787830","name":"debug 6","active":true,"tosidebar":true,"console":false,"tostatus":false,"complete":"false","statusVal":"","statusType":"auto","x":660,"y":200,"wires":[]},{"id":"d35149509964dc27","type":"debug","z":"d7f393aa04787830","name":"debug 8","active":true,"tosidebar":true,"console":false,"tostatus":false,"complete":"false","statusVal":"","statusType":"auto","x":280,"y":240,"wires":[]},{"id":"9a0c33b3adf5e183","type":"mqtt-broker","name":"","broker":"10.100.0.20","port":1883,"clientid":"","autoConnect":true,"usetls":false,"protocolVersion":4,"keepalive":60,"cleansession":true,"autoUnsubscribe":true,"birthTopic":"","birthQos":"0","birthRetain":"false","birthPayload":"","birthMsg":{},"closeTopic":"","closeQos":"0","closeRetain":"false","closePayload":"","closeMsg":{},"willTopic":"","willQos":"0","willRetain":"false","willPayload":"","willMsg":{},"userProps":"","sessionExpiry":""}]`  
  
I am getting temperatures from MQTT, using a switch as a temperature gate and then posting it via HTTP.  
  
`[{"id":"d29a07986f5afab6","type":"tab","label":"HTTP-MQTT","disabled":false,"info":"","env":[]},{"id":"adde54a8ade78c60","type":"http response","z":"d29a07986f5afab6","name":"","statusCode":"200","headers":{},"x":480,"y":220,"wires":[]},{"id":"1cca3c3446b82981","type":"http in","z":"d29a07986f5afab6","name":"","url":"/ac/set","method":"post","upload":false,"skipBodyParsing":false,"swaggerDoc":"","x":210,"y":200,"wires":[["51a3577ba2432daf","adde54a8ade78c60","9214e5511f8d71f2"]]},{"id":"51a3577ba2432daf","type":"mqtt out","z":"d29a07986f5afab6","name":"","topic":"cold/ac/set","qos":"1","retain":"true","respTopic":"","contentType":"","userProps":"","correl":"","expiry":"","broker":"9a0c33b3adf5e183","x":490,"y":160,"wires":[]},{"id":"9214e5511f8d71f2","type":"debug","z":"d29a07986f5afab6","name":"more debug","active":true,"tosidebar":true,"console":false,"tostatus":false,"complete":"payload","targetType":"msg","statusVal":"","statusType":"auto","x":450,"y":320,"wires":[]},{"id":"9a0c33b3adf5e183","type":"mqtt-broker","name":"","broker":"10.100.0.20","port":1883,"clientid":"","autoConnect":true,"usetls":false,"protocolVersion":4,"keepalive":60,"cleansession":true,"autoUnsubscribe":true,"birthTopic":"","birthQos":"0","birthRetain":"false","birthPayload":"","birthMsg":{},"closeTopic":"","closeQos":"0","closeRetain":"false","closePayload":"","closeMsg":{},"willTopic":"","willQos":"0","willRetain":"false","willPayload":"","willMsg":{},"userProps":"","sessionExpiry":""}]`  
  
Here I am calling a goal temperature I sent via curl over http and publishing it via mqtt.  


## Reflection 4

[Reflection 4](../Reflections/ref04.md)