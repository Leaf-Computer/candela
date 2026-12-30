description: This file specifies a design criteria that a good design must meet in order to serve the job spec well (See `job-spec.md`).
status: draft
author: Daniel D’Aquino
llm-assistance: Almost purely human-written. LLMs were used in this file for administrative tasks like checking or fixing enumeration, numerical references, and basic punctuation/grammar rules.
---

# Design criteria

1. **User circumstance:** (job spec §2)
   1. **30 minute time constraint:** (job spec §2, item 5.2)
      1. Home server admin user should be able to perform core setup within 10 minutes
      2. Home server admin user should be able to set up a second mirror (assuming they have another device) within 10 minutes
   2. **Relative technical skill constraint:** (job spec §2, item 5.1)
      1. Non-technical relative should be able to follow the shared link and see the shared pictures within 5 minutes without technical assistance from the home server admin, and installing only one app. Any time waiting for the other user to confirm does not count.
   3. **Money constraint:** (job spec §2, item 5.3)
      1. Should be feasible to set up with user's existing home server, without requiring them to buy a new one.
2. **User trade-offs:** (job spec §5)
   1. **Avoiding uncertainty about the safety, privacy, or integrity of their data:** (job spec §5, item 2.1)
      1. On the first visit to the landing page, home server admin user should be able to understand the mental model of the solution within one minute of looking at it.
      2. Assure the user that things are only shared with those they explicitly list.
      3. "Whitelist" sharing design. That is: Things should only be shared when explicitly allowed by the user, and never shared "automatically" without explicit approval.
      4. User should be able to clearly see what has been shared, and with whom.
      5. Home server admin user should be able to clearly see what privileges each user has on their own server (e.g. can these other people upload pictures to my server?)
      6. User should be able to clearly see what file integrities have been checked and when
      7. Home server admin should be able to add different storage sources with specific rules
   2. **Avoiding "blackbox" anxiety:** (job spec §5, item 2.5)
      1. While using the app, home server admin user should be able to clearly see where a file is located in their home servers. It should be transparent.
      2. While using the app, home server admin user should be able to clearly see what permissions another user has on their home server.
3. **Progress and dimensions:** (job spec §3)
   1. **Verifiable backups:** (job spec §3, item 1.2.2)
      1. User should be able to easily find out how many copies are in the system, and when the integrity was last successfully checked.
   2. **No single point of failure:** (job spec §3, item 1.2.1)
      1. User should be able to get a second copy of a photo onto a separate device or person shortly after core setup.
   3. **Easy sharing with relatives:** (job spec §3, item 1.2.3)
      1. User should be able to share a photo (or set of photos) with a relative with a simple link.
      2. First-time relative user should be able to access shared photos from a share link within 10 minutes without technical assistance.
   4. **Need for peace of mind:** (job spec §3, item 2.3.1)
      1. Present them with the idea of multiple copies that are periodically verified on the landing page
      2. Make state and mental model very clear on each screen, emphasize stability and robustness
   5. **Need to connect family:** (job spec §3, item 2.2.2)
      1. New shared photos need to notify recipients, to invite them to interact using the app.
      2. Relatives should be able to react or comment on the pictures, sending a notification back.
      3. Allow them to upload photos to the host server (with permission from the admin)
   6. **Not be seen as foolish or irresponsible:** (job spec §3, item 2.2.3)
      1. Recommend that the user set up a mirror during setup (to avoid downtime issues)
4. **Forces of progress and obstacles:** (job spec §4)
   1. **Avoiding analysis paralysis:** (job spec §4, item 4.3)
      1. Don't position it as the "perfect solution" or "the final destination". Position it as an addition to their current backup strategy, as something that helps them make progress.
      2. Make things easily "reversible", make it easy to undo setup.
      3. Structure setup and configuration as a constantly evolving thing, instead of a "one-off" task.
   2. **Avoiding anxiety about losing data to new untrusted software or methods:** (job spec §4, item 3.1)
      1. Add an option to integrate with existing file tree
      2. Add an option to make it read-only, mentioning explicitly that the program won't touch the files
   3. **Avoiding anxiety about losing data to new untrusted software or methods:** (job spec §4, item 3.1)
      1. Gradual migration design, allow it to be used as an "add-on" instead of replacing their entire setup
5. **Competitors:** (job spec §6)
  1. **Multiple accounts complexity:** (job spec §6.1 item 1.2.2)
    1. Relatives can access using a single account
  2. **VPN auto-disconnection:** (job spec §6.1 item 1.2.3)
    1. Relatives should be able to access using a single app without mandatory VPN setup
  3. **Protection against unnoticed accidental deletion:** (job spec §6.1 item 1.2.5)
    1. File deletion must be decoupled from the system's index entry, so that the index can notice a file copy has gone missing after deletion. Never automatically delete the system index entry.
    2. Missing file should trigger a notification to the user.
    3. A deleted file copy or system index entry in one source does not automatically delete the copy in other locations. That is, a deletion in one of the distributed "nodes" does not automatically propagate to the other nodes. To fully delete something, one must delete them in all these "nodes" separately.
  4. **Avoiding complex setup and upkeep:** (job spec §6.1 item 1.2.6)
    1. Software must be distributed in a simple package, such as a single binary or single docker container.
    2. Software must be distributed through channels and mechanisms most familiar to the user of each platform (e.g. package managers, app stores, etc)
    3. Software must be updatable in lock-step with the rest of their platform (use the most natural software update path)
    4. Software operates at the user-level, without requiring special accounts (e.g. no need for root or service accounts)
    5. In systems with multiple accounts and multiple instances of the binary running, each one operates as an independent node.
    6. Users in one-click hosting setups can set things up without technical knowledge of the underlying system integration.
    7. Users in one-click hosting setups should be able to connect to their existing file sharing server (e.g. if they have a file server set up) when possible.
  5. **Confidence in a competent company:** (job spec §6.1 item 2.1.1)
    1. Company should provide thorough centralized documentation that addresses the user's concerns
    2. Company should limit the number of, and take measures to protect its software supply chain
    3. Company should have an uptime of at least 99% on its relays, and reduce reliance on them
    4. Company should perform periodic automated security audits on its code.
    5. Company should procure third-party security audits when possible.
    6. Code should have CI test integration, and try to match or exceed industry standards on test coverage
    7. Company should offer a customer support option, either free, community, or paid.
    8. Company should have code security measures in place
    9. Company should have contribution guidelines in place
    10. Company should provide a changelog of their software
    11. Company should proactively improve compliance with applicable guidelines or standards where there is a benefit for the user
    12. Company must proactively seek to deepen its understanding of users
    13. Company should try to make it clear when the product is not meant for a specific person in a specific situation
    14. Company should maintain a professional and responsible posture in all communications with users.
  6. **Account lockout:** (job spec §6.1 item 2.2.2)
    1. The system must provide a path to recovery of their account/identity that can survive single failures in user's devices (e.g. a single lost device).
    2. The system should provide a path to recovery that can survive single failures in user's devices (e.g. a single lost device).
    3. The system should provide an optional path to social recovery that can survive total failures in all of user's devices (e.g. loss of all devices).
    4. There must be an account revocation and recovery flow for compromised accounts/keys



## 6. Open questions and thoughts

1. Do photos/media only, or include all kinds of files in general?
   1. Files have complications such as folder structure, file mutability, different kinds of files requiring different kinds of logic for previewing, many file types, symlinks, etc.
   2. It's probably better to do photos/media only to start, then expand into files later?
   3. If we only do photos/media, and the person has other kinds of files they must preserve, then perhaps the job is unfulfilled and they have to hire something else to fully fulfill the job, leading to this solution becoming somewhat useless?
      1. It is not useless because they can still use this for the job of easily sharing pictures and the collective backup, and then rely on Borg backup or similar for the backup part of the job.
      2. Truth is, they probably already have some kind of backup strategy in place. This would still be useful as an added backup strategy on top of their existing backup strategy.
2. Focus on easy sharing, on the no-single-point-of-failure, or both?
   1. Both, because the concept of "collective backups" require both.
   2. Or, perhaps, we should split it into separate apps?
3. Should we host the filesystem as-is, or create its own special storage repository?
   1. If we host the filesystem as-is, where to place newly uploaded files?
   2. If we host the filesystem as-is, would the user feel anxious about Candela modifying or deleting their existing files?
   3. If we host a special storage repository, will users feel anxious due to the "blackbox" effect?
   4. If we host a special storage repository, perhaps users will feel better because this is another copy of those files?
   5. Perhaps we can let the user choose (implement different modes)?
      1. **Or better, we let the user add those storage sources, so they can use multiple of these in parallel.**
