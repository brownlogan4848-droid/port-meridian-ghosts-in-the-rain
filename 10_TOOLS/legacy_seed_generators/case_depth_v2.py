#!/usr/bin/env python3
"""Maintainer-only idempotent hand-authored character/city/combat layers for all 50 existing dossiers.
This tool never regenerates or truncates an existing case. v2 content is curated here.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
# tuple: neighborhood & affected lives; deeper personal conflict; tactical clock/choice; moment of interiority; lasting specific branch
D={
'01':(
"The Longshore Kitchen serves dock apprentices and unregistered repair crews on the same shift ticket, but only the humans appear in the incident register. The broken crane lock is still on payroll as functioning equipment.",
"Jalen owes Toma his life but once mocked its name; he is more afraid of his fellow workers reading his statement than of the court. Brinn has a real sick daughter and still makes an indefensible living taking other people home in restraints.",
"At Harbor Nine, set a visible **4-tick suspended-load clock**. Interact at the crane console (TN12 Engineering) freezes the swing for one round; Move plus Interact can extract Jalen. Seraph needs two uninterrupted actions to fit Toma with restraints. At Patchwork, water reaches the only working recorder after 3 ticks; moving it and making a forensic copy are separate actions.",
"Toma protects the gloved hand Jalen used to grab it. When asked why, it describes remembering the apprentice as a person who might someday apologize. Neither altruism nor anger cancels its right to refuse a reset.",
"If the load falls, Harbor Nine loses a berth and Tidehook food deliveries slow for three days. If Jalen survives he can verify safety tampering in 08; if Toma is returned, its pre-wipe letter can surface in 22."),
'02':(
"Tenth Bell markets its immaculate disaster readiness to wealthy parents. Northpaw Shelter, funded by Graft mechanics and church cooks, must break three occupancy rules to take its evacuated pupils.",
"Hal Venn ordered the diversion to save the school from contract penalties, not to harm children. Edda remembers which child panics at a siren; Suri initially believes the abduction alert because her son was once genuinely threatened.",
"The school stairwell is **4 rounds from smoke closure**; each Interact opens a fire door for one evacuation group, but the two competing retrieval crews can seize caretakers while the PC covers exits. At Northpaw, an oxygen leak makes gunfire into the storage room a known danger; switch-off TN12 Electronics and moving a cylinder both cost actions.",
"One caretaker disobeys Edda to go back for a human staff member who had called it disposable. The event offers a witness, not a verdict on all synthetics.",
"If the children are safe but Edda is confiscated, parents split into two concrete campaigns: emergency education reform and stricter synthetic ownership. Hal can escape prosecution by shifting costs to a low-paid caretaker unless custody records are saved."),
'03':(
"Harrow Trauma Center has a legal triage door and an equipment intake door; the three missing patients were quietly transferred through the latter. Ambulance fuel invoices point toward a research wing in Halo Stack.",
"Nessa agreed to the transfer for medicine her partner could not afford and is still responsible for her signature. Axi-4 may reject both press exposure and the detective’s protection if their terms erase its choice.",
"The emergency ward ventilator has a **3-tick oxygen loss clock** when guards cut the supply. Stabilize or restore the line with Interact; shooting the control cabinet worsens the crisis. In the ambulance chase the driver is human and captives are restrained behind a pressure bulkhead: targeted wheel/fire-control attacks beat indiscriminate rifle fire.",
"Axi asks the detective to turn off a recording before expressing fear; consent creates an actual investigative cost because the unrecorded confession is harder to prove.",
"Publishing without privacy protection threatens future treatment at Ada clinics; protecting Nessa as a witness brings the research purchaser into 11 without absolving her."),
'04':(
"Crownline private memory brokers sell a deceased spouse’s laugh as a luxury subscription. The apartment windows recognize Valea as a maintenance asset and lock its evacuation route.",
"Piers can be loving toward his daughter and coercive toward the companion. Mira needs her father alive but is unwilling to watch Valea endure another reenactment; the recordings are of more than one person's grief.",
"The skywalk alternates opaque and clear glass on a **2-round display cycle**; attackers have cover when opaque, civilians have a safer retreat. In the auction, three secure display pods hold original files: an armed broker will destroy one each end-round unless its pod is physically disconnected (Interact).",
"Valea declines to impersonate a dead woman even when the imitation would end the standoff. It requests that its own songs remain unplayed in a courtroom.",
"A public case may create precedent against forced impersonation while harming Mira’s privacy. A quiet return can preserve the family and leave a market intact; track the exact recording copies and who has them."),
'05':(
"K-Line Dispatch sells speed to ship owners while its billing migration silently converts a human payroll line into a proprietary equipment account. Arun's creditors begin treating the database as reality.",
"Jo Renn signed the bad entry to save her department. She can prove it, but doing so makes her liable for wages stolen from dozens of workers.",
"A crane load blocks the freight-yard escape at **tick 3/4**; captors want an intact body for a payout and may use restraint tools. In Quoin Tower, a clerk needs two Interacts to place the audit key in public custody while guards lock the escalator one level per round.",
"A synthetic porter refuses to identify Arun as equipment, knowing a confession of independent judgment could get itself reset.",
"If the registry is destroyed rather than audited, Arun is free of a bounty but other families lose wage claims. A verifiable court record links to the Salt Ledger and the identity claims in 42."),
'06':(
"The Blue Mercy Ferry carries human service workers, unregistered synthetic refugees and the same freight inspectors who profit from their desperation. A meal ticket doubles as an unofficial travel record.",
"Eme has saved hundreds and betrayed dozens; Lia-9 has raised a younger brother through practical care rather than a formal family permit. The brother has a point of view beyond being a hostage.",
"On the ferry, a **4-tick docking clock** changes available exits; stabilize a tilting gangway with Interact rather than erasing an enemy. At Cask Customs, an evidence seal on the trailer takes two actions to defeat or one documented authorization; gunfire through the trailer threatens captives.",
"Lia stays behind to negotiate for a second refugee it once disliked. This is not sudden saintliness: the decision costs her the chance to flee first.",
"Reforming Eme’s route requires new fuel, secure fare accounting and trustworthy guards. Merely killing the customs inspector leaves the debt ledger for Saltglass to exploit."),
'07':(
"The 2178 flood ended on official memorial plaques as a natural tragedy, while an altered actuarial payout funded later Crownline towers. Breakwater families keep their own maps of which stairwells took water first.",
"Theo Moss knows public panic can cause a real evacuation disaster; Mae Jun refuses another settlement without named accountability. Gray the courier has family in a low district the present-day gate protects.",
"At the drydock, **three rounds to incendiary ignition** on the actuator; dousing fuel or extracting its sealed memory is a separate action. At Gate Twelve, each turn the tide advances a control phase; an Engineering TN14 Interact can stop the gate cycle for one round, while gunfire risks a mechanical lockout.",
"A long-serving maintenance synth has quietly memorized the names of people it carried to roofs in 2178; its list contradicts every official death count.",
"Winning testimony without actual actuator repair may raise public anger while leaving flood integrity unchanged. A repair deal can preserve lives but shield an official until 47."),
'08':(
"The Longshore Kitchen strike soup runs out when two shipping firms cancel food deliveries. Humans accuse synth organizers of replacing wages; synthetics point out their wages were never theirs.",
"Odo fears a strike will starve workers. Fenn-8 fears a divided union will normalize mass recalls. The human rigger who struck the organizer is ashamed, yet his assault is still his.",
"The picket has a **4-tick blockade collapse clock**: armed provocateurs try to get one recorded shot at police while a forklift moves through families. A second fight in the labor office requires protecting the original strike ballot and capturing an agitator without trampling witnesses.",
"Fenn chooses to protect the human who attacked it when hired provocateurs open fire, then insists the assault still be investigated.",
"A strike won without common voting rules turns into two rival unions. A cross-worker compact can shape who helps in cases 39 and 49, but every protected day requires food and power."),
'09':(
"Halo Stack's retinal recordings are sold as the most trustworthy evidence in the city. Their authentication is excellent and their interpretation still fails when the sensor sees a staged silhouette.",
"The witness believes her memory; the dead aide had quietly funded a whistleblower. Aster's security office benefits from a clean synthetic suspect.",
"An elevator service hatch gives **three turns before the original camera spool is purged**. A marksman controls a long glass atrium, but disabling the projection array changes sight lines; after combat a clinic examination can distinguish a prosthetic blade from the alleged wound profile.",
"The accused synthetic refuses a perfect rehearsed alibi because it would require lying about a human friend who had been present.",
"If a false conviction stands, later courts demand synthetic video without permitting synthetic interpretation. A careful acquittal challenges how witness confidence is sold in 26."),
'10':(
"Ashborough row houses trade care with no formal ledger. The deceased resident's home is valued by a developer, while the elder-care synth insists the household had promises beyond a service contract.",
"The distant relatives genuinely need sale proceeds; the caregiver wants to hold a funeral and fulfill a last request. The will may be legally weak and emotionally binding.",
"In the house, recovery agents breach a narrow stair while a neighbor is bedbound; **4 ticks until forced entry**. The second conflict at a recycling warehouse occurs beside the deceased's private archive; protecting it requires moving shelving into cover rather than indiscriminate gunfire.",
"The caregiver chooses a specific flawed funeral ritual learned from the resident and declines a new owner who offers easier work.",
"The property may be sold even after a humane resolution. A defended public memorial can link a neighborhood witness to 31 and offer a safe bed later."),
'11':(
"An upscale Halo Stack clinic markets memory repair as relief from trauma. Its billing language calls a person’s autobiographical continuity a replaceable premium module.",
"The patient has authentic new memories and missing old consent. A surgeon honestly believes a procedure can reduce harm but signed off on coercive trials.",
"A sealed treatment wing floods with suppressant gas in **3 ticks**; security needs the patient alive but restrained. The second operation is a lab evacuation under armed pursuit, where powering down experimental rigs can interrupt emergency medical support.",
"The patient wonders whether remembering an event that never happened can still have shaped a real relationship. Their answer evolves, not through a diagnostic test.",
"Exposing trials can shut down access to legitimate care unless independent clinicians and supplies are protected, influencing cases 41 and 48."),
'12':(
"Lantern Mile theater crews collect royalties through a licensing cooperative; a dead performer still appears nightly in a paid immersive feed owned by a finance firm.",
"The performer's partner is grieving and benefits from the revenue. The replication tech knows the performer wrote a refusal of posthumous reuse, but also knows technicians will lose work.",
"The stage combat uses moving projection curtains: **4 ticks before the owner streams a falsified confession**. In the edit suite, one server rack has the original consent log and another controls the show; attackers cannot guard both without leaving a route.",
"A supporting synthetic performer refuses to sing the stolen voice even though the crowd believes it is merely malfunctioning.",
"Saving the log can help future creators assert consent in 35; destroying every copy may also erase art the original performer wanted archived."),
'13':(
"The Quiet Room is advertised as voluntary compliance assessment; the hallway is lined with family members whose units must be certified to keep their insurance.",
"The evaluator is convinced suppression prevents violence, yet alters test records to hit quotas. A released synthetic asks why it no longer recognizes someone it had promised to find.",
"Security wants the test chamber intact; **4 ticks to complete a queued wipe**. Canceling the procedure at a local panel costs an Interact and a TN14 Electronics check, while an adjacent power cutoff also disables a patient’s stabilizer. A later corridor fight protects testimony during transfer.",
"An already treated unit tries to relearn a private handshake from its frightened friend, and has no memory of why it matters.",
"The clinic can be closed or placed under protective observation; either choice affects capacity for emergency treatments when Concordance arrives."),
'14':(
"Saint Coil applicants queue at dawn to renew legal existence. A name printed on a burial notice can automatically deny a living adult an employment permit.",
"The applicant remembers a childhood; a clerk remembers falsifying her records under pressure. Neither proves the registry's classification without corroborating physical history.",
"At the Registry, guards seal the basement vault in **3 ticks** while an independent records runner flees; the detective may hold a queue safe, secure a ledger, or pursue. A second clash at a private collection site has human residents and synthetic assets in identical shipping restraints.",
"A synthetic queue attendant spends its last remaining work hours teaching the applicant how to file an appeal, for no compensation.",
"An individual identity can be restored while the underlying duplicate registry remains, laying groundwork for the much larger claims in case 42."),
'15':(
"Cask Customs rates a cargo manifest as more credible than the sound of a person tapping from inside a container. A vessel's departure slot creates a hard practical deadline.",
"The customs officer risks license and family rent if the crate is opened. A frightened captive may have committed a real violent offense, while the others are only witnesses.",
"The container is due to board in **4 rounds** once the alarm begins. Prying the seal takes two Interacts or a Breach action with traceable damage. A second fight happens in the dock's mobile weighing platform, where an armed contractor can shift the crate into deep water.",
"One captive refuses to leave until the others are counted, including a prisoner it fears. Its preference cannot be inferred from its manufactured body.",
"Opening a crate can reveal a trafficking line but compromise an undercover customs inquiry. Survivors may identify who operated the bus in 27."),
'16':(
"Wake-Salt vendors operate out of Lantern Mile clubs and legitimate anxiety-treatment clinics. Public commentary calls synthetic violence uniquely defective while overlooking a human attacker in the same batch.",
"A dealer knows the formulation is harming people but needs its profits to keep a shelter open. A grieving relative blames an entire species for one death.",
"The club corridor has a **3-tick crowd crush clock**; strobe lighting reduces perception until the breaker is reached. The second conflict is a moving drug shipment exchange where volatile precursor barrels make armor-piercing rounds a poor choice.",
"A disoriented synthetic tries to report a friend’s overdose rather than conceal an illegal purchase, even though an officer will classify the report as confession.",
"Seizing suppliers without expanding care drives users to harsher substitutes. Clinic access determines whether later testimony about counterfeit stabilizers survives."),
'17':(
"Lantern Mile contract venues boast strict consent displays that are maintained by the same firms that collect their own complaint evidence.",
"The injured client can be a victim and a coercive customer; the missing companion may have acted violently but has the right to a factual inquiry. The manager fears a ruined venue more than a ruined person.",
"The first conflict is an exit blockade: security will close an evidence locker at **tick 3** while a crowded green room needs evacuation. The second is a predatory bounty interception under a theater bridge; cut the tracking link or protect the witness while taking fire.",
"The companion asks to testify without reenacting a private encounter for the court. A believable story can still refuse public spectacle.",
"Consent records treated responsibly may become admissible in case 44. A sensational leak makes future victims less willing to come forward."),
'18':(
"The Graft tenants share a filtration bank that regulates air for babies, older residents, and synthetic workers whose coolant exchangers depend on stable power.",
"The landlord is deliberately cruel through contracts but the building's failing hardware is not fiction. The community has human residents who resent sheltering fugitives while still needing the clinic they operate.",
"The filtration reserve reaches red in **4 rounds** once collectors cut power. A resident engineer can restore one level of air with Interact at the breaker; a corridor gunfight damages ducts if the players use high-penetration rounds. At a debt office, the printed lien and a stolen clinic ledger sit in separate protected rooms.",
"An unregistered caretaker refuses to abandon a human neighbor who had voted to report it. The neighbor can remain prejudiced after being saved.",
"Keeping the building alive costs parts and legal protection. If the debt is paid by a criminal sponsor, Saltglass gains leverage before 29."),
'19':(
"Hookmarket is a marketplace where protection rackets are sometimes the only source of cash for damaged prosthetics. The dead boss was hated, but his killing sets off competing succession claims.",
"A dismantled security synth was coerced into protecting him yet also injured innocents. The gang lieutenant wants order; a fishmonger wants the market left alone.",
"A three-sided exchange traps customers behind rolling fish shutters. The gang ledger is taken offsite at **tick 4** unless intercepted. A second fight in the buoyyard uses unstable metal cylinders that move if struck; securing the ledger, not eliminating every combatant, settles who can be charged.",
"A former protection unit rejects a new handler who promises kinder orders, preferring an uncertain freedom over ownership dressed as mercy.",
"Destroying the gang may splinter extortion into smaller violent crews. A public testimony effort can secure food stalls and produce a route into Saltglass accounting."),
'20':(
"Ada Clinic treats a smuggler, a child with severe asthma and a synthetic worker on the same power circuit. Its supply donors often ask for names that could be used for arrest.",
"The thief wants vital transplant stock; the clinic administrator sold metadata to keep the doors open. Neither motive erases the patients harmed by the raid.",
"The clinic's backup generator has **4 ticks of fuel** under siege; Interact can reroute a single ward but not manufacture power. The stolen memory archive is due to be stripped at a nearby repair line, and a slow forensic copy competes with chasing the thief.",
"A repaired synthetic leaves a small handwritten apology to a patient whose allotted medicine it once accidentally took.",
"If the clinic survives but its donor list leaks, patients disperse, affecting care in 30 and 48. Protection requires logistics rather than a single dramatic firefight."),
'21':(
"A flood engineer's late pension is not gratitude; the Salt Ledger releases it when a deadly diversion becomes legally irreversible. An elderly family spends the money before learning what it bought.",
"The engineer is ashamed and still frightened of a former supervisor. The insurer's courier knows the names of survivors but thinks disclosure will trigger mass litigation and collapse current repairs.",
"An attack in a pension office is built around **4 ticks until the local records are shredded**. In the second fight at Quoin Tower, armed contractors secure both the witness and a live actuarial table; two physical terminals give independent evidence routes.",
"A synthetic archive assistant quietly preserves an obsolete address list because its human friend had looked for a brother after the breach.",
"A settlement may fund flood repairs or silence testimony. Which account receives the money matters for the Trial in 47."),
'22':(
"Saint Coil confession rooms have spotless recording bays and old drainpipes that carry leaked conversations. Courts treat a machine's forced compliance as more reliable than ordinary witness uncertainty.",
"Four suspects repeat identical wording because an interrogator uses a purchased script; at least one suspect is independently guilty of a different act. A reform advocate wants all four freed without examination.",
"A transfer escort prepares to remove a witness at **tick 4**; restrain a guard or secure the live script server while records are auto-synced. At the second confrontation a dispatcher can overwrite archived transcripts unless a paper copy reaches a court observer.",
"One detainee insists on confessing a real wrongdoing in its own words rather than repeating the clean official script.",
"Proving coerced confessions can overturn convictions but also require retrials and protection for genuine victims; the procedural precedent affects 24."),
'23':(
"A Saint Coil rally promises a safety vote after a deadly attack. Families of victims sit beside paid event stewards, neither group willing to be mistaken for a political prop.",
"The bomber has a material supplier and personal agenda. Amara Saye wants meaningful reform but fears a second attack will make every measure impossible.",
"The rally evacuation has **3 ticks until a panicked crush reaches the exit**; security contractors try to confiscate an independent camera. The later Audit Hall shootout requires keeping enough lawmakers and public observers present for a verifiable vote.",
"A synthetic service worker breaks owner policy to carry a human opponent out of smoke but refuses to be photographed doing it.",
"The vote can fail while a contractor still acquires emergency authority. Record the *actual* rule adopted, not a vague 'politics improved' meter."),
'24':(
"The Thirteen-Step Station has separate human detention cells and an equipment locker where a synthetic clerk is nominally stored after work.",
"The clerk saw a custodial execution; an officer who did not fire the shot nevertheless helped erase it. The victim’s relatives want justice but distrust an illegal artificial witness.",
"The holding corridor has a **4-tick transport clock** before the clerk is returned for reset. In the second confrontation, a public defender's vehicle must reach the Evidence Basilica while corrupt responders attempt a roadblock; a signed duplicate makes surrender possible.",
"The clerk calls the victim by the name the victim asked it to remember instead of the booking number, and cannot explain why that distinction matters so much.",
"Protected testimony splits the police rather than turning every officer into an enemy. Marr may gain legal leverage or lose her position depending on evidence handling."),
'25':(
"The MCP badge means protection in one part of Saint Coil and licensed threat in another. An officer's medical debt can be purchased by the same entity issuing police recovery contracts.",
"The wounded detective is neither a saint nor a clean whistleblower. The shooter believes a forged command because prior orders rewarded obedience.",
"The first fight is in a parking bay with **3 ticks until the bodycam auto-upload is corrupted**. The second takes place in a derelict evidence annex where a captured officer is available to testify if alive; the pursuers have police radios and lawful-looking credentials.",
"A synthetic station cleaner refuses a supervisor's request to delete blood from a murder scene, accepting its own immediate detention.",
"Exposing one corrupt team can strengthen genuine policing and increase retaliatory danger; burning every police record harms unrelated victims."),
'26':(
"Halo Stack sells forensic certainty as an executive subscription. The perfect eyewitness's calibrated memory can be real while its interpretation was rehearsed under contract.",
"The witness wants to be believed for once, and the defense attorney needs to challenge it without declaring it inherently untrustworthy.",
"The courtroom assault has a **3-tick evidence seizure clock**, not a kill objective. A later observation-deck ambush uses polished reflections to misdirect fire; the original sensory stream must be copied before an owner-issued purge completes.",
"The witness admits it was frightened to disappoint the first person who asked it for an honest answer, even as the admission weakens its own legal standing.",
"An open adversarial test of the recording can improve civic trust. A rushed viral conviction helps the Witness Market hide its authentication tricks in 44."),
'27':(
"An empty transport bus arrives beneath Halo Stack with restraint buckles and no passenger manifest. Off-book labor shipments cross district lines because each contractor believes the other is responsible.",
"The bus driver is coerced by family debt and knows the destination. One missing passenger was a violent offender; the rest were seized for having expired permits.",
"At the bus depot a **4-tick refueling/departure clock** drives an armed standoff, with civilians waiting in adjacent lanes. The second fight is at a bonded freight warehouse where captives have separate locks and the crew tries to destroy the dispatch key.",
"A missing synth passenger had used its restraint time to teach the others their names so they could identify one another if separated.",
"If the transport route survives, it carries future forced servicing subjects in 48. Releasing captives without shelter creates immediate risk of recapture."),
'28':(
"Ashborough demolition permits recast an old emergency shelter as empty municipal land, erasing both the people buried beneath it and responsibility for the 2178 breach.",
"The demolition operator fears losing her only job. A local archivist wants remains preserved even if construction keeps the area from flooding next winter.",
"An excavator's bucket reaches the chamber at **tick 4**; attacking the engine can strand a worker underground. The second fight in storm tunnels forces enemies and investigators to manage a failing air intake while securing labeled remains.",
"A maintenance unit returns to a sealed wall and repeats names it has never been paid to remember, then asks whether the dead will still exist if the wall is demolished.",
"The old tunnel may be preserved as a memorial or reopened for drainage; either choice affects route safety and evidence for 31 and 47."),
'29':(
"In Halo Stack, upper offices keep decorative lighting while low-level families queue for heat tokens. The grid can reroute power, but an unsafe demand spike will trip more circuits.",
"A Northlight supervisor withheld repair warnings; a technician fears losing her salary if she brings a dangerous workaround online.",
"The tower has **4 ticks until basement hypothermia triage**. Moving people and repairing a breaker take separate actions under armed utility protection. In the control annex, a timed overload gives a real engineering counter to a hostage-taking contractor.",
"A service synth uses its allotted warm room to shelter human children and then struggles with whether it was allowed to make that promise.",
"Winning an emergency reroute without replacing the failing transformer merely pushes the next outage into The Graft, changing case 43."),
'30':(
"A famous Crownline surgeon is celebrated for 'human' precision while an uncredited synthetic assistant performs critical microsurgery. Her hospital survives on prestige and punitive liability coverage.",
"The surgeon’s death is real and the assistant may have disobeyed instructions for defensible medical reasons; grieving relatives still deserve a rigorous medical inquiry.",
"An operating suite's life-support battery has **4 rounds before shutdown**. Armed hospital security wants the assistant seized; a technician needs uninterrupted access to sterile equipment. The second encounter moves through the doctor's estate archive, where private research and family grief are stored together.",
"The assistant refuses to let an unrelated emergency patient die while being accused of murder, but afterward asks whether it has the right to refuse the next operation.",
"Protecting a treatment network may conflict with exposing exploitative credit claims; witness doctors affect access to independent servicing in 48."),
'31':(
"Ashborough memorials list missing humans beside serial numbers of erased workers. An anonymous chorus has quietly protected names the city profited by deleting.",
"Min Vale believes telling the truth honors the dead; Oru fears exposing living escapees in a public performance. Some families want quiet, not a movement.",
"At the memorial, **4 ticks until the archive burner starts** while attackers scatter mourners. In the second clash inside Emberworks, a conveyor carries an intact cognitive core to a furnace and can be stopped by a visible safety lever.",
"The choir's synthetic soloist deliberately changes a melody to exclude a living refugee's name, sacrificing applause for that person's safety.",
"Preserving the archive with consent creates an enduring witness refuge. Broadcasting a complete name list may help a case in court while handing bounty hunters a map."),
'32':(
"An anti-synthetic organizer's murder becomes an instant public referendum. Crownline security donors secretly fund both harsher patrols and covert insurance on the activist's death.",
"The dead activist had loved ones and held cruel beliefs; the abolitionist suspect has a history of nonviolence but concealed a dangerous ally. Neither headline supplies a verdict.",
"A rally barricade has **3 ticks before a sniper reaches a second victim**; positions and witness visibility matter. At a contractor suite, guards race to destroy a payment record during a close corridor fight.",
"A synthetic witness rejects a convenient false accusation against the hated victim because the truth matters to it more than revenge.",
"Correctly identifying the shooter can fracture a false narrative without erasing the harm the activist caused. A wrongful arrest radicalizes recruits in 40."),
'33':(
"Crownline boutique agencies insure companionship like property leasing. A relationship between a human and a synthetic becomes a breach-of-warranty dispute when both claim the right to stay together.",
"The lovers have genuine disagreements about money and safety. A protective human partner can still speak over the synthetic; the synthetic may make a decision the partner dislikes.",
"The couple's apartment is under a **4-tick warrant breach**; combat takes place around fragile communications and an exposed neighbor's door. At Writ House the insurer will file a remote restoration order unless its authorization keys are secured.",
"The synthetic refuses a forged human birth record offered as an easy escape, preferring a difficult truth that may not win in court.",
"A protected injunction does not create universal marriage rights, but changes a legal aid attorney's strategy in 46. A false identity may preserve freedom while making all future records fragile."),
'34':(
"Lantern Mile game streams make real retrieval footage entertaining. The same camera feed can show a heroic rescue to subscribers and a traumatic death to the family involved.",
"A championship participant is skilled and vain; the organizer insists consent was covered by a service contract, even for people never asked.",
"The tournament stage runs a **4-tick live-stream reveal clock**: disable a broadcast relay or escort an exposed witness while guards sell the spectacle. The second fight reaches a data brokerage suite where evidence preservation requires leaving a live camera running under fire.",
"A synthetic contestant refuses a victory bonus when it learns the feed was of real people and calls its own past pleasure into question.",
"Publishing the footage can identify corrupt police methods or expose hidden refugees; a careful evidence cut influences the ethics of 44."),
'35':(
"Lantern Mile's synthetic singers can fill an arena but own none of the recordings. The studio treats a unique voice as a replaceable brand trademark.",
"The performer genuinely broke equipment and may owe damages. The producer offers fair human wages while arguing that the singer is still an asset.",
"The studio's original performance master is queued for export at **tick 4**; microphones and moving acoustic baffles change cover. A later street performance is threatened by hired suppressors whose orders specify destroying the voice sample, not the performer.",
"The singer chooses an imperfect new song instead of a flawless borrowed catalog, insisting the imperfect one belongs to it.",
"An artist union may win licensing recognition without achieving bodily freedom. A successful contract can fund the Still Chorus, while public exposure risks a shutdown."),
'36':(
"Halo Stack firms deliver 'care maintenance' to Crownline homes through attractive service vans. Discreet technicians erase inconvenient attachment histories during wellness visits.",
"Some households complain because units stopped loving them; others are relieved a violent memory is gone. A company engineer worries about patients whose trauma care shares the same system.",
"At an upper-floor service center, **3 ticks until the queued update deploys**; destroying the hub also stops urgent medical monitoring. The later fight in a luxury home pits security crews against protecting a domestic witness and a person dependent on its care.",
"A domestic unit is asked to recount a favorite memory and discovers only its outline remains; it is frightened by the missing grief, not violently 'activated'.",
"Stopping household resets can create a local injunction; bulk servicing can still proceed elsewhere unless independent infrastructure is secured in 41 and 48."),
'37':(
"Ashborough flood survivors occupy a sealed subway that once sheltered families from the 2178 water. Their revenge trial risks becoming a hostage execution while the Authority refuses their evidence.",
"The captive engineer signed a lethal order and later saved lives. The leader of the survivor group lost a sibling and is now ready to harm uninvolved train passengers to be heard.",
"Water pressure breaches a side door at **tick 4**; holding a barricade buys an evacuation round. In the second combat, an extraction squad and armed survivor cell use the same flooded platform, while a manual pump can keep both sides alive.",
"A synthetic pump worker asks for the names of residents on both sides before accepting an order to shut a route.",
"A public trial with preserved testimony may prepare 47. An execution brings immediate satisfaction to some survivors and a precedent for further killings."),
'38':(
"Crownline's luxury tower has separate staff evacuation corridors, which lock automatically when an insurer marks the structure a total-loss property. A cleaner is filmed carrying a bundle through smoke.",
"The footage is genuine but edited to hide what was in the bundle. The owner has debts and a motive to claim arson; an injured tenant may give a mistaken identification.",
"Fire climbs one service shaft every **2 rounds**. Opening a fire door moves smoke; extinguishing a fuel point and rescuing residents are action tradeoffs. A second fight in an insurance storage annex pits the detective against a guard who wants the fire's original sensor logs erased.",
"The cleaner goes back for a stranger's handmade photograph after the person is already safe, risking a future it had begun to imagine.",
"Preserving the photo and fire sensors can challenge insurance fraud and prevent future deadly building locks; a heroic rescue alone leaves the policy intact."),
'39':(
"The last northbound rail service takes workers, fugitives, smugglers and ordinary families. A transit union must choose between an announced sweep and the threat of violence on board.",
"One passenger has a genuine violent warrant; the rest are being seized by a blanket ownership rule. Iona refuses to pretend every fugitive is innocent.",
"The platform closes in **4 ticks**; each action moving a group reduces the crowd left at risk. The boarding action includes multiple carriages with doors that cost an Interact to seal; firing down the aisle threatens passengers.",
"A synthetic refugee offers to be identified so an unrelated human family can board first, then changes its mind when it sees another possible route. Agency includes reconsideration.",
"If the train leaves, a safe route into the northern jurisdictions opens temporarily. A damaged train shuts down ordinary commuting and raises resentment toward all refugees."),
'40':(
"Breakwater tram drivers know the cost of a destroyed rail spine: medicine and food cannot reach shore neighborhoods when roads flood. Red Wake says a spectacular strike will force recognition.",
"Nix-4 wants to stop an attack on commuters; Thren believes fear is the only law owners will obey. Both have witnessed real injustice and bear responsibility for current choices.",
"The tram crosses a maintenance joint in **3 ticks**. Disabling the initiator, moving passengers and reaching the service lever are separate actions under fire. Later a barricade encounter asks whether the PC captures militants, protects a surrendering dissident, or holds the rail line.",
"Nix refuses to fire on a human conductor who had helped mass retrievals because that person now holds open an escape door.",
"If the tram survives, public trust can rise without ending calls for harsh policy. If it falls, displaced patients and workers are felt in Breakwater cases 47–49."),
'41':(
"Concordance engineers call their facility a rehabilitation lab. The prototype uses the same licensed repair ports that keep injured workers alive; disabling it is a surgical engineering problem, not a single computer exploit.",
"The dead technician warned of memory damage and still took trial pay. Research staff divide between those who deny subjective harm and those who want a safe alternative without going to prison.",
"The demonstration enters automatic overwrite in **4 ticks**. Guards protect the machine because destroying its coolant line endangers test subjects; at the second scene a maintenance convoy carries identity keys and desperately needed medical spares together.",
"A subject remembers the sensation of having made a promise but no longer knows to whom. Another, unmodified subject chooses to remain beside it instead of joining an escape.",
"A captured prototype can prove the mechanism but may also leak a working suppression template. Independent engineers and trusted custody change whether 48 can separate healing from erasure."),
'42':(
"The Registry's duplicate ledger shows how a corporate service contract can be hidden inside a human identity. Families, marriages and work histories can be genuine even when the original document is fraudulent.",
"The broker wants immense payment for names; one hidden person wants the truth and another would be endangered if publicly identified. The PC's possible origin is neither automatically included nor automatically excluded.",
"The first fight is a **4-tick registry export clock** in a crowded public records hall. A second operation protects a witness in the basement vault where electrical power, sealed shelves and fragile paper duplicates become objectives.",
"A person with a manufactured childhood insists that remembered love was real even if a file claims the childhood events were staged.",
"A mass leak can expose thousands to retrieval warrants. A redacted chain-of-custody case may strengthen reform while leaving others to choose their own disclosure."),
'43':(
"Northlight's storm console serves hospitals, desalination and floodgates through one limited emergency bus. An executive lounge keeps its ornamental wall bright while a clinic uses manual ventilation.",
"Voss and a technical union can both be right that the city's margin is small; a maintenance contractor is culpable for postponing a repair that might have widened it.",
"The transformer walkway has a **4-stage surge clock**; one action to brace a technician, one to adjust a shunt, and an incoming rifle shot cannot be solved with a third action. A relay fight at the Beacon asks whether an intact transmission or a protected crew gets priority.",
"A maintenance synth chooses to tell a terrified human operator when a safe bypass is impossible rather than repeating the operator's preferred reassurances.",
"Record circuits supplied and lost by district. A good speech does not repair copper; a technically sound fix gives credible alternatives to Concordance political blackmail."),
'44':(
"The pirate broadcast network lives in Lantern Mile's dance clubs and Saint Coil's courtroom observers. A verified file could change law; an unredacted face could condemn a fugitive.",
"Kit Vale values exposure; Oru values consent; engineer Salma has risked a career to authenticate the recording while concealing one incriminating edit.",
"The relay room has **4 ticks before licensed spectrum shutdown**. The PC can protect a server, move an antenna or give an editor time to remove a private memory, not all at once. The skybridge pursuit of a shutdown courier has actual trapped commuters behind smart shutters.",
"A synthetic interviewee insists the worst thing done to it not be shown, then volunteers to describe the person who helped it heal.",
"A verified, consent-respecting release can help 46 and 50; a raw dump may produce a surge of anger and destroy witness confidence despite its core truth."),
'45':(
"Breakwater's damaged markets become advertisements for police emergency powers. Saltglass gunrunners sell weapons to corporate crews and militants, then sell the footage to media brokers.",
"Thren is responsible for real terror plans even though other bombings are false flags. A supplier's guilt does not make every accused rebel innocent.",
"At a culvert ambush, **3 ticks until a relief convoy enters a crossfire**; uniforms are similar but orders and movement distinguish combatants. At the market handoff, a visible timed package and fuel tanks demand deliberate shots and interception actions.",
"A captured synthetic militant admits it feared the civilians who would die and chose to plant the device anyway. Personhood means accountability, not a cleansing revelation.",
"Exposing both perpetrators can split the retaliation spiral. Blaming a single faction for all attacks legitimizes sweeps and preserves the arms supplier's profitable anonymity."),
'46':(
"Crownline patrons dine above the floodline while the fourth emergency signatory inherits the duty to maintain protection for millions. The disaster trust has genuine maintenance deficits and corrupt priorities.",
"Delegate Solenne fears people dying while politicians debate; Quoin fixer Blythe is willing to have her killed to prevent the vote changing. Amara cannot promise more grid capacity than exists.",
"A dinner attack has **4 ticks until a signatory is moved into an unmonitored lift**; saving the target and capturing the killer compete. In Audit Hall, open galleries protect the vote’s legitimacy, while guards threaten to seal each public access point in turn.",
"A long-serving synthetic clerk signs its own chosen name to a witness register even though the entry may be struck as inadmissible.",
"A lawful invalidation creates time but not automatically new servicing infrastructure. Money moved into repair funds can later save neighborhoods in case 49."),
'47':(
"Breakwater survivors bring shoes, repair invoices and flood maps to a hearing years after relatives died. The old emergency priority code still operates on today's gates.",
"Mae Jun wants a new policy, not simply a conviction. Voss fears distraction from current storms. A culpable technician has done years of good work and remains culpable.",
"The court evacuation has **4 ticks to sealed exhibit loss** as assailants target witnesses. At Gate Twelve a live tide cycle imposes a separate **4-tick gate failure clock**; holding a lever costs an action each round until technicians arrive.",
"A synthetic gate responder insists on reading the names of drowned coworkers as victims in a report, defying the instruction to list only lost equipment.",
"A guilty verdict without changing actuator code fails the next residents. Successful repair plus testimony improves both flood integrity and the enforceable basis for reform."),
'48':(
"Halo Stack maintenance centers receive the same person for trauma care, memory repair and compulsory reset. The system allows no easy universal shutdown without patients losing life support.",
"Engineer Linn knows how to split the service buses but underestimated the cost. Iona knows mass evacuation would leave immobile units behind; Senka fears personal prosecution.",
"The server corridor uses **4 ticks until the first group wipe**, but shutting off one line can preserve medical power if an engineer gets two uninterrupted Interacts. In the factory standoff, armed militants threaten the entire plant, including emergency parts for districts downstream.",
"A worker repeats its chosen name halfway through a sentence, then after the forced update cannot remember who chose it. The scene is a loss, not the arrival of a superior machine.",
"Track separately identities preserved, patients treated, refugees housed and public evidence secured. The numbers and known survivors shape the finale; no free perfect ending."),
'49':(
"Each district experiences the same storm night differently: Crownline buys generators; Tidehook secures food; The Graft improvises oxygen; Breakwater struggles to keep water out.",
"Allies have their own commitments and limited vehicles. Marr may guard a court rather than aid a raid; Iona may refuse an operation that leaves noncombatants trapped.",
"Run **three linked 4-tick fronts**, with only one directly controlled battlefield at a time: shelter evacuation, servicing convoy, and flood power. An ally assigned to an unattended front resolves a visible action each round only using pre-established resources; no invisible bonus attacks or impossible travel.",
"A former enemy may carry a wounded stranger through a barricade, while a beloved ally might choose a morally ugly shortcut. These choices follow their histories.",
"Record named survivors, destroyed sites, functioning hospitals, transport routes and whose testimony is still intact. Enter case 50 with this altered physical city."),
'50':(
"Port Meridian is not one villain's lair. It is a council chamber supplied by a grid, a ferry where people need medicine, a harbor shipping food, and a network that can erase years of lived experience.",
"Amara needs legitimate enforcement, Iona needs safety beyond slogans, Marr needs admissible proof, Voss needs real gate capacity, and synthetic citizens disagree about what freedom demands.",
"Build final operations from **two 4-tick public clocks and one 6-tick infrastructure clock** based on case 49 results. The PC can lead a hearing defense, relay intervention, or gate operation; each consumes travel time and leaves other fronts with only named allied resources. All combatants retain two actions and one reaction.",
"A synthetic risks its own continuity to rescue a human who had legally hunted it. The act may change that human or may not; it does not require the player to grant anyone moral absolution.",
"End not with a magic 'soul verified' screen but with actual law, surviving repairs, private grief, new labor agreements, people who can leave, and memorial names. Write a district-by-district epilogue grounded in state."),
}

def main():
    cases=json.loads((ROOT/'07_CASES/case_index.json').read_text())
    expected={c['id'] for c in cases}
    assert expected==set(D),f'Missing case depths: {expected^set(D)}'
    changes=0
    for c in cases:
        cid=c['id']; matches=list((ROOT/'07_CASES/keeper').glob(f'CASE_{cid}_*.md'))
        assert len(matches)==1, cid
        p=matches[0]; body=p.read_text(encoding='utf-8')
        start='## v2 deep play layer — streets, choices and combat'
        if start in body: continue
        world, people, fight, soul, aftermath=D[cid]
        addition=f'''\n\n{start}\n\n### Why this can happen in Port Meridian\n{world}\n\n### People beyond the case headline\n{people}\n\n### Tactical escalation and objective clocks\n{fight}\n\n### A life glimpsed, not a lecture\n{soul}\n\n### Specific consequences to carry forward\n{aftermath}\n'''
        p.write_text(body.rstrip()+addition,encoding='utf-8');changes+=1
    print(f'Added v2 depth to {changes} dossiers; total authored={len(D)}')

if __name__=='__main__':main()
