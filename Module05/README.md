# Module 4

## Learning Goals

<a id="lg1"></a>
### LG1

Place the bands and their costs: 2.4 GHz vs sub-GHz, range, duty cycle, interference.

**Evidence:** [Task 1](#task-1) [Task 2](#task-2) [Task 3](#task-3)  

<a id="lg2"></a>
### LG2

Choose a radio per greenhouse job and defend each choice in one sentence.

**Evidence:** [Task 1](#task-1) [Task 4](#task-4)  

<a id="lg3"></a>
### LG3

Send ESP-NOW frames and name what the stack skipped.

**Evidence:** [Task 4](#task-4)  

<a id="lg4"></a>
### LG4

Bridge ESP-NOW into MQTT and measure the difference against Wi-Fi/MQTT.  

**Evidence:** [Task 4](#task-4)  

## Tasks

<a id="task-1"></a>
### Task 1 — Answer the challenge  

1. What does LoRa buy with its link budget, and what does it pay for it?  
 Low bandwidth, LoRa is dominantly one-directional.   
2. What is a link budget - what does it do for LoRa, how do you compute it, and why is LoRa special compared with other radio technologies?  
 Link budget describes the changes in signal strength. Calculated in dB, frequency-dependend. 154 dB for LoRa.  
 Calculation at [Wikipedia](https://en.wikipedia.org/wiki/Link_budget).  
3. Which problem does ESP-NOW simply not have, and which one does it hand you instead?  
 Higher bandwidth, faster messaging, more power consumption  
4. The budget is about 155 dB - what does the signal spend it on between the transmitter and the receiver? Name the losses and the gains.  

See [Svens Task 1](https://github.com/Svenjjamin/net-iot-hsbi-2026-portfolio/tree/main/Module05#task-01)  
 

**Proves:** [LG1](#lg1) [LG2](#lg2)  


<a id="task-2"></a>
### Task 2 — First contact: the screen obeys MQTT


[Blue](./pictures/Task2_3-Blue.jpg)  
[Pressed Button](./pictures/Task2_4-pressed.jpg)  
[Break](./pictures/Task2_5-photo.jpg)  

[Svens Task 2](https://github.com/Svenjjamin/net-iot-hsbi-2026-portfolio/tree/main/Module05#task-02)  
 
**Proves:** [LG2](#lg2) [LG4](#lg4)  


<a id="task-3"></a>
### Task 3 — Two boards, one frame

MAC Receiver: 14:C1:9F:D5:53:BC  
MAC Sender: 14:C1:9F:D5:4A:30  

[green](./pictures/Task3_3-green.jpg)   

Also see: [Svens Task 3](https://github.com/Svenjjamin/net-iot-hsbi-2026-portfolio/tree/main/Module05#task-03)

**Proves:** [LG3](#lg3)  


<a id="task-4"></a>
### Task 4 — Bridges and measure 

[mqtt-pressed](./pictures/Task4_2.jpg)  

Also see: [Svens Task 4](https://github.com/Svenjjamin/net-iot-hsbi-2026-portfolio/tree/main/Module05#task-04)  

**Proves:** [LG4](#lg4)  


## Reflection 5

[Reflection 5](../Reflections/ref05.md)