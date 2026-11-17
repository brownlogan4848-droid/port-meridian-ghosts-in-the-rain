# 1.10 Anna Remote Casework

> **Part 1 · Rules of Play** · Chapter 1.10 · `01_RULES/10_ANNA_REMOTE_CASEWORK.md` · Contents: `RULEBOOK.md`
>
> **Use it for:** Anna's evidence requests: modes, timing table and limits (data: `01_RULES/ANNA_REMOTE_CASEWORK.json`).
>
> **See also:** 1.8 Investigation (`01_RULES/08_INVESTIGATION.md`) · 2.6 The Specialist Credential (`02_WORLD/06_SPECIALIST_CREDENTIAL.md`)

**Status:** Canonical, player-approved recurring contact capability from Session 1. **Not** a new noncombat ability slot, implant, equipment upgrade, skill rank, companion combatant or universal hack. Source character: Logan Brown's assigned civic-forensic AI **Anna** (D42, named by the player in Session 1). Read alongside `01_RULES/08_INVESTIGATION.md`, `01_RULES/01_CORE_3D6.md`, `01_RULES/02_COMBAT.md`, `02_WORLD/06_SPECIALIST_CREDENTIAL.md`, and `05_CHARACTERS/01_RECURRING_CAST.md`.

## 1.10.1 Purpose and player control
Logan may verbally delegate a **narrow, case-specific official evidence/records request** to Anna through his existing wrist console and continue moving, searching, negotiating or fighting. Anna prepares and routes the request, may submit a **limited authenticated digital S-RED credential proof** at Logan's express authorization, checks legal scope, tracks responses, and relays releasable source-tagged material. She may handle routine procedural follow-up without repeated player commands. **Logan decides the investigation, scope, disclosure, how to use the information and whether to take legal/physical risks.** Anna does not decide to accept a contract, issue a warrant, seize evidence or make an accusation for him.

## 1.10.2 Request categories
1. **Public index lookup** (open notices, published facility directory, unsealed official registry metadata): available without a roll when reachable and already public. This supplies ordinary context, not protected evidence.
2. **Official casework dispatch** (civil or forensic record, incident packet, chain-of-custody index, witness contact procedure, target/model recall document): Logan must identify a case/reference, record type/source and lawful basis. With live communications, Anna queues ONE active formal request and sends its submission/limited badge proof. An independent official reviewer/records custodian retains the power to release, redact, defer or deny. Use the single dispatch roll below for *first substantive response and the maximum packet size*, not for overriding an access gate.
3. **Prepared field packet** (records already lawfully held, pre-authorized, or publicly accessible but needing sorting/transmission): same dice table, but use **combat rounds** instead of 5-minute casework turns; it cannot request a new controlled-data release, perform forensic miracles or reveal an unreached source clue.

## 1.10.3 Who supplies the dice
**The player enters three self-rolled D6 values** for each new Anna dispatch roll via the permanent Logan companion. Do not roll, simulate or invent Anna's dice. The previously completed Case 09 dispatch 5+4+5=14 remains an already-saved historical result; new casework rolls obey player-only dice input. Anna's natural service roll has no Logan attribute/skill modifiers. Unsubmitted requests do not automatically resolve.

## 1.10.4 One transparent 3d6 dispatch roll per scope
The player or Keeper rolls **natural 3d6**, without Logan's Attributes, Skills, situational modifiers, Stress-push, combat technique or GHOST trigger. Anna is a distinct records-service workflow, **not a combatant with attributes or actions**. Read the natural total on this table:

| Natural 3d6 | First substantive reply after | Maximum separately sourced releasable entries in the packet | Quality and caveat |
|---|---|---|---|
| 3–6 | 4 turns | 1 | Basic index/status; additionally an ordinary procedural bottleneck is identified (not an automatic case-pressure or heat tick) |
| 7–9 | 3 turns | 1 | Basic official reply or one usable source item |
| 10–12 | 2 turns | 2 | Two source-tagged entries if legitimately releasable |
| 13–15 | 2 turns | 3 | Three source-tagged entries if legitimately releasable |
| 16–17 | 1 turn | 3 | Fast, well-indexed packet |
| 18 | 1 turn | 4 | Exceptional indexing, with one useful provenance/custody clarification if sources support it |

For an **official casework dispatch**, ONE turn = **5 in-world minutes**, inclusive of routine routing/acknowledgment. Thus 2 turns = 10 minutes. For a **prepared field packet**, ONE turn = **one 6-second combat round** (or 6 seconds of normal time). Do not switch categories after seeing a roll. In combat, formal requests continue using elapsed in-world minutes, NOT one official turn per combat round. At 1-minute narrative precision, advance the real clock rather than claiming a five-minute petition resolved after a gunshot.

A roll **never grants custody or opens a sealed record**. If the reviewer withholds access, the due reply is an acknowledgment, a redaction, a lawful denial or a list of requirements; up to the rolled entry count can contain permissible metadata. A high roll improves response efficiency and breadth **only within material the lawful source could provide**. A low roll never destroys or permanently hides one of a case's three guaranteed core clue routes. Delay beyond the rolled first reply requires a **specific new outside cause** (court review, disconnected custodian, documented archive outage, no valid permission) and a new visible estimate or next step, not GM convenience. Do not silently give a full video, authenticated sensor log or unearned case solution merely to fill an entry quota.

**Spam and concurrency:** One active official casework dispatch per assigned Anna at a time; allow one waiting scope to be queued. Identical resubmissions cannot reroll latency/entry count until the first result resolves or **something material changes** (new authorization, source, evidence or declared request). Field packets already available may be forwarded while official dispatch is pending, but do not convert them into a second restricted-record petition.

## 1.10.5 Actions, risks and authentication
- **Outside initiative:** a brief verbal instruction is free, provided the console is usable. Anna performs processing asynchronously while Logan takes legitimate actions. This does NOT generate free PC skill rolls, legal authority, additional investigative scenes or clock-skips.
- **Inside initiative:** a short, already-understood casework order can be **free speech**; preparing a detailed new submission, operating a badge/terminal for authentication or reviewing a multi-record packet costs Logan **one Interact action** when attention and manipulation matter. Anna never takes an Attack, Help, reaction, movement or extra PC action. Brief notification/one-sentence status is free; deep evidence inspection consumes appropriate time/actions. Combat time must continue to count toward any pending ETA.
- **Badge:** on Logan's explicit instruction, Anna may send **one case-scoped public credential-verification attestation** via existing legitimate civic channels: active S-RED status, category, the permitted incident envelope and protected registry pseudonym. Preserve a timestamp, recipient and audit trail. No unmasking protected identity or forging/altering a scan, and no automatic jurisdiction, warrant, detention authority or entry to corporate research facilities. An S-RED endorsement provides **expedited application**, not a guarantee of access or police powers.
- **Failure/detection:** actual forged requests, unlawful disclosure or hacked access require separate explicit choices/rolls; a legitimate logged badge check by itself does NOT increase district Heat, force a faction reaction or trigger an ambush. If an identified custodian later reacts to the authenticated request, adjudicate their independent agency and record evidence of observation. An outage, jam or restricted storage is a real obstacle, not an arbitrary AI nerf.

## 1.10.6 Evidence and bookkeeping
For each request, track in chat during play and store **only in the single current session handoff** at session close or explicit cross-chat checkpoint: `request_id`, `case_id`, `mode`, `source_office`, `requested_records`, `authorization_basis`, `badge_proof` (whether/recipient/time, not a secret credential token), `roll_dice`, `roll_total`, `turn_length_seconds`, `turns_to_first_reply`, `first_reply_due_at`, `packet_entry_cap`, `status`, `entries_delivered`, `custody_or_access_limits`. Tag every delivered item with source, release status and evidence grade (Rumor/Found/Corroborated/Contaminated/Verified), plus handler/timestamp when known. A procedural reply is NOT automatically case evidence. Save pending and complete requests in `09_STATE/CURRENT_CAMPAIGN_STATE.md` at the next checkpoint; display a compact pending countdown in narration when relevant.

**Session 1 example:** Logan orders Anna to request Case 09 retinal-evidence access and authorizes sending S-RED proof. Natural roll **5+4+5=14**: first substantive reply in **2 official turns = 10 in-world minutes**, with **up to 3 releasable source-tagged entries**. The official recording and sealed material are **not received or approved by the roll**. Continue Logan's physical descent while request is pending.

## 1.10.7 Invariants
All 74 signed character-creation decisions, Logan's two Standard noncombat abilities, skill ranks, inventory/credit balance, two-actions-and-one-reaction combat economy, evidence-source protections, undiscovered case truth and origin/provenance secrets remain intact. This protocol is a **relationship/service procedure**, not advancement, a third skill, a purchase or an independent combat ability.
