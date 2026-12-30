description: This file specifies the design specifications for Candela. The design attempts to meet the design criteria and job specs in this repo (see the `jtbd-specs` folder). This is mostly still a draft and will evolve over time.
status: draft
author: Daniel D’Aquino
llm-assistance: Almost purely human-written. LLMs were used in this file for administrative tasks like checking or fixing enumeration, and basic punctuation/grammar rules.
---

# Design spec

1. User identity
  1. Accounts shall be Nostr keys.
  2. When pairing multiple devices for a single user, the same key shall be shared between devices.
  3. A special revocation action should exist when user's keys have been compromised.
  4. The user's Nostr key should be offered to be saved to the user's password manager when possible.
  5. The user's private key should not be shown unless strictly necessary, so as to prevent copying and pasting into unsafe locations.
  6. When pairing multiple devices, it should be done with easy mechanisms such as QR codes or invite links, and avoid copying and pasting the key.
  7. Optionally, the user should have the ability to add social recovery to their keys using Shamir secret splitting.
2. Nodes/devices
  1. This system shall be distributed in a private network.
  2. Each node is a program that is able to talk in this private network.
  3. The word "nodes" shall be avoided for relatives or non-technical users, and only used in locations where strictly necessary for understanding or distributed network development. Prefer to use the name "devices" instead. The only nuanced technical difference is that a device can technically run more than a single node (e.g. a linux server with multiple accounts, each running a node program). In most cases, a node is a device.
3. Storage sources
  1. Each node can have multiple storage sources (e.g. a Candela-native storage bucket, existing folders, third party apps such as Immich API), each with different configurable rules.
  2. Data sources are generally a detail for home server admin purposes, and should be hidden in other contexts where it does not serve a purpose
  3. The "existing folder" storage source type should have an option to be "read-only", and the design should make it clear that it will not touch that in such a case.
  4. If the "existing folder" storage source is not read-only, there must be a setting determining where to place new uploads (e.g. an "inbox/" directory)
  5. Home server admin should be able to choose which other people can add new files, and where those new files would live.
  6. Free storage information should be visible to the home server admin, even in other contexts (e.g. via an iOS app)
4. Candela configuration data and other metadata
  1. The Candela configuration data, metadata, configuration, and built-in storage source should live in the user's `~/.candela` directory by default.
5. Photo and media index
  1. The index of existing files shall be made using the NIP-94 spec (or a slight variation thereof). 
    1. The following fields will be used: `url`, `m`, `x`, `size`, `dim`, `blurhash`, `thumb`, `summary` (optional), `alt` (optional).
    2. The following fields will NOT be used: `magnet`, `i`, `ox`, `thumb`, `image`, `fallback`, `service`.
  2. Index and file blob data shall be transmitted using Iroh (See "Transport" below)
  3. A file index entry shall specify and be anchored to the SHA256 hash of the file (`x` tag), which means that the system treats data as immutable by default (since the media file is an archive of the past).
  4. A file index entry shall specify the URL address where the media file can be found (`url` tag), and the URL address shall point to a host of which the author is an owner.
    1. For the avoidance of doubt, if another user hosts a copy of the file, they need to issue their own NIP-94 Nostr event, to advertise that file with an updated `url` tag, and share appropriately.
    2. Each NIP-94 shall have exactly one `url`, so if the user has multiple servers mirroring the same files, they will have multiple NIP-94 events. This rule must be strictly enforced when creating new NIP-94 events, and 
  5. The url field of the NIP-94 event should be an Iroh url (See 6.3)
  6. Each server that hosts a specific file archive of hash "X" shall produce and share a NIP-94 event that links the file content address (i.e. the file hash) with the URL location of the specific copy stored by the server.
  7. Each node, whether a server or a mere client (e.g. a mobile that does not serve photos) should keep a copy of the NIP-94 (media index) events it is interested in. Nodes shall sync such events using negentropy (NIP-77) or a variation thereof.
  8. If the user wants to delete a file archive, they may do so by issuing a NIP-09 deletion request event against a NIP-94 event, and sending it to its connected nodes.
    1. The server referenced in the `u` tag shall honour the NIP-09 deletion request if the server belongs to the same user in the NIP-09's `pubkey` field (See 7.4), but shall not delete the file immediately. It shall retain the file for the retention period, which shall be 90 days by default, and can only be configured via local server configuration, and never remotely. Local server configuration can also choose to completely disable file blob auto-deletion (indefinite retention) (This is to protect users from ransomware in case the nsec becomes compromised).
    2. Since NIP-09 deletion requests are being done against NIP-94 events, and such events are tied to a specific host via its URL, it ensures the following:
      1. Each distributed copy must be deleted individually. There is no single "delete all copies everywhere" command.
      2. One cannot delete a file hosted in a server that belongs to another user, since the server does not belong to them.
    3. Each node shall indefinitely keep records of NIP-09 events, so that it can reject the event when received from other nodes, and thus prevent inadvertently undoing the deletion.
6. Transport
  1. The transport of choice shall be [Iroh](https://www.iroh.computer) by default, to enable automatic NAT traversal and connection on NAT-ed devices without assistance of a dedicated VPN, to satisfy the design criteria of not requiring non-technical relatives to download and configure separate VPN software.
  2. The program may later offer an option of using HTTP for advanced users.
  3. There shall be a serializable URL format for Iroh endpoints so that those can be shared in the NIP-94 events.
  4. Nostr communication shall happen on a custom-made Iroh protocol made for Nostr.
7. Authentication, authorization and security
  1. Authentication happens by signing challenges with the Nostr keys. (NIP-42 authentication)
  2. Server must only communicate with either the admin user, or with "friend" or "invited" users. It must reject connections from unknown users.
  3. Server must only return data (such as NIP-94 events or images) to authenticated users, and only items that they are authorized to see (such as photos explicitly shared with such user).
  4. Candela relays are owned by a specific user via an nsec set up on the relay.
8. Connectivity
  1. Iroh persistent endpoint addresses/tickets should be used for servers.
  2. File data (blobs) must be transmitted using iroh-blobs protocol (https://docs.iroh.computer/protocols/blobs)
9. Nostr relay specs
  1. For privacy purposes, the app shall NEVER communicate or publish events to relays meant for public social media communications. To assert that, any client or node shall require any connected relay to support NIP-42 and NIP-70, by checking the `supported_nips` field on the relay information document.
    1. Furthermore, any node must ensure the NIP-42 authentication steps actually happen before transmitting any information to that relay.
  2. All Nostr events produced by Candela shall be protected events as specified by NIP-70, to avoid the spread of Nostr events to relays the user did not specifically connect to.
  3. The relay implementation shall implement NIP-42 authentication, and not allow unauthenticated communications.
  4. The relay must make an index of NIP-94 `x` tags, to make them queryable through the `x` tag.
  5. The relay must make an index of `i` and `e` tags, to make NIP-22 comments queryable.
  6. The relay shall use SQLite as the storage engine for Nostr events, to optimize for compatibility, easier readability/accessibility by other programs and users in general, and its longevity supported by SQLite long-term support commitments.
10. Social interactions
  1. Comments to images/media shall be done as defined in NIP-22, where the image is referenced using an `i` tag containing a URI with the format `sha256:<SHA256_HASH>`.
11. Media upload locations
  1. Nodes shall use NIP-B7 with a list of Iroh URLs to define the servers where a user will upload their new pictures.
12. Picture sharing
  1. Sharing shall be defined using an event of kind `1070`, which contains an empty `content` event, and contains an `x` tag to reference the event, and a `p` tag to reference the user the author wants to share with.
  2. A server must use those events to check whether a specific file can be shared to a specific authenticated user.
  3. To unshare, users must use NIP-09 deletion requests, which servers must honour.
  4. For a specific file, each user shared with must be a separate `kind:1070` event.
  5. Clients must use that information to display who shared that picture with you
  6. When inviting someone who is not yet connected:
    1. The invite flow should take precautions to not accidentally share photos with an unintended user. This comes from the user tradeoffs in J1 job spec 5.2.1 and J1 design criteria 2.1, which dictates that we must err on the side of caution, even if it comes at the cost of a few extra steps to complete the initial user connection. To meet that design criteria, the following specifications shall be observed:
      1. An invite link shall work for one person only. It is used up once someone claims it. Opening it to visualize it does not use it up, to prevent wasting a share link and causing unneeded work on the sharer side.
      2. Until the invite procedure is complete, the shared photos and related metadata shall not be revealed, to avoid leaving the picture exposed via a public link. To keep the shared link personally relevant to the viewer, the link shall reveal only the sharer name, a note written by the sharer, and a BlurHash of the pictures (see Spec 5.1.1)
      3. When creating the share link, the user must be told what will and will not be shared, as to maintain transparency with the user.
      4. Once the invited person creates the account, the app shall give them a 6-digit confirmation code, instruct the user to send it to the sharer via another messaging app, and to tell them to wait for the sharer confirmation. This is to ensure the new user is who they claim to be, since anyone can type any user name if the share link is leaked to the wrong person.
      5. The sharer shall receive the connection request in Candela, and enter the 6-digit confirmation code mentioned above to accept it. The user should receive a short explanation of why this is done.
      6. Limits: The sharer has 5 chances to enter the right code. The 6-digit confirmation code shall expire after 7 days. The invitation link shall expire in 14 days. The sharer can withdraw an invitation anytime before it is confirmed. Shares can be withdrawn later.
      7. The sharer nodes shall not issue `kind:1070` sharing events or share the private data with the invited person until this procedure is complete.
13. Implementation specs
  1. Implementation shall be done in a monorepo for all supported platforms
  2. Supported platforms are:
    1. Server implementation: Unix (Linux et al), through a single binary CLI written in Rust. Server implementation includes an optional web admin interface and web client interface.
    2. Client implementation: Web (Hosted by the server's CLI), iOS (Native Swift/SwiftUI application), and Android (native Kotlin + Jetpack Compose app)
  3. Rust server implementation shall be made using Rust, Axum, Tokio, Iroh, maud crate (HTML templating), HTMX with minimal client-side Javascript (Follow HTMX principles), Regular CSS/CSS3 for styling, tracing crate (logs/error reporting), clap crate (CLI command line parsing), nostrdevkit (https://github.com/nostrdevkit/nostr), Fluent (for localization).
    1. Web client must be made using a Rails-like MVC code architecture.
  4. Mobile clients must be made using well-organized MVVM architecture, with headless testing using view models.
  5. The core client logic must be made using Rust, and exported via FFI to be consumed by Swift/Kotlin in their native apps
  6. For any external dependencies, a trait must be created, and a mock version must be created to ensure tests are reliable and hermetic
  7. TDD must be used for implementation, with "red"/"green" commit cycles where tests and code skeleton are written first, new tests must fail, and then followed by an implementation commit.
  8. Dark mode is to be supported, and follow the system setting
  9. Use short clean functions, readable idiomatic code, and function headers. Avoid monster functions/structures/files.
  10. Set up GitHub Actions CI
    1. Use Docker to set up the test environment
    2. Create both unit tests, integration tests, and E2E tests where possible (e.g. using Playwright for the web client)
    3. Ensure at least 80% code coverage for tests where code coverage tools are available
    4. Use and enforce `cargo fmt` and clippy linter at CI gates
  11. Try to separate your code into logical commits


# Open questions

1. How to authenticate an invited user before it has generated its own key?
  1. Perhaps create a temporary key which the invited user can use one time, and then the temporary key authenticates the invited user's generated key.
2. In spec 12.6.1.4, how and where is the 6-digit code tracked and authenticated?
