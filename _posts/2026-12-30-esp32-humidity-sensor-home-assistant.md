---
layout: post
title: "Get a Phone Alert When a Room Is Damp (Home Assistant)"
description: "Add your room humidity sensor to Home Assistant and get a message on your phone when a room stays damp. No new parts, wires or board code."
date: 2026-12-30
permalink: /guides/esp32-humidity-sensor-home-assistant/
guide_topic: "ESP32 and screens"
categories: [guides]
tags: [esp32, home-assistant, dht22, humidity, temperature, damp]
videos: []        # its YouTube videos, once public (see esp32-desk-buddy)
products:
  - B0DJPZHZ1X
  - B0F2ZGGHVG
  - B0DH8D9N9F
---

Your [room humidity sensor](/guides/esp32-humidity-sensor/) says DAMP, but only if you're looking at it. This adds it to **Home Assistant**, which **sends a message to your phone** when the room stays damp. You can now be told off by a bedroom from anywhere in the house.

**This is for people who already run Home Assistant.** It's free, but it needs a computer that's on all the time. Haven't got that? The [phone page](/guides/esp32-humidity-sensor/#3-see-it-on-your-phone-if-you-like) needs no extra computer.

<img src="/assets/images/esp32-humidity-sensor-home-assistant.svg" alt="Drawing: the humidity sensor's screen says 69 percent, DAMP, and a phone shows the message The room is damp" width="640" height="330" style="width:100%;max-width:640px;height:auto">

*Our drawing, not a photo or a screenshot.*

## What you need

- **Your finished [humidity sensor](/guides/esp32-humidity-sensor/),** with its [phone page](/guides/esp32-humidity-sensor/#3-see-it-on-your-phone-if-you-like) working.
- **Home Assistant,** already set up on a computer that stays on.
- **The Home Assistant app** on your phone, signed in, with notifications allowed.

**Nothing to buy, no new wires, and the code on your board stays as it is.** The screen and the phone page carry on as before. It takes about 30 minutes.

{% include build-video.html %}

**Do this on your computer,** so you can copy and paste.

## 1. Check the board's address

1. Look at the bottom of the little screen. It shows an address, like `192.168.1.123`.
2. On your computer, open that address with `/data` on the end, like `http://192.168.1.123/data`. You should see something like this:

```
{"temperature":21.5,"humidity":48.2}
```

**Now keep that address the same.** Open your Wi-Fi router's settings page and look for "reserve an address", "static lease" or "always use this IP address". Pick the board: it's called **humidity-sensor**.

## 2. Tell Home Assistant where to look

1. In Home Assistant, open the file `configuration.yaml`. The usual way is the **File editor** app. Go to **Settings > Apps**, install it if it isn't there, then choose **Start** and **Open Web UI**. If you run Home Assistant in a container, there are no apps, so open the file on that computer.
2. Paste this at the **end** of the file. Keep the spaces at the start of each line.
3. Change `192.168.1.123` to your board's address, then save.

{% raw %}
```yaml
rest:
  - resource: http://192.168.1.123/data
    scan_interval: 60
    sensor:
      - name: "Room sensor temperature"
        unique_id: room_sensor_temperature
        value_template: "{{ value_json.temperature }}"
        availability: "{{ value_json.temperature is not none }}"
        device_class: temperature
        state_class: measurement
        unit_of_measurement: "°C"
      - name: "Room sensor humidity"
        unique_id: room_sensor_humidity
        value_template: "{{ value_json.humidity }}"
        availability: "{{ value_json.humidity is not none }}"
        device_class: humidity
        state_class: measurement
        unit_of_measurement: "%"
```
{% endraw %}

Already got a line that says `rest:`? Leave out the first line here, and paste the rest under yours.

**Then check it and restart:**

1. Go to **Settings > Tools > YAML** and choose **Check configuration**. On older versions, Tools is called **Developer tools**.
2. If it finds no errors, go to **Settings > System**, click the **power icon** at the top right, and choose **Restart Home Assistant**.

**After the restart, look in Settings > Tools > States and type "room".** You should see **Room sensor temperature** and **Room sensor humidity** with your numbers. They update once a minute, and you can add them to a dashboard like anything else.

## 3. Get the message on your phone

1. Go to **Settings > Tools > Actions** and type `mobile_app`. Your phone is listed as something like `notify.mobile_app_sams_phone`. **Copy that name.**
2. Go to **Settings > Automations & scenes**. Choose **Create automation**, then **Create new automation**.
3. Open the **three dots menu** at the top right and choose **Edit in YAML**. Replace what's there with this:

{% raw %}
```yaml
alias: Damp room message
triggers:
  - trigger: numeric_state
    entity_id: sensor.room_sensor_humidity
    above: 65.4
    for: "00:15:00"
conditions: []
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: The room is damp
      message: "{{ states('sensor.room_sensor_humidity') | round(0) }}% in there. Time to open a window."
mode: single
```
{% endraw %}

**Then:**

1. Change `notify.mobile_app_your_phone` to the name you copied, then **Save**.
2. **Test it now:** open the three dots menu again and choose **Run actions**. The message should arrive on your phone.

**It only messages you after 15 minutes above 65%,** so a kettle won't set it off. A long shower might. If the room is already damp when you save this, or stays damp, the next message comes after the number has dropped to 65% or below and climbed back.

## What next?

- **Change when it nags.** `above: 65.4` is the humidity, set to match when the screen says DAMP. If you change one, change the other. `for: "00:15:00"` is how long it has to last.
- **See the whole week.** Click **Room sensor humidity** in Home Assistant to see it as a graph. Monday's laundry has nowhere to hide.
- **Watch a second room.** Make another [humidity sensor](/guides/esp32-humidity-sensor/), and change `humidity-sensor` in its code to `humidity-sensor-2` so you can tell them apart in your router. In `configuration.yaml`, copy the part from `- resource:` down and paste it below. Change its address, both names and both `unique_id` lines. Then make a second message that watches the new humidity name.

## Get the parts

Not made the humidity sensor yet? From us, on Amazon:

- [ESP32 board, 30-pin, USB-C](https://www.amazon.co.uk/dp/B0DJPZHZ1X)
- [Small screen, 0.96 inch, blue](https://www.amazon.co.uk/dp/B0F2ZGGHVG)
- [USB-C cable, 1 m](https://www.amazon.co.uk/dp/B0DH8D9N9F)

**The DHT22 sensor isn't in our shop yet.** The [humidity sensor page](/guides/esp32-humidity-sensor/) has the full list, the wires and the code.

<details markdown="1">
<summary>Where these facts come from</summary>

- Home Assistant's own pages on [reading a web address](https://www.home-assistant.io/integrations/rest/), [its sensors](https://www.home-assistant.io/integrations/sensor.rest/), [number triggers](https://www.home-assistant.io/triggers/numeric_state/), [editing files](https://www.home-assistant.io/common-tasks/os/), [restarting](https://www.home-assistant.io/common-tasks/general/restarting/) and [why its computer stays on](https://www.home-assistant.io/installation/how-home-assistant-runs/).
- The Home Assistant app's page on [phone notifications](https://companion.home-assistant.io/docs/notifications/notifications-basic/).
- Why 65%: the government's [ventilation guidance for new homes in England](https://www.gov.uk/government/publications/ventilation-approved-document-f) (Volume 1, 2026, table B3) uses it as the limit for a room's average over a month in the colder part of the year.

</details>

## If something isn't right

**The `/data` page won't open.** Check the address on the little screen, and that the computer is on the same Wi-Fi.

**Check configuration shows an error.** It's nearly always the spaces. Delete what you pasted and paste it again.

**The new readings aren't in the list.** Check you restarted Home Assistant, not just saved the file.

**It says "unavailable".** Look at the little screen. If it's off, plug the board in. If it says NO READING, check the sensor's wires. If the address has changed, put the new one in `configuration.yaml` and restart Home Assistant.

**The test message doesn't arrive.** Check the phone's name in the automation, and that your phone lets the Home Assistant app send notifications.
