description: This file specifies a human-centred "Job Spec" as defined in Jobs Theory by Clayton Christensen and Bob Moesta. The goal is to define the circumstances and needs of the target users, to inform the design in a human-centred way. The specific file format and fields were chosen by the author. This is an iterative hypothesis that will evolve over time with user feedback.
status: draft
author: Daniel D’Aquino
llm-assistance: Almost purely human-written. LLMs were used in this file for administrative tasks like checking or fixing enumeration, and basic punctuation/grammar rules.
---

# J1 job spec

## 1. Statement
 
When I self-host family memories and have precious ones (e.g. from my baby or ancestors) under my responsibility, help me and my family keep those precious archives always safe, intact, and available, so I can preserve them for generations, without too much time-consuming upkeep or completely relying on one cloud hosting provider.

## 2. Circumstance

1. **Trigger events:**
   1. Server goes down when I need to access an important file
   2. failed upgrade causing downtime
   3. hard drive showing signs of failure
   4. moving to a different place
   5. setting up a brand new home server
   6. a new baby or growing family
   7. recently deceased family member
   8. a health scare
   9. about to go on vacation
   10. server goes down while I am on vacation somewhere else
   11. free time to work on server
   12. at a relative’s or friend’s house, and they want to show old pictures, and the setup fails
2. **When:**
   1. **Time of day:** Probably around evenings or weekends, when people have time to look into personal matters such as this
   2. **Life stage:** After they have a baby, after a close relative passes away, or when they become responsible for keeping family archives
   3. **Frequency:** Depends on the reliability of current setup. Probably every other week.
3. **Where:**
   1. at home
   2. during travel (and the home server fails)
   3. at a relative’s or friend’s house, and they want to show old pictures
4. **With whom:**
   1. alone
   2. with a family member
5. **Constraints:**
   1. **Skill constraints:** Relatives not super tech savvy
   2. **Time constraints:** Maybe 30 minutes to 1 hour on a weekend to change setup. Busy with work, personal, and family commitments. Not a lot of time to tinker.
   3. **Money constraints:** About $100 per year for software offsite backup, or $200 for new hardware
   4. **Urgency:** Generally not urgent. Becomes urgent when the current setup breaks

### 2.1. Qualifying criteria

1. Self-hosts family photos and memories through a home server (either by putting files on a filesystem, or by using Immich, NextCloud, or similar)
2. Cares enough about the preservation of those pictures (Has taken steps to protect their family pictures in the past)
3. Shares family photos with relatives at least once a month

### 2.2. Segments

1. Home server platform
   1. Custom Linux/FreeBSD
   2. Umbrel, Start9, or similar options with one-click docker apps
2. Current photo storage method
   1. Apple Photos
   2. Google Photos
   3. NextCloud
   4. Immich
   5. Custom file server (e.g. Samba, WebDAV)
   6. Hosted Ente Photos
   7. Self-hosted Ente Photos
   8. External hard drive (no file sharing setup)
3. Client platform
   1. Web
   2. iOS
   3. Android
   4. Others to come later

### 3. Progress and dimensions

1. **Progress:**
   1. **from:**
      1. single points of failure
      2. unverified backups
      3. unreliable and difficult family sharing
      4. anxiety about the "bus factor"
   2. **to:**
      1. no single points of failure
      2. redundant verifiable accessible storage
      3. easy and safe sharing with family
      4. a path to inheritance
2. **Dimensions:**
   1. **Functional:**
      1. Relatives can access files/photos almost anytime even when home server setup is not perfect, and without lots of technical skill
      2. Reliable storage that survive single failures
      3. Privacy not compromised, no lock-in, no exorbitant subscription fees
      4. Integrity periodically and automatically checked without manually checking pictures
      5. Accessible to family after the admin's death
   2. **Social:**
      1. Be a responsible steward of the family history and legacy
      2. Connect the family together via memories
      3. Not be seen as foolish or irresponsible
   3. **Emotional:**
      1. Peace of mind knowing their data is safe

## 4. Forces of progress and obstacles

1. **Push (what’s wrong with the current situation):**
   1. Unreliable home server setup
   2. Home server downtime
   3. Lacking backup strategy
   4. Hard to share with relatives
   5. Bus factor: What happens if I die?
2. **Pull (what better looks like):**
   1. Geographically distributed backups
   2. automated file integrity checks and notifications
   3. easy sharing for family members
3. **Anxiety (fears about switching):**
   1. losing data to new untrusted software or methods
   2. data leaking out somehow
   3. Misconfiguring the setup and causing data to be lost or leak
   4. looking foolish in front of family if things break, losing their trust
   5. wasting lots of time setting things up only for it to not work in the end
4. **Habits:**
   1. “Just put a copy of it on a cloud service for now”
   2. “Wait and see”
   3. Analysis paralysis (Which solution is better?)
   4. Stick with their current setup
5. **Other obstacles:**
   1. Most robust DIY setups often require a lot of time, learning, and thinking to do it right with existing tools — and they don’t have that much time
   2. Giving a DIY home server to a relative as a gift and backup is unfeasible because it will likely need maintenance, and the technical relative is not always there to fix it for them, and the other relatives don’t have technical expertise to do it. Giving them a NAS likely has interoperability issues.
   3. What if the admin dies? Will it all be gone with them?

## 5. Trade-offs

1. **Trade-offs they will accept:**
   1. A bit of work to get it done
   2. storing some files on E2E encrypted cloud storage as a backup
   3. Some photos in unencrypted local storage either in their own house or a relative’s for convenience
2. **Trade-offs they won’t accept (hard limits):**
   1. uncertainty about the safety, privacy, or integrity of their data
   2. countless hours of work and upkeep
   3. putting everything exclusively in the cloud
   4. exposing a home server to the public internet without properly audited or secured software
   5. getting a proprietary or complicated “black box” that they cannot understand or verify that they are in control

## 6. Competitors

### 6.1. Hired competitors

1. **Tailscale + (NextCloud, Immich, et al) + offsite backup service (Backblaze et al):**
   1. **Reasons:**
      1. Enables sharing
   2. **Gaps:**
      1. Having two apps (Tailscale + X) is hard to set up for non-technical relatives.
      2. Having multiple accounts (Tailscale + NextCloud) is complex and confusing for non-technical relatives.
      3. Tailscale turns itself off on mobile devices to save battery, making non-tech-savvy relatives confused and believe the home server is down.
      4. Home servers have downtime for a number of reasons, making data not always available.
      5. Backups don't protect you from accidental deletions that go unnoticed for long periods of time.
      6. Setup is complex and time consuming
      7. NextCloud upgrades tend to break and cause extended downtime
2. **Cloud services (FamilyAlbum, iCloud, et al):**
   1. **Reasons:**
      1. Reduces loss anxiety by trusting a competent company
      2. Simple setup and generally does the job
   2. **Gaps:**
      1. Anxiety of loss due to data lock-in
      2. Anxiety of loss due to being locked out of account
      3. Anxiety of loss due to service discontinuance
      4. Privacy concerns and anxiety
      5. Ads
      6. Subscription payments every month or limited storage on free plans
      7. Doesn't take advantage of the user's existing storage devices
      8. Closed "blackbox"

### 6.2. Workarounds

1. **Manually copying photos on USB storage devices:**
   1. **Reason:** Reduces loss anxiety by manually building some redundancy
   2. **Gaps:** Hard to track where the copies of each picture live, which ones are still alive today
2. **Manually copying photos on physical storage devices (e.g. USB drives, DVDs) and giving them to relatives as a gift:**
   1. **Reasons:**
      1. Reduces loss anxiety by manually building some redundancy and offsite backups
      2. Serves as a personalized gift
   2. **Gaps:** Hard to track where the copies of each picture live, which ones are still alive today
3. **Manually doing offsite archives on a separate home server that lives with a relative or friend:**
   1. **Reason:** Reduces loss anxiety by manually building an offsite backup
   2. **Gaps:**
      1. Hard to maintain a home server from a distance
      2. Anxiety about the "bus factor" (what happens if they suddenly pass away? Would others be able to access it?)
4. **Printing pictures:**
   1. **Reason:** Reduces loss anxiety by making a manual backup, easy to understand
   2. **Gaps:**
      1. Inaccessible to people offsite
      2. Hard to track where the copies of each picture live, which ones are still intact today
      3. That copy can also get destroyed, which is a risk if it is the last copy available.

### 6.3. Non-consumption (doing nothing)

1. **Reason:** Saves time and money (especially money)
2. **Gaps:**
   1. Anxiety and risk of losing data
   2. Copies inaccessible to relatives
