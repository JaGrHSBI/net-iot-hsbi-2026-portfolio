# Reflection 5

## Take-away

We're sending data from a to b, we're using MQTT and ESPNow and WiFi and things work, since everything is close together. 

## What was good?

I liked the "Ask a prof"-session. The videos were okay as an introduction to LoRa and ESP-Now but not focused enough in my book.  

## What was difficult?
 
We followed the instruction and renamed "pod14" to our pod, "pod10", which turned out to be wrong, so that was an unnecessary timesink.  
The tasks were a bit distracting at times. Consider Task 3.4. and changing the payload to be too big:  
The main.cpp is using an esp_now_send function, from the esp_now.h library that limits the size of the payload. Are we supposed to work out how to change the function to send a bigger payload or are we supposed to just have an AI of our choosing do it for us? If it's the latter, then changing the function is not what we're supposed to focus on, I imagine. At that point: Why not give us the changed function from the start? Are we interested in the result or in the process of achieving that result? If the process doesn't matter, remove it lest people get hung up on it. I genuinely opened that library and looked at that function definition.

## Exploration and show stoppers

The naming mishaps really. Not much to be learned from that. That the bridge was turned on all along led to some surprise.

## Interaction with peers and instructors

As usual, Sebastian and Max as well als Kelvin, Martin and Robin proved helpful in achieving the tasks. Sebastian and Max helped is figure out that we used the wrong name and Kelvin, Martin and Robin pointed out the bridge was enabled from the start.  

## How did you verify AI suggestions?

No.  

## Help and extra work

-