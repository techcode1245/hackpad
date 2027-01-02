---
title: "Hackpad"
github: "https://github.com/techcode1245/hackpad"
description: "I designed a custom Hackpad. This Hackpad has 7 inputs (6 switches + rotary encoder). It uses KMK firmware, and it is for easy shortcuts to my favourite websites and apps."
created_at: "2026-12-29"
total_time: "6h"
---

# December 30, 2026: Made the schematics

I learned how to do wiring in KiCad and decided to follow the guide on the website. Then made the schematics and assigned a footprint to each of them as per the guide.
I have decided to go with 6 buttons rather than 3/4 on the site.

![](https://fabricate.hackclub-assets.com/bfef173ab41d9d7a30c5066c533d0c3dd67567b8d80ee2b7e52b8c086876c46f/image-png/image.png)
![](https://fabricate.hackclub-assets.com/e758d238b13b73a4d995ec16905504f403b1fd9d4998149efbddcac71fd3d93b/image-png/image.png)
![](https://fabricate.hackclub-assets.com/252a4eb408b67c94e689d47b0831888ff5577be40117f1dcc0242fd9a7dee25d/image-png/image.png)


I will do the routing tomorrow.

**Total time spent: 1h 6m**

# December 30, 2026: Routed the PCB + work

Today, I decided to add a rotary encoder to my project for potentialially to set  volume settings. 
I learned routing on YouTube; then I routed the PCB and added 3d models for each of the buttons, the rotary encoder, and the seed RP2040 I am using. 

![](https://fabricate.hackclub-assets.com/2fb3ffa6ef896ce7fa7e85b934accfdb3f39efd3d7e7d0c86b443a9c1d2e1243/image-png/image.png)


![](https://fabricate.hackclub-assets.com/555607ab9a7becbaaa431d0cc1db3fe6ce62d8908e8c8c48d85ffe17ee433a58/image-png/image.png)

**Total time spent: 2h 6m**

# December 31, 2026: Designed the 3D enclosure

I added holes to my PCB for better stability of the PCB.

![](https://fabricate.hackclub-assets.com/0b23864fa39271e29dcb0ba7045150ef4fb118b37f5d925dcad453ac3874f742/image-png/image.png)

I then designed the 3D enclosure for the PCB.
The upper bottom and the lower bottom. 
I decided to go with different colours.

![](https://fabricate.hackclub-assets.com/7995c5f4691031b9aafc8c58e1020439c25dc74b9e38e64ea0ce12f7448955f4/image-png/image.png)

![](https://fabricate.hackclub-assets.com/9927e9b15391ce177293f23c097dd41086cc4c3676a335bccab4f23ab005f9f6/image-png/image.png)

**Total time spent: 2h**

# January 1, 2027: Started the firmware part.

I started the firmware part of the macropad just now and am currently learning how to code it.
I decided to use KMK instead of QMK as it uses Python, and I am using the official docs as a reference.
Wrote this code only for now:

![](https://fabricate.hackclub-assets.com/f3b6707111114ae4696dfb58c6a4564240c1871bc69b7b999ee9d2e8cd76d436/image-png/2027-01-01_23-27-41.png)

**Total time spent: 18m**

# January 2, 2027: Added the firmware.
<!-- fabricate:entry 8850 -->

Today, I added the firmware for the HackPad. 
Functionality: Switch 1 is for Hackclub.com, Switch 2 is for YouTube.com, Switch 3 is for WhatsApp, Switch 4 is to Copy, Switch 5 is to Paste, Switch6 is to Cut
. Photos- 

Overview of the code:

![](https://fabricate.hackclub-assets.com/d0dbbb62a5021fd740b17ef4cf35612384786fccd6445f6391521cc41c499718/image-png/image.png)


I used this repo's KMK firmware code as a reference - 
https://github.com/hx-ever/KMK-macropad/blob/main/Firmware/code.py

**Total time spent: 30m**
