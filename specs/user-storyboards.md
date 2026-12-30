description: This file specifies different user stories to illustrate different scenarios the user might use the app with, from a human user perspective. This is to help inform design and testing of specific flows in a human-centred way. This is mostly a small draft for now, and needs to be expanded in the future.
status: draft
author: Daniel D’Aquino
llm-assistance: Almost purely human-written. LLMs were used in this file for administrative tasks like checking or fixing enumeration, and basic punctuation/grammar rules. An LLM also lightly reworded some steps, following the exact decisions by the author (AI has not made any spec decisions).
---

# S1: Installation for custom Linux server and sharing with relative

## 1. Circumstance

1. User (Alice) has a custom Linux server (Ubuntu).
2. Alice has an iOS device.
3. Alice has one relative offsite (Bob), who also uses iOS.
4. Alice's photos are in NextCloud.

## 2. Storyboard

1. Alice has time on a weekend to tinker. She decides to try out Candela, which she heard of during the week.
2. Alice reaches for her bookmarks to find Candela's website.
3. Alice clicks on "Quickstart".
4. Alice runs `apt install candela` to install the Candela CLI.
5. Alice then installs the iOS app.
6. Alice runs `candela pair`, which shows a QR code.
7. She scans the QR code from her phone, and enters a confirmation code from the iOS app into the CLI, which pairs it safely.
8. Alice runs `candela source add /var/lib/nextcloud/data/users/alice --inbox inbox` to add her existing photos.
9. She sees the indexing progress on the CLI.
10. Meanwhile, the pictures start showing up on the iPhone.
11. She selects a picture, and clicks the share button. She says it is for Bob, adds a short note, and shares a link on WhatsApp.
12. Bob clicks on the link, which is an app clip. He sees Alice's name, her note and a blurred preview (BlurHash), but not the picture itself.
13. Bob then decides to install the app.
14. The app asks if he wants to create a new account or recover an existing one. He decides to create a new one.
15. The app gives Bob a 6-digit code, asks him to send it to Alice through their messaging app, and tells him to wait for her to confirm. He sends it on WhatsApp.
16. Alice receives the code on WhatsApp, and Bob's request in Candela. She presses "Proceed" and enters the code, which connects them.
17. Bob then gets the picture that was shared with him.

# S2: Loss of home server in dual home server setup

## 1. Circumstance

1. Alice has two home servers set up, mirroring each other
2. Alice loses one server
3. Alice has shared certain pictures with Charlie and Bob

## 2. Storyboard

1. Alice one day gets a notification from Candela, mentioning multiple pictures have lost a copy.
2. Alice investigates and finds the server 2 hardware has failed permanently.
3. Alice sets up a new replacement home server, with a different address
4. She clicks on the indicator that shows the copies available and unavailable, which opens a detail panel.
5. She clicks on the host that has failed its file integrity check.
6. On the detail screen, she sees a "Forget this device" button, which she clicks.
7. She sees a warning screen explaining what will happen
8. She accepts it. Now, the indicators on each picture no longer show two copies (or 3+, for those shared with others). It shows one less than usual.
