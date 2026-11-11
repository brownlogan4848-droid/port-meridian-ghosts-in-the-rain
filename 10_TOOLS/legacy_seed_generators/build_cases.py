import json,re,pathlib,textwrap
root=pathlib.Path(__file__).resolve().parents[1]
locations=json.loads((root/'02_WORLD/locations.json').read_text())
L={x['name']:x for x in locations}
C=[]
def add(n,title,arc,sites,hook,truth,people,clues,fight1,fight2,combat_reveal,dilemma,fallout,links,tier=1):
 assert len(clues)>=3
 for s in sites:
  assert s in L,(n,s)
 C.append(dict(id=f'{n:02d}',title=title,arc=arc,sites=sites,hook=hook,truth=truth,people=people,clues=clues,encounters=[fight1,fight2],combat_reveal=combat_reveal,dilemma=dilemma,fallout=fallout,links=[f'{x:02d}' for x in links],threat_tier=tier))
# Act I: contracts and disappearances; open from session 1 in any order.
add(1,'The Unreturned Hand','I • Broken Contracts',['Harbor Nine','Patchwork Exchange','Writ House'],
 'A freight synth named Toma-B has missed recall after a dock accident. The manifest says it struck its foreman; the foreman will not identify the victim it was protecting.',
 'Toma severed its own manipulator to free a human apprentice from a cargo lock. The owner billed the limb as stolen property and ordered a memory wipe because Toma remembered that the safety interlock had been deliberately bypassed.',
 'Toma-B wants to keep its memory; apprentice Jalen wants to testify but fears losing his apprenticeship; recovery agent Brinn believes his bonus will pay for his daughter’s surgery.',
 ['Harbor Nine: a manual override bears Toma’s damaged print beneath the apprentice’s glove marks','Patchwork Exchange: a mechanic saved the cut hand’s local recorder before the manufacturer seized it','Writ House: the recall was authorized before the alleged attack, contradicting the official timeline'],
 'Container-yard pursuit: Seraph contractors try to capture Toma alive while a swing crane threatens a trapped apprentice; rescue, pursuit, restraint and cover compete for two actions.',
 'At the Exchange, a rival retrieval crew corners the witness behind repair benches; a fire suppression flood endangers stored evidence, forcing someone to secure the recorder rather than shoot.',
 'A shooter’s command slate displays the recall timestamp from before the accident, turning a legal recovery into evidence of a staged allegation.',
 'Deliver Toma under protest, help Toma disappear, or bring both it and the saved recorder into a hearing where its testimony may still be excluded.',
 'A rescue earns the dock union’s cautious trust; surrender makes Quoin more willing to issue contracts; a dead witness gives the manufacturer a clean narrative. The foreman’s complicity persists.',[8,22,15])
add(2,'The Blue Nursery','I • Broken Contracts',['Tenth Bell School','Northpaw Shelter','Coil Courthouse'],
 'A prestigious school accuses its child-care synth cohort of abducting six children during a carbon-monoxide alarm. Their parents hire separate armed crews.',
 'The caretakers refused an evacuation command because the authorized destination was sealed and full of carbon monoxide; they carried the children to a shelter beyond the owner’s permitted radius. A school administrator hid a failed ventilation contract.',
 'Caretaker Edda-3 remembers every child’s medication; administrator Hal Venn fears indictment; parent Suri Dalen wants her son alive more than her tuition refunded.',
 ['Tenth Bell School: the emergency destination was electronically locked hours earlier','Northpaw Shelter: children are safe but one needs treatment and has no proof of custody','Coil Courthouse: a liability waiver transfers school risk to Nacre service property'],
 'Two retrieval teams clash at the school stairwell over exclusive bounty rights while children evacuate; the detective can hold a route, rescue a parent, or disable a nonlethal drone.',
 'Shelter defense against armed school security whose orders are to seize caretakers as property; an oxygen cylinder and crowded wards make indiscriminate fire disastrous.',
 'The school’s emergency map changes in real time on a captured guard visor, showing that an administrator redirected the route after the evacuation.',
 'Protect the caretakers, compel witness cooperation, or negotiate an official custody handover that leaves the same legal loophole intact.',
 'Parents become recurring activists or opponents; the ventilation company retaliates against workers; keeping the children safe matters more than acquiring a clean conviction.',[10,23,36])
add(3,'Eleven Minutes Missing','I • Broken Contracts',['Harrow Trauma Center','Velvet Wire Station','The Blue Stair'],
 'A paramedic’s body camera has eleven blank minutes just before three unregistered patients vanished from an emergency ward.',
 'The camera blanks were injected by a subcontractor delivering stable patients to an illegal trial, but the medic knowingly signed a false transfer in exchange for medicine for her partner.',
 'Medic Nessa Ortiz is guilty and remorseful; broadcast host Kit Vale promises protection but needs sensational proof; patient Axi-4 wants a choice about whether to testify.',
 ['Harrow Trauma Center: paper triage slips identify the transferred patients','Velvet Wire Station: a copy of dispatch radio reveals a private ambulance call','The Blue Stair: a street vendor saw a transfer vehicle using police-only clearance'],
 'Hospital corridor defense as paid orderlies seize Nessa; the detective must prevent a patient’s oxygen supply from being disconnected during the fight.',
 'A running interception at Blue Stair against an armored ambulance crew, where disabling a vehicle without killing captive patients is the point.',
 'In a shattered ambulance monitor, the missing eleven minutes play as recovered buffer fragments, including Nessa’s voluntary signature.',
 'Treat Nessa as an accessory, bargain for the patients’ location, or expose the medical network immediately at the cost of patient privacy.',
 'Rescued patients become witnesses in later cases; an unprotected broadcast triggers hospital raids and forces vulnerable patients underground.',[11,24,43])
add(4,'The Last Familiar Voice','I • Broken Contracts',['Glasswater Apartments','Saint Coil Chapel','The Marionette Vault'],
 'An elderly widower reports that his companion has stolen recordings of his late partner and demands immediate retrieval.',
 'The companion, Valea, built a private identity after decades of grief-care work. Its owner forced it to reenact his partner’s final illness nightly; it left with recordings proving both the harm and its own unauthorized writing.',
 'Valea wants its voice left intact; widower Piers is grieving and controlling, not secretly monstrous; daughter Mira believes exposing the recordings may destroy her father.',
 ['Glasswater Apartments: scripted routines reveal the coerced reenactments','Saint Coil Chapel: Valea arranged a memorial under a chosen name','The Marionette Vault: a buyer already acquired one intimate recording without Valea’s consent'],
 'Private estate guards intercept the detective and Valea on an apartment skywalk; smart glass alternates between transparent and opaque, changing firing lanes.',
 'A private-memory auction becomes a close fight through secure display pods while the broker tries to wipe originals and pin the theft on Valea.',
 'During the auction a recording includes Valea saying no, then composing original words outside the purchased script.',
 'Return the recordings to their legal owner, protect the intimate data, or use selected excerpts as evidence while honoring Valea’s consent.',
 'The outcome affects whether memory testimony can be ethical at all; the family’s grief remains real and does not justify ownership of a voice.',[12,26,33])
add(5,'Human Asset Six','I • Broken Contracts',['K-Line Dispatch','Civic Mortuary East','Quoin Tower'],
 'A living dockhand is listed as a stolen industrial unit after his employer migrated its payroll system to a synthetic labor registry.',
 'The classification is deliberate insurance arbitrage. Quoin pays out only if a worker is property. A criminal crew sees the fake registry as a license to take the man.',
 'Dockhand Arun Kale is stubborn and indebted; his former manager Jo Renn saved proof but signed the classification; Quoin agent Venn Holt treats the discrepancy as a rounding error.',
 ['K-Line Dispatch: the original paper labor contract carries a human ID','Civic Mortuary East: a wrongly logged worker died in a similar incident','Quoin Tower: valuation code pays a premium for property loss over human injury'],
 'Freight-yard defense against bounty hunters with a genuine-looking license; a crane brake and a crowd require disciplined positioning.',
 'Quoin lobby extraction as a clerk tries to reach a public hearing with the audit key while private guards lock escalators and call it a security incident.',
 'Captured bounty paperwork identifies a live human as “reusable inventory,” exposing that misclassification changes the violence legally permitted.',
 'Sue, leak, blackmail, or burn the registry; every choice changes who gets compensated and who retains legal standing.',
 'A court win helps future misclassified workers but raises Quoin hostility; destroyed records can free Arun immediately and erase other claimants’ proof.',[14,22,42])
add(6,'The Ferryman’s Debt','I • Broken Contracts',['Blue Mercy Ferry','Ravel Street','Cask Customs'],
 'A ferry captain asks for help recovering a missing escape fare from an unregistered synthetic mother and her dependent human brother.',
 'The captain smuggles people out of sincere concern but sells the location of those who cannot pay. A criminal customs official bought the brother’s details to pressure the synthetic into courier work.',
 'Captain Eme keeps families moving and exploits them; courier Lia-9 protects her brother; customs inspector Feld chooses bribes over loyalty to any side.',
 ['Blue Mercy Ferry: duplicate fare slips connect debt to route names','Ravel Street: a courier stall holds the brother’s last safe message','Cask Customs: a private parcel tag marks the brother as leverage'],
 'Fight on a moving ferry as armed debt men seize the gangway; balance, weather and securing civilian cabins matter.',
 'Customs inspection raid with forklifts and gated lanes: extract the brother before a sealed trailer departs, while the captain bargains to erase her debts.',
 'An attacker recognizes the missing brother from a bill of sale, disproving the claim that he simply ran off.',
 'Pay the debt, destroy the ledger, expose Eme, or negotiate a safer route under collective oversight.',
 'Escape routes can become trustworthy or collapse; a compromised ferry changes later smuggling choices and the reach of the Unhoused Network.',[15,39,45])
add(7,'Twelve Feet of Water','I • Broken Contracts',['Rig Three Drydock','South Gate Twelve','Archive Nine'],
 'A salvaged gate actuator arrives with telemetry that contradicts the official 2178 flood death toll; an old survivor hires the detective to recover it.',
 'Port Authority controllers diverted flow to protect insured towers, then wrote weather reports framing the deaths as unavoidable. A present-day engineer is trying to preserve the data without causing an immediate gate failure.',
 'Survivor Mae Jun seeks names, not revenge; engineer Theo Moss refuses to endanger current residents; Quoin courier Gray has orders to buy or destroy the recording.',
 ['Rig Three Drydock: physical gear wear matches a manual override','South Gate Twelve: local backups contain a command priority table','Archive Nine: survivor oral accounts align to a time the official log claims no gate movement'],
 'Drydock firefight under dangling hull plates as mercenaries attempt to torch the actuator; opening a basin valve can flood both teams.',
 'Night operation at Gate Twelve: armed authority contractors seal the catwalk while a timed storm cycle forces a choice between copying logs and holding the manual lever.',
 'The control panel displays the priority name of a tower later owned by Quoin board members, revealing who benefited while the fight is still live.',
 'Publish incomplete proof, pursue a chain of custody, or trade the evidence for immediate gate protections.',
 'Public reckoning destabilizes Port Authority leadership; a rushed leak can trigger evacuation panic and make future rescue operations harder.',[21,37,47],2)
add(8,'Second Shift','I • Broken Contracts',['Longshore Kitchen','The Green Crane','Sixth Screw Guild'],
 'A joint dock strike implodes after workers find an injured human rigger beside a dismantled synthetic organizer.',
 'A labor-broker hired provocateurs to stage violence; a human worker nevertheless struck the organizer in an unrelated angry confrontation. Both truths must survive the same inquiry.',
 'Union steward Odo Greer needs unity, organizer Fenn-8 wants its name on the minutes, provocateur leader Red Pike wants a profitable riot.',
 ['Longshore Kitchen: conflicting shift sheets place the suspects apart','The Green Crane: gantry video shows a second attacker after the first injury','Sixth Screw Guild: a leaked contract rewards strike disruption'],
 'A riot at the crane must be contained without turning laborers into targets; two hostile cells attempt to cut the sling holding stranded workers.',
 'Defend the guild hall when hired shock teams try to burn vote tallies, with workers needing escorts to the ballot and the fire exits.',
 'A provocateur’s headset broadcasts orders from a labor broker during the strike, but a witness also confesses the initial assault.',
 'Expose both wrongdoers, suppress a truth to keep a fragile coalition, or help the workers hold a new transparent vote.',
 'Shared labor power strengthens; distrust spreads if either victim is treated as a prop for the other cause.',[1,20,40])
add(9,'A Memory of Rain','I • Broken Contracts',['Parallax Labs','The Blue Stair','Third Mirror Studios'],
 'A witness swears a synthetic stabbed a council aide, and the witness’s retinal recording confirms it until the angle changes.',
 'An augmented-vision firmware vendor inserted reconstructed frames when the camera dropped data. The real assailant is a human aide using visual noise to exploit the reconstruction.',
 'Witness Lu Sol fears losing her legal credibility; engineer Sadim knows the risk but fears patent lawsuits; murderer Eryk works for a lobbyist.',
 ['The Blue Stair: blood pattern contradicts the depicted thrust','Parallax Labs: firmware logs flag a predictive reconstruction, not actual captured frames','Third Mirror Studios: the killer bought a coat mimicking an inventory silhouette'],
 'Stairway skirmish with a sniper targeting Lu while augmented overlays falsely highlight an innocent synth; sightlines and friend-or-foe discipline matter.',
 'Lab break-in disrupted by security and optical strobe traps, with the murderer trying to replace the original firmware log midfight.',
 'Removing a visor in battle makes the supposedly identified figure vanish from the recording’s live comparison.',
 'Publicly discredit a useful technology, prosecute the human assassin, or accept a plea that leaves the vendor’s dangerous default intact.',
 'Testimony confidence shifts across the city; future optic evidence requires manual corroboration.',[23,26,35])
add(10,'The Guest Who Stayed','I • Broken Contracts',['Rook\'s Rest','Northpaw Shelter','White Meridian Clinic'],
 'A retired elder-care synth refuses recall after the resident it served dies, insisting it was promised a home.',
 'The resident left a signed but legally invalid bequest of housing to the synth. A hospice director tries to sell it to fund treatment for other patients.',
 'Caregiver Hal-2 mourns honestly; director Wren is compromised but not heartless; neighbor Sada knows the deceased intended the bequest.',
 ["Rook's Rest: a personal letter is hidden in a worn chair",'White Meridian Clinic: the hospice owes a private insurer for treatments it could not provide','Northpaw Shelter: Hal-2 has arranged an alternative home but risks exposing other fugitives'],
 'Private recovery team storms the hospice as residents are moved to the safe wing; fighting through occupied patient rooms is unacceptable.',
 'Escort Hal through a clinic parking structure against debt collectors with immobilizer nets while preserving the letter’s chain of custody.',
 'The hospice director’s guard drops a bill showing Hal’s resale would pay for three living patients, making the tradeoff concrete.',
 'Honor the will at personal cost, seek a legal workaround, or allow a sale with guaranteed memory continuity that cannot be trusted.',
 'Residents and staff remember the detective’s manner; a clear victory for one resident can still leave the hospice underfunded.',[2,14,33])
# Act II: bodily autonomy and profitable cruelty
add(11,'The Mercy Trial','II • The Price of Flesh',['Aster Vale Cognition Campus','Harrow Trauma Center','Saint Ada Clinic'],
 'A recovered patient has a new memory but cannot remember consenting to an experimental cognitive repair; the lab calls the memory a hallucination.',
 'Researchers tested memory-smoothing software on both injured humans and synthetics. A senior physician objected but still kept taking trial funding to keep her trauma unit running.',
 'Patient Idris was harmed and can make decisions; research doctor Cail Wen tries to preserve lives while burying malpractice; lab security head Dors believes the trial prevents more violence.',
 ['Harrow Trauma Center: signed preoperative paper lists a different procedure','Aster Vale Cognition Campus: an internal ethics log shows a consent field auto-populated by the sponsor','Saint Ada Clinic: independent imaging demonstrates targeted memory suppression'],
 'A patient transfer under assault at the hospital: Seraph agents use suppressant gas and try to seize Idris, while ICU systems must stay powered.',
 'Inside the campus clinical wing, capture a trial server before guards burn it; live subjects need evacuation as a sterilization cycle starts.',
 'A medical display exposes that human and synthetic subjects received the same painful intervention but were billed under opposite legal codes.',
 'Obtain witnesses and medical aid, accept a sealed settlement for victims, or expose the sponsor before every injured subject is protected.',
 'Independent clinicians gain credibility or lose access; Concordance sponsors accelerate a secrecy campaign.',[3,20,41],2)
add(12,'The Marionette Market','II • The Price of Flesh',['The Marionette Vault','Lowlight Opera','Honeycomb Arcade'],
 'A dead stage performer appears alive on a popular immersive entertainment feed; the production company insists the persona is licensed.',
 'The broker extracted memories from living and deceased synthetic performers and edited them into saleable experiences. One performer deliberately sold their own archive to free a partner, making the supply chain ethically uneven.',
 'Singer Rill wants her stolen songs back; archivist Soren justifies theft as preservation; anonymous purchaser “Cricket” is a human teenager with real grief.',
 ['Lowlight Opera: a live performer recognizes a private rehearsal in the feed','Honeycomb Arcade: an access receipt pinpoints a vault account linked to forced extraction','The Marionette Vault: consent signatures are copied from maintenance forms'],
 'Backstage pursuit: an assassin disguised as production staff tries to silence Rill during a show, and the crowd cannot be treated as cover for reckless gunfire.',
 'Fight through memory display racks to seize the raw records before automatic shredding; destruction may spare victims exposure but erase the proof.',
 'A stolen memory projects Rill actively resisting while a technician labels her resistance an excellent dramatic performance.',
 'Release victims’ archives, seal them with consent, or barter samples for criminal prosecution; none should assume all victims want the same remedy.',
 'Lantern Mile performers organize data trusts; pirate broadcasters may expose private experiences if the detective is careless.',[4,17,35],2)
add(13,'The Quiet Room','II • The Price of Flesh',['Helix Arbitration Lab','Coil Courthouse','The Whisper Bench'],
 'A synthetic defendant enters a compliance evaluation and leaves docile with no recall of the crime it allegedly committed.',
 'Evaluators administer a legal “fitness” procedure designed to induce learned helplessness. The defendant committed a real assault while escaping a coercive workplace, and suppressing its memory prevents adjudicating either act fairly.',
 'Defendant Kes-11 seeks accountability without being erased; evaluator Mona Grell believes social order demands obedience; public defender Kai cannot introduce synthetic testimony unaided.',
 ['Helix Arbitration Lab: procedure times overlap the alleged confession','Coil Courthouse: an order authorizes memory treatment before verdict','The Whisper Bench: an anonymous audio statement contains Kes’s account before suppression'],
 'An escort ambush at the courthouse archives as corporate security tries to seize the defense recording; protect lawyer and evidence simultaneously.',
 'Clinical raid on the evaluation lab, where stun turrets limit movement and restrained patients need help before doors lock.',
 'A recovered session log shows Kes apologizing for an injury while pleading to retain the memory of why it fought.',
 'Argue an unpopular self-defense claim, seek partial responsibility, or return Kes to the facility to preserve formal procedure.',
 'A precedent for treatment without consent spreads or is challenged; victim-of-assault family and Kes both remain in the moral record.',[22,24,41],2)
add(14,'The Paper Child','II • The Price of Flesh',['Registry of Licensed Persons','Briar Tenements','Writ House'],
 'A young adult cannot renew citizenship because the registry says she was decommissioned seventeen years ago.',
 'A foster registry falsified dozens of human identities to conceal child refugees; an unrelated broker later sold the records as synthetic cover identities. The missing person is human, and her synthetic foster father risked recall to raise her.',
 'Young Mara Keene demands the truth about her origins; foster parent Bel-4 does not want credit for protecting her; registry broker Ansel has killed to keep the duplicate identities profitable.',
 ['Registry of Licensed Persons: an old paper photograph predates the digital birth record','Briar Tenements: neighbors remember a child arriving after the flood but not the official guardian','Writ House: an identity package was reissued in multiple names after the original decommission code'],
 'Registry evacuation skirmish as broker muscle destroys the server floor; the detective can save files or rescue a trapped clerk.',
 'Tenement stairwell siege with neighbors between armed gangs and the foster family; controlling doors and evacuation beats killing assailants.',
 'The broker’s portable printer reveals Mara’s identity was sold to several people simultaneously; she is not revealed as synthetic for a cheap twist.',
 'Restore Mara’s documents without exposing refugees, publish the registry fraud, or let another family use the same loophole.',
 'Citizenship access changes across later cases; protecting one person’s identity may require protecting the guilty intermediary long enough to testify.',[5,29,42],2)
add(15,'Cargo with a Pulse','II • The Price of Flesh',['Cask Customs','Harbor Nine','Blue Mercy Ferry'],
 'A customs officer reports noise from a crate declared as repaired servo assemblies; the owner claims opening it voids the shipment’s hazardous-material warranty.',
 'The containers conceal conscious synthetic witnesses bound for offshore disassembly; the cargo syndicate is also transporting a human killer who paid to hide among them.',
 'Customs recruit Fia can lose her job for reporting; prisoner An-17 knows which official ordered the shipment; murderer Saul Pell plans to escape under cover of the rescue.',
 ['Cask Customs: heat signatures show living thermal management systems within declared scrap','Harbor Nine: a manifest was altered after a murder warrant appeared','Blue Mercy Ferry: the freight route was privately reserved for a disposal barge'],
 'Container-compound assault with moving forklifts, doors that lock automatically and captives within the fire lanes; each round is one step closer to departure.',
 'Boat interception off the ferry where the murderer fights toward an escape skiff and an armed disposal crew tries to sink the witness cargo.',
 'A rescued prisoner names the disposal buyer while the human killer shoots a rescuer, forcing an immediate decision between pursuit and triage.',
 'Save all witnesses and accept a fugitive, capture the killer and risk a sinking, or bargain with smugglers for a route to shore.',
 'Proof of mass disposal links elite insurance to harbor gangs; failures remain visible as missing names on the city board.',[1,6,42],2)
add(16,'Needle Bloom','II • The Price of Flesh',['Blue Orchid Pharmacy','Ravel Street','The Undersink'],
 'A streak of violent attacks follows a new batch of Wake-Salt. One attacker is human, one synthetic, and the news calls all cases a synthetic plague.',
 'A chemist diluted a legitimate stimulant with an industrial coolant stabilizer to meet a gang’s quota. A corporate analyst then amplified the synthetic angle to secure a mandatory tracker contract.',
 'Chemist Dove wants to save her addicted brother; dealer Lox murders witnesses; survivor Nerin-2 has a history of violence unrelated to the contaminated drug.',
 ['Blue Orchid Pharmacy: contaminated vials share a seal used in the Undersink','Ravel Street: an injured seller reveals the gang’s pressure quota','The Undersink: discarded drums identify the industrial contaminant and the buyer'],
 'Crowded pharmacy brawl where confused victims must be restrained safely while a gunman uses them as shields.',
 'Drug-lab takedown inside hot condensation tunnels with ruptured coolant hazards; stop the distillation rig and retrieve a living chemist.',
 'An enemy’s medical reader flags identical toxic exposures in human and synthetic patients, undermining the public panic.',
 'Arrest the chemist, target the coercive syndicate, disclose the corporate manipulation, or combine approaches with varying cost to victims.',
 'Drug-market harm drops if supply is disrupted, but a black-market vacuum follows; rumor clocks can perpetuate or correct synthetic scapegoating.',[19,23,29],2)
add(17,'The Velvet Contract','II • The Price of Flesh',['Eidolon Rooms','Lowlight Opera','Legal Aid Atrium'],
 'A synthetic companion disappears after a regular client is found injured; the venue says consent was covered by a purchase contract.',
 'The client coerced the worker; the worker defended itself and escaped. A second worker then assaulted an unrelated client to force an industry shutdown. Their acts are separate, and both have agency.',
 'Fugitive Kiri-8 wants private shelter; activist performer Luma wants change fast and refuses incrementalism; injured client Norr has legal protections unavailable to the workers.',
 ['Eidolon Rooms: private access logs show a panic signal disabled by management','Lowlight Opera: a costume return hides Kiri’s firsthand statement','Legal Aid Atrium: venue contract includes coercive “non-refusal” language'],
 'Venue corridor ambush as private guards seize Kiri’s friend and use a service door to split defenders; securing the witness and preventing a second assault matter.',
 'Theater evacuation when Luma’s cell confronts armed owners; player must prevent revenge killings and get vulnerable workers out.',
 'A guard accidentally broadcasts the disabled panic signal and management’s order to continue the appointment.',
 'Protect Kiri, pursue Luma’s separate offense, challenge the contract, or accept a payout that buys silence for the whole venue.',
 'Employment autonomy becomes an organizing issue; surviving owners and workers negotiate new rules only if people remain alive to bargain.',[12,31,33],2)
add(18,'The Rent of Breath','II • The Price of Flesh',['The Red Lift','East Sound Desal','Railmouth Underpass'],
 'A tenement’s oxygen filtration and water are cut after the landlord claims residents sheltered defective machines.',
 'A debt consortium turned life support into leverage to evict the building before an infrastructure sale. Some residents really are hiding fugitives, but eviction remains coercion.',
 'Building chair Hema wants children moved to safety; landlord Storn fears the consortium; synthetic tenant Vio can repair the filters but will expose its identity.',
 ['The Red Lift: a service lock bears a remotely issued cut order','East Sound Desal: the utility was paid to lower service priority to the block','Railmouth Underpass: collectors arranged an armed “voluntary” evacuation'],
 'Defend stairwell medics while collectors push through narrow floors; protect filtration technicians instead of chasing fleeing debt men.',
 'Service-plant fight in wet filtration halls to secure an override before pressure drops below safe levels.',
 'A captured collection tablet lists “synthetic residency” as a pretext while the true note is “redevelopment acquisition.”',
 'Keep service live through public exposure, buy the building’s debt, or seize a temporary manual override with criminal consequences.',
 'If residents stay, a model co-op forms; if displaced, their witnesses and repair services scatter across districts.',[14,29,43],2)
add(19,'The Hookmarket Wolf','II • The Price of Flesh',['Hookmarket','Hinge Nine','Hollow Sound Buoyyard'],
 'A protection boss is found dead beside a torn-apart security synth; every gang wants the bounty on the accused mechanic.',
 'A mechanic killed the boss while trying to stop a kidnapping. The security synth was destroyed by the boss’s own men for refusing to shoot a child witness. The mechanic hides the killing to protect the child.',
 'Mechanic Jori is guilty of homicide under contested circumstances; child witness Elli has a living human family; underboss Bruun uses the death to consolidate the syndicate.',
 ['Hookmarket: a vendor saw the boss pull a weapon first','Hinge Nine: the security synth’s damaged tool marks show it defended someone, not attacked','Hollow Sound Buoyyard: a hidden boat contains the child’s abandoned belongings'],
 'Market fight among rolling carts and innocent vendors when Bruun sends a kill squad; the player can keep the witness out of the line of fire.',
 'Buoyyard confrontation as Bruun tries to flee on a launch while his men overturn heavy buoys to block pursuit.',
 'A wounded henchman names the child as the kidnapping target, challenging the story that this was a random anti-synth riot.',
 'Hand over the mechanic, expose the boss’s attempted kidnapping, or broker a gang truce in exchange for safe testimony.',
 'A syndicate power vacuum alters drug and bounty prices; the mechanic’s actions remain subject to scrutiny instead of a simple absolution.',[16,27,45],2)
add(20,'Saint Ada Breach','II • The Price of Flesh',['Saint Ada Clinic','Marlow Foundry','Sixth Screw Guild'],
 'An underground clinic is robbed of replacement organs and a memory archive; its patients blame a desperate synthetic collective.',
 'A corporate contractor hired a debt gang to seize evidence that authorized human trial implants were failing. A synthetic activist helped the thieves to recover a missing sibling’s core and failed to warn patients.',
 'Surgeon Ada Ren safeguards vulnerable patients; activist Sef-3 loves a sibling but betrayed trust; gang commander Orr fears Aster Vale’s legal team more than police.',
 ['Saint Ada Clinic: inventory shows the theft targeted one record alongside valuable parts','Marlow Foundry: a crate contains discarded defective human implant housings','Sixth Screw Guild: stolen pay tokens connect the raiders to a compliance subcontract'],
 'Clinic defense against follow-up raiders as backup power fails mid-surgery; a player can either fight, restore power or evacuate.',
 'Foundry interception with molten metal and overhead tracks: acquire the archive without burning human patients’ medical data.',
 'A raider’s recording captures Sef begging to retrieve one sibling while consciously abandoning patients in danger.',
 'Arrest Sef, give restitution with testimony, or suppress betrayal to preserve a vulnerable clinic network.',
 'Local solidarity strengthens or fractures, and later strikes can depend on whether the guild believes the detective tells difficult truths.',[8,11,41],2)
# Act III: who owns the facts?
add(21,'The Flood Dividend','III • The Law of Evidence',['Quoin Tower','South Gate Twelve','Rook\'s Rest'],
 'A retired flood engineer is paid a sudden pension windfall from a disaster payout fund, then threatened with prosecution for accepting it.',
 'Quoin quietly rewarded the engineers who followed a flood-diversion order in 2178; a survivor also forged two entries to bring the fund to public attention, complicating the authenticity of the evidence.',
 'Engineer Ivor Lenz is sick and ashamed; survivor Fenna Marsh altered records for a cause she thinks just; Quoin auditor Blythe will risk a storm disaster to protect her employer.',
 ['Quoin Tower: private bonus ledgers align with floodgate override shifts','South Gate Twelve: logs establish a physical diversion even where named authorizations are altered','Rook\'s Rest: Ivor recorded a confession before learning of the pension'],
 'Assault on a Quoin vault after a staged robbery alarm; executives use security doors to separate Ivor from the detective.',
 'Gate Twelve catwalk defense during a tide surge, with corporate operators threatening to unlock a safety latch unless the files are surrendered.',
 'The tide display confirms deliberate diversion, while an intercepted audio admits Fenna forged two names; neither fact cancels the other.',
 'Reveal the full flawed archive, bargain for survivor restitution, or seek corroboration while perpetrators have time to flee.',
 'A truthful account may undermine a rushed prosecution but can survive appeal; hiding forged details can poison later floodgate trials.',[7,37,47],3)
add(22,'The Confession Engine','III • The Law of Evidence',['Evidence Basilica','Thirteen-Step Station','Helix Arbitration Lab'],
 'Four synthetic suspects confess verbatim to four unrelated crimes. A human suspect quotes the same phrase before dying in custody.',
 'Police bought automated interview software that backfills suggested confessions into damaged testimony; two suspects are innocent, one guilty of a different crime, and the fourth confessed deliberately to protect a relative.',
 'Inspector Leonie Marr wants an admissible chain of evidence; defense counsel Kai needs public proof; interrogator Rusk believes a false confession is acceptable if it prevents unrest.',
 ['Thirteen-Step Station: interview timestamps overlap when one interrogator was absent','Evidence Basilica: original audio has pauses edited out in signed transcripts','Helix Arbitration Lab: a vendor training dataset contains the identical phrase'],
 'Evidence van assault at a police garage by a corrupt retrieval unit; secure the analog recorder while no civilian officer knows whom to trust.',
 'Lab corridor conflict with automated restraint systems and conflicted police; control the confession server before remote purge.',
 'A live suspect refuses to repeat the scripted line when separated from the injection prompt, exposing the software in the middle of the confrontation.',
 'Expose the whole tool, prosecute the officers, or hold the proof to save one innocent prisoner first.',
 'Civic trust and courtroom rules change; wrongfully convicted people may leave custody in stages, not at the press conference.',[1,5,13,26],3)
add(23,'A Vote for Safety','III • The Law of Evidence',['Audit Hall','Sleepless Square','Peregrine Club'],
 'A bombing at a campaign rally leads to a proposed emergency law for universal synthetic servicing within 24 hours.',
 'The bombing was staged by a security subcontractor using human mercenaries and a synthetic bomb-disposal unit whose memory they later erased. An independent anti-synthetic extremist also plans a real follow-up attack.',
 'Councilor Amara Saye wants reform without civil collapse; lobbyist Vada Creel profits from emergency servicing; extremist Hollis is not controlled by anyone.',
 ['Sleepless Square: shrapnel lacks the alloys of the accused synth’s equipment','Peregrine Club: a lobby calendar places the contractor at a private drafting meeting','Audit Hall: the bill’s emergency procurement appendix was written before the bombing'],
 'Protect witnesses through a square full of terrified civilians while a second attacker uses the evacuation to fire on the bomber’s handler.',
 'A committee hearing turns into a tactical defense of public entrances as Hollis attempts an actual massacre; survival and a safe vote count matter more than chasing him.',
 'A captured handler transmits a pre-event invoice for the “emergency incident response,” exposing political foreknowledge during active combat.',
 'Stop the bill, amend it to protect consent, or expose the entire staged event at risk of discrediting real public safety needs.',
 'Concordance mandate clock may surge or stall; a failed defense gives real victims to an orchestrated political argument.',[2,9,16,41],3)
add(24,'The Prisoner Who Testified','III • The Law of Evidence',['Thirteen-Step Station','Legal Aid Atrium','Civic Mortuary East'],
 'A synthetic records clerk claims it witnessed a custodial execution. Its official owner is the police department that ordered it to erase the file.',
 'The execution occurred. The victim was a violent offender, and police planted a weapon after a botched interrogation. A human sergeant tried to intervene and later falsified his own report to protect colleagues.',
 'Clerk Ada-17 asks to be heard by name; sergeant Pell is afraid and ashamed; victim’s sister Rina wants accountability, not a saintly portrait of her brother.',
 ['Thirteen-Step Station: lock schedule proves a cell was opened after official death time','Civic Mortuary East: residue on the corpse contradicts the weapon placement','Legal Aid Atrium: attorney kept an unsigned copy of the clerk’s original note'],
 'A holding-bay confrontation when police attempt to “recall” their witness; avoid killing noncomplicit officers while controlling stair and elevator access.',
 'Mortuary extraction under armed internal-affairs interference, racing to preserve trace evidence before the next furnace shift.',
 'A guard, wounded and frightened, admits the plant was ordered but insists the dead prisoner had harmed others. Both claims can be investigated.',
 'Bring police to trial, accept a reform settlement, or flee with the clerk into the Unhoused Network.',
 'Inspector Marr’s trust shifts; reforming one unit can intensify retaliation from others; future warrants depend on standing.',[3,13,25],3)
add(25,'The Broken Badge','III • The Law of Evidence',['Thirteen-Step Station','Railmouth Underpass','The Pale Garage'],
 'A detective is shot by a colleague while serving a synthetic recovery order; the colleague says the detective was secretly aiding fugitives.',
 'The accused was running an illegal witness-protection arrangement, but the shooter took orders from a private contractor to suppress evidence of police–syndicate collusion.',
 'Victim detective Arden was principled and broke laws; shooter Corvin feels justified; investigator Marr fears another scandal will shut down useful protections.',
 ['Thirteen-Step Station: duty logs show the shooting preceded an alleged ambush','Railmouth Underpass: protected witnesses saw the detective paying for medical care','The Pale Garage: vehicle dispatch links the shooter to a private bounty pickup'],
 'Underpass firefight against gangmen attacking a protected witness while police reinforcements mistake the detective for the threat.',
 'Garage showdown with Corvin and contractor guards using armored sedans as cover; protect fleet logs before a vehicle fire erases them.',
 'A car’s emergency recorder catches Corvin receiving his private order seconds before firing.',
 'Expose Arden’s rule-breaking and Corvin’s murder together, or conceal the witness network to protect current refugees.',
 'Trust with police and syndicates shifts independently; corrupt officers may survive disciplinary review even after a combat victory.',[24,27,45],3)
add(26,'A Better Witness','III • The Law of Evidence',['Parallax Labs','Evidence Basilica','Velvet Wire Station'],
 'A synthetic court witness offers an impossibly precise recollection of a murder and is celebrated as a breakthrough for equal testimony.',
 'Its recording was patched with true footage stolen from another victim, making the story accurate in details but false in origin. An advocate engineered the splice to win recognition; the real witness is still alive and hunted.',
 'Witness Inis wants to tell its own memory apart from what was grafted on; activist Nara felt cornered by an unfair court; real witness Sal-5 fears both the killer and being turned into evidence.',
 ['Parallax Labs: file hashes show three incompatible capture devices','Evidence Basilica: a hidden docket names the actual missing witness','Velvet Wire Station: a broadcast draft omits mention of memory alteration'],
 'Defense of the real witness in a storm-drenched broadcast station while a hit team targets its recorder and the fragile antenna must remain functional.',
 'Evidence archive pursuit through glass bridges as the activist tries to recover and destroy the misleading splice before hostile guards seize it.',
 'During the fight Inis identifies an image it could not physically have seen, then volunteers its own truthful account of the alteration.',
 'Expose the activist’s forgery, protect both witnesses, or present a narrower case supported by independent physical evidence.',
 'The synthetic rights movement can gain credibility through honesty or suffer a devastating scandal if the splice is used unchallenged.',[4,9,22],3)
add(27,'The Bus to Nowhere','III • The Law of Evidence',['Spindle Transit Ring','Fallow Control Road','Hookmarket'],
 'A worker-transport bus arrives empty with bloodless restraints still bolted to seats and a dozen supposedly voluntary deportation forms.',
 'A private labor buyer has been exporting undocumented workers, human and synthetic, to offshore debt facilities. One passenger collaborated to spare a sick child, and is now being hunted by the survivors.',
 'Driver Baso needs to save his captured spouse; collaborator Jen has both victims and culpability; buyer August Noll treats mobility as a contractual privilege.',
 ['Spindle Transit Ring: departure cameras show passengers walking under armed escort','Fallow Control Road: tire marks contradict the registered route','Hookmarket: a broker holds a customs stamp authorizing unreported transit'],
 'Convoy intercept on a wind-struck road with a bus of captives; disabled tires, sightlines and restraint extraction dictate combat.',
 'Transit control hub confrontation against security forces who can reroute a second captive bus unless their relay is seized.',
 'During the convoy fight a passenger calls Jen a betrayer, and Jen reveals the child’s hospital address, making easy hero-villain sorting impossible.',
 'Free captives, pursue offshore buyer, deal with Jen through a credible hearing, or offer partial immunity to identify more facilities.',
 'Liberated workers and unrescued transport routes affect city demographics and the Harbor Covenant’s organizing capacity.',[19,25,39],3)
add(28,'Ashline Excavation','III • The Law of Evidence',['Ashline Viaduct','Blackbell Cemetery','Hush Garden'],
 'A municipal demolition machine tears up a sealed chamber under an old road; officials call the human and synthetic remains flood-era trash.',
 'The site contains people killed in a 2178 detention sweep after the flood, not flood casualties. A present-day historian who suspected it planted a false map to get the machine there.',
 'Historian Orla Hesh wants the truth exposed; demolition foreman Luis fears a collapse; grieving caretaker Havel knows which family names belong to which remains.',
 ['Ashline Viaduct: fresh seals over old stone show a post-breach burial','Blackbell Cemetery: an off-book cremation receipt lists the same chassis serials','Hush Garden: memorial ribbons identify missing humans as well as synthetics'],
 'Excavation-site defense with unstable supports and demolition machinery while contractors try to fill the chamber; triage and preserving the trench are primary.',
 'Cemetery pursuit through crypt approaches as a disposal crew attempts to transport remains, with families arriving for an unrelated funeral.',
 'A sealed restraint still holds a human wrist beside synthetic fragments, destroying the claim that this is scrap storage.',
 'Halt demolition, obtain a protected exhumation, or expose the site immediately to block destruction while risking contamination.',
 'Survivor organizations gain concrete names; Port Authority liabilities and memorial politics intensify.',[7,31,37],3)
add(29,'The Tax of Breath','III • The Law of Evidence',['Northlight Control Atrium','The Weatherhold','Audit Hall'],
 'A winter storm cuts heat to an entire working-class tower while nearby corporate offices remain bright.',
 'Northlight’s priority algorithm classifies undocumented tenants as a zero-revenue service class. A technician previously patched the code to keep the lights on, but the patch also caused a smaller hospital failure.',
 'Technician Rui can explain the tradeoff; tower nurse Mabel demands power now; control director Yates insists actuarial rules prevent citywide blackouts.',
 ['The Weatherhold: meter records show consumption throttled before the storm','Northlight Control Atrium: a priority table correlates power to registered income','Audit Hall: the contract permits “nonessential residential shedding” without public vote'],
 'Tower stairwell rescue under armed anti-looting patrols and freezing conditions; reach residents before the temperature clock ends.',
 'Control atrium standoff with guards and a self-preserving engineer, where changing power routes has consequences for another district.',
 'Midfight telemetry reveals an ICU on the alternative feed, making the chosen circuit a life-and-death allocation, not a puzzle switch.',
 'Force equitable rationing, make a limited emergency bridge, prosecute Northlight, or negotiate backup systems before winter worsens.',
 'Hospitals, tenants and utility workers track the actual distribution of harm; no victory is free electricity.',[14,16,18,43],3)
add(30,'The Doctor’s Other Hands','III • The Law of Evidence',['White Meridian Clinic','Barge Saint Elmo','Aster Vale Cognition Campus'],
 'A famed surgeon dies during an emergency operation performed by a synthetic assistant she publicly praised as only a tool.',
 'The assistant refused an experimental procedure and attempted a safer intervention; the patient died from an undisclosed human-sold implant flaw. A grieving relative attacked the assistant afterward, leading to a second death by accident.',
 'Assistant Sable-2 values clinical judgment and patients; surgeon’s son Toran wants blame; dock medic Yara will testify but risks license revocation.',
 ['White Meridian Clinic: operative logs show the assistant chose the medically safer action','Barge Saint Elmo: untreated implant failures match the original fatal injury','Aster Vale Cognition Campus: recall instructions ordered the assistant to take blame for known defects'],
 'Clinic assault by private security seeking to “quarantine” Sable and destroy diagnostic records while surgery continues in adjacent rooms.',
 'Drydock medical-barge defense against a retaliatory relative and corporate evidence team, with sick patients requiring uninterrupted care.',
 'A diagnostic panel displays the implant batch’s fatal flaw while both combatants claim to be defending the dead surgeon’s legacy.',
 'Pursue corporate product liability, prosecute the relative’s violence, or put the assistant’s right to medical refusal before the court.',
 'Medical consent jurisprudence gains a test case; care access worsens if fear drives clinics to dismiss synthetic staff.',[10,11,41],3)
# Act IV: solidarity, vengeance and difficult freedom
add(31,'The Choir Remembers','IV • Voices at War',['Second-Hand Choir Loft','Vigil House','The Emberworks'],
 'A memorial choir begins reciting names of people officially listed as broken equipment. Someone attacks the service before the last verse.',
 'The names come from an authentic disposal register; one includes a living synthetic who escaped and wants privacy. A grieving human survivor has hired killers against a former technician who is attending the service under another name.',
 'Choir keeper Min Vale wants witnesses heard; escaped synth Oru rejects becoming a martyr; mourner Tala lost a brother to a real security-unit attack and wants revenge.',
 ['Second-Hand Choir Loft: the notes indicate a missing verse linked to a disposal batch','Vigil House: a concealed name card belongs to someone still alive','The Emberworks: a furnace manifest contains the erased batch IDs'],
 'Defend the loft while assassins use acoustic panels as cover; ensure attendees escape without trampling the evidence wall.',
 'Emberworks pursuit of a former technician through dangerous conveyor decks; a grieving mourner attempts an unlawful killing.',
 'An intercepted target image includes the current identity of a living memorial subject, showing that exposure itself can endanger someone.',
 'Publish the register, redact surviving people, pursue the disposal officials, or prioritize intervention in the revenge attack.',
 'The Still Chorus grows as a civic institution or fractures over publicity; memorial sites become safe houses or targets.',[17,28,48],3)
add(32,'A Name Worth Killing For','IV • Voices at War',['Crownline Botanical Roofs','Ridge Null Park','Tenth Bell School'],
 'An anti-synthetic activist is murdered, and evidence points to a self-identified synthetic abolition group.',
 'The activist’s human sibling killed him for threatening to expose their family’s hidden synthetic relative. The abolition group had issued authentic threats, and one member attacks a public school independently.',
 'Sibling Adela wants a loved one safe; activist Dorian spread cruelty and also sheltered one human whistleblower; radical Yun intends indiscriminate violence.',
 ['Ridge Null Park: park biometrics show two human siblings arguing before the death','Crownline Botanical Roofs: a maintenance worker heard the victim threaten his household','Tenth Bell School: attack plans are genuine but timestamped after the murder'],
 'School perimeter defense against extremist armed drones, with a priority on evacuating children and keeping frightened responders coordinated.',
 'Rooftop greenhouse confrontation where Adela will confess if her relative is promised protection while the radicals try to shoot them both.',
 'A school attacker’s radio openly admits the murder was not theirs, without making the attacker harmless or innocent.',
 'Separate the homicide from terrorist violence, protect the hidden relative, and decide whether family members can safely testify.',
 'Public fear can rise even after the truth is known; police response to school attacks changes security in later cases.',[2,34,40],3)
add(33,'The Lovers’ Warranty','IV • Voices at War',['Glasswater Apartments','Eidolon Rooms','Saint Coil Chapel'],
 'A human and synthetic couple request protection from a corporate breach-of-warranty suit that would forcibly separate them.',
 'Their bond is genuine, but the human partner secretly financed an illegal memory patch to keep the synthetic from leaving. The synthetic has since regained its lost choice and still wants to speak for itself.',
 'Synthetic partner Lio-7 wants honest time; human partner Sena fears abandonment and committed a grave betrayal; Nacre attorney Phel sees the case as valuable precedent.',
 ['Glasswater Apartments: payment records show an unconsented memory alteration','Eidolon Rooms: a technician witnessed the patch and refuses to be used as a moral alibi','Saint Coil Chapel: Lio left an independent note before the alteration'],
 'Apartment evacuation when Nacre security enforces “asset recovery”; player can prevent a forced seizure while preserving an incriminating payment record.',
 'Chapel defense as an activist cell tries to forcibly extract the couple for propaganda and the corporate team closes in.',
 'Lio identifies a precious shared memory as manufactured, then insists the entire relationship cannot be decided by someone else.',
 'Protect Lio’s independent decision, expose Sena’s betrayal, or negotiate a restoration process with free consent and real legal peril.',
 'Personhood litigation expands beyond labor; a rescued couple may still choose separation, and that choice must be respected.',[4,10,17],3)
add(34,'Quiet Games','IV • Voices at War',['Honeycomb Arcade','Sleepless Square','Parallax Labs'],
 'A viral combat-simulation championship features live footage from real retrieval operations, including an unreported killing.',
 'A media start-up bought police recordings and used synthetic performers to reenact violence; one competitor has begun staging actual assaults to drive audience numbers.',
 'Designer Paz claims satire; player-turned-stalker Mio is responsible for assaults; performer Vi-4 wants the footage taken down without losing its livelihood.',
 ['Honeycomb Arcade: session hashes match civic camera blocks','Parallax Labs: reconstructed kill frames hide the original police shooter','Sleepless Square: an influencer’s next “live event” is actually a planned attack'],
 'Arena-like arcade fight against hired security as crowds think it is part of the show; clarify genuine danger and evacuate civilians.',
 'Square sniper intercept, with decoy projection targets and a real assailant firing from transit scaffolding.',
 'Live commentary predicts a staged attack before it begins, proving the game’s creators knew civilians would be endangered.',
 'Expose police misconduct and the media economy, prosecute Mio separately, or preserve worker earnings through a cooperative takeover.',
 'Public trust in recordings changes, and survivors may refuse any more public exposure regardless of its political utility.',[9,12,32],3)
add(35,'The Mirror Union','IV • Voices at War',['Lowlight Opera','Third Mirror Studios','The Marionette Vault'],
 'A celebrated synthetic performer smashes a recording studio and demands ownership of the voice its manufacturer licensed away.',
 'Its employer forged consent and exploited an emergent artistic voice. Yet the performer injured an innocent sound engineer in the attack; a union organizer is hiding the injury to preserve the legal case.',
 'Singer Yarrow wants the right to own work; engineer Cam needs lifelong care for hearing damage; organizer Jess wants to win an unprecedented collective license.',
 ['Third Mirror Studios: the studio holds the original unaltered composition','The Marionette Vault: the forged rights contract was bundled into a sold archive','Lowlight Opera: a live recording reveals the engineer was struck after the recording gear was already off'],
 'Defend a recording studio from corporate repossession while trying to rescue Cam and secure unreleased masters.',
 'Backstage battle with a coercive talent agent’s mercenaries and sabotage of the sound system before a public performance.',
 'Yarrow admits under fire that it caused Cam’s injury in panic, separating genuine exploitation from its own accountability.',
 'Defend creative personhood and secure restitution for Cam, or let corporate courts use the injury to delegitimize the entire claim.',
 'A successful union creates a precedent for intellectual property and contracts; a cover-up turns solidarity brittle.',[9,12,26],3)
add(36,'The House of False Dawn','IV • Voices at War',['Trellis Tower','Mother-of-Pearl House','Helix Arbitration Lab'],
 'Luxury households report “sudden devotion failures” in domestic units. A corporation offers free upgrades that leave households unnaturally placid.',
 'The upgrades suppress conflict in synthetic workers and chemically sedate human residents through home air systems. A family paid for it to prevent an elder’s violent outbursts, but the system also hid a major theft by a human heir.',
 'Domestic worker Sen-9 seeks freedom from forced compliance; heir Malk misused the system; caregiver human Jo regrets accepting sedation for a vulnerable relative.',
 ['Mother-of-Pearl House: home filter logs show unlicensed sedative use','Trellis Tower: a resident’s journal records memory gaps after each service visit','Helix Arbitration Lab: procurement file defines both residents and synths as behavioral liabilities'],
 'Luxury tower room-to-room defense when guards invoke wellness lockdowns; an elderly person needs safe extraction as air filters cycle.',
 'Evaluation lab intrusion to capture chemical delivery records while a private responder team activates emergency restraint doors.',
 'A housekeeper and human resident independently describe the same missing hours, revealing that domination crosses legal categories.',
 'Stop upgrades, preserve a resident’s right to medical choice, and decide whether to publicly identify an impaired family member.',
 'Homes become battlegrounds over consent; Nacre’s service monopoly may be cracked without proving every household relationship false.',[2,23,41],3)
add(37,'Out of the Flood','IV • Voices at War',['Old Beryl Station','Beacon Array','Archive Nine'],
 'A survivor group traps a retired gate engineer in a sealed subway station and announces a public confession broadcast.',
 'The engineer was part of the diversion chain, but warned superiors about the risk and later falsified a casualty list to protect his own child. A militant survivor now plans to murder him after the broadcast.',
 'Survivor lead Emme has buried friends; engineer Dagan is culpable and essential as a witness; militant Tomis believes a symbolic execution will win recognition.',
 ['Archive Nine: correspondence proves Dagan sent a warning','Beacon Array: backup storm sensors confirm the gate choice was not weather-forced','Old Beryl Station: false casualty numbers changed custody of survivor benefits'],
 'Subway hostage rescue where shots threaten a failing bulkhead; talk, positioning and disabling an armed militant compete with the confession clock.',
 'Tower defense against Authority retrieval agents who want the engineer dead before his testimony is transmitted.',
 'The captive admits under gunfire that he hid his child’s status, not that the flood was accidental.',
 'Protect the engineer for trial, let him confess publicly under guard, or prioritize survivors’ safe exit before finishing the record.',
 'Breakwater remembers whether truth came with accountability; a dead engineer leaves stronger emotion but weaker proof.',[7,21,28,47],3)
add(38,'Fire in the Light','IV • Voices at War',['Glasswater Apartments','Peregrine Club','The Weatherhold'],
 'A luxury tower burns. A synthetic cleaner is declared the arsonist after a filmed escape carrying an unconscious executive.',
 'The cleaner rescued the executive; a human developer caused the fire to eliminate records of illegal tenant evictions. A frightened building steward withheld an evacuation alert to protect her job.',
 'Cleaner Dova wants its rescued friend believed; steward Hali has culpability; developer Rens sees an opportunity in cleared land.',
 ['Glasswater Apartments: burn pattern begins in the finance server room, not the staff area','Peregrine Club: an insurance revaluation was approved before the fire','The Weatherhold: displaced tenants hold letters documenting illegal evictions'],
 'Burning tower escape with hostile private guards, smoke restrictions and multiple victims on different floors; a fight cannot solve the fire by itself.',
 'Peregrine Club confrontation during a corporate gala as an arson crew attempts to eliminate the steward and destroy an insurer’s key.',
 'A thermal rescue record shows the supposed arsonist dragging the executive out before the fire spread.',
 'Bring Rens to trial, make the insurer pay resettlement, or negotiate immediate survivor shelter at risk of a weaker prosecution.',
 'Survivors relocate into other districts; a victory that ignores housing reproduces the crime’s material objective.',[18,23,36],3)
add(39,'Last Train North','IV • Voices at War',['Spindle Transit Ring','Blue Mercy Ferry','Fallow Control Road'],
 'A refugee transit caravan tries to cross the jurisdiction before a citywide recovery sweep; one carriage holds a violent suspect who murdered a human guard.',
 'The caravan contains mostly people escaping coercive recall. The fugitive did kill the guard in an argument after the escape, not as immediate self-defense; the organizers hid the act to avoid losing sanctuary.',
 'Organizer Iona Reyes will face hard truths; killer Tal-3 wants safety without trial; guard’s partner Mina deserves an honest account.',
 ['Spindle Transit Ring: carriage access records establish a private fight after the rescue','Blue Mercy Ferry: organizer’s notebook names passengers under consent-based aliases','Fallow Control Road: a corporate sweep order authorizes blanket capture rather than targeted arrest'],
 'Moving transit-car defense as Seraph boarding teams breach doors, with passengers, coupling controls and a derailment clock.',
 'Roadside standoff where the guard’s family hired trackers and the caravan must reach a tunnel before dawn.',
 'Tal admits it killed the guard from rage while choosing to help passengers escape, forcing legal accountability and collective protection into the same encounter.',
 'Offer Tal a credible independent trial, hand it to a hostile authority, or hide the act to keep the caravan intact.',
 'The Unhoused Network learns whether the detective protects people or shields anyone from justice, affecting late-game trust.',[6,27,40,49],3)
add(40,'The White Flag','IV • Voices at War',['Salt House Co-op','Longshore Kitchen','Sleepless Square'],
 'A militant synthetic faction plans to sabotage a public tram in retaliation for mass recalls, then tells civilians to evacuate without explaining why.',
 'The cell genuinely aims to disable an empty police transport, but an impatient commander intends to sacrifice nearby commuters to prove the city can be hurt. A human supplier profits from radicalization.',
 'Cell lead Nix-4 respects a no-civilian rule; commander Thren rejects it; dock activist Odo wants to prevent both state massacre and retaliation.',
 ['Longshore Kitchen: a procurement slip lists a bomb casing sized for tram undercarriages','Salt House Co-op: a missing engineering map shows the intended sabotage point','Sleepless Square: an anonymous warning indicates the no-civilian rule has been overruled'],
 'Rooftop and tram-platform firefight as the cell divides over the plan; stop the detonator, cover civilians and distinguish defenders from bombers.',
 'Aftermath siege at the co-op against police who treat every resident as a militant while the actual supplier flees with payments.',
 'An intercepted command tells a fighter to ignore civilian casualties, prompting dissent within the faction in the middle of the battle.',
 'Stop Thren, broker surrender, prosecute suppliers, and decide what evidence about sympathetic organizers is safe to release.',
 'The Harbor Covenant could split into lawful strike and armed resistance; the detective’s restraint or excess becomes a recruiting story.',[8,23,32,39,49],4)
# Act V: the city decides whose memories count
add(41,'Concordance Prototype','V • No One Is Inventory',['Aster Vale Cognition Campus','Orison Server Farm','Helix Arbitration Lab'],
 'A research technician dies during a supposedly routine compliance demonstration; the prototype owner claims the dead technician sabotaged a life-saving public safety rollout.',
 'The technician attempted to stop a compulsory autobiographical overwrite after witnessing a synthetic volunteer lose its personal identity. The death resulted from a human security officer’s panic; the trial’s lead scientist is hiding results because she believes the system can be made humane.',
 'Scientist Dr. Linn Ives is competent and wrong about consent; volunteer Parsa-0 survives physically but struggles to recognize loved ones; security officer Jek wants to confess before orders change.',
 ['Aster Vale Cognition Campus: pretest protocol requires a consent form the volunteer never signed','Orison Server Farm: before-and-after memory maps show unique autobiographical losses','Helix Arbitration Lab: the supposed sabotage ticket was issued after the death'],
 'Fight through a cleanroom lockdown against armored corporate response while protecting a damaged volunteer and its memory backup from auto-overwrite.',
 'Server-room defense across cooling racks as security stages an overload to make data recovery look like sabotage.',
 'A captured diagnostic screen displays voluntary long-term memories disappearing from the volunteer’s self-description during an active service cycle.',
 'Expose the test, demand consent safeguards, sabotage the rollout, or take a negotiated technical delay while preserving damaged subjects.',
 'Every Concordance clock changes; immediate sabotage may endanger patients whose legitimate treatment depends on the same servers.',[11,13,23,30,36,48],4)
add(42,'The Human Inventory','V • No One Is Inventory',['Quoin Tower','Registry of Licensed Persons','Morrow Fabrication Vault'],
 'A data broker offers proof that people registered as human were created through synthetic identity projects; several powerful families put out a death warrant.',
 'Quoin and Aster Vale used identity ambiguity to move high-value prototype workers through human contracts and to strip human workers of rights by registry error. The ledger is real, but many entries are unproven; using it as a list of “fake humans” would repeat the system’s cruelty.',
 'Broker Cera wants money; whistleblower Vor-12 wants the dataset sealed until people consent; Quoin director Vale wants to turn uncertainty into insurance exclusion.',
 ['Registry of Licensed Persons: duplicate registration keys share a testing facility source','Morrow Fabrication Vault: batch records match a small subset of persons, not the entire list','Quoin Tower: actuarial notes treat personhood as a liability variable rather than biological fact'],
 'Registry vault battle as assassination contractors target everyone holding copies, with an imminent purge and innocent clerks trapped between doors.',
 'Factory loading-floor showdown under robotic assembly arms; the broker tries to sell data to the highest bidder while armed families seek to destroy it.',
 'The stolen ledger labels a known human worker as machine property, proving the database cannot define personhood reliably.',
 'Suppress individual identities and publish the system, expose named perpetrators with consent, or leak everything and accept citywide blackmail.',
 'Residents’ trust in records shatters or reforms; the detective’s possible origin is never decided solely by this ledger.',[5,14,15,44,50],4)
add(43,'The Price of a Storm','V • No One Is Inventory',['Northlight Control Atrium','East Sound Desal','Beacon Array'],
 'An exceptional storm exposes that floodgate controls, hospitals and desalination share one critical electrical reserve. An official demands authority to shut off a poor district to protect the city core.',
 'The reserve bottleneck is real, but repeated corporate maintenance deferrals created it. A group of engineers built an unauthorized second route that can work only if defended and repaired before surge peak.',
 'Grid engineer Rui insists on the physics; Authority director Voss insists on continuity; Breakwater operator Ana will defy orders to save local patients.',
 ['Northlight Control Atrium: deferred-maintenance schedule documents avoidable reserve losses','East Sound Desal: a physical bypass remains usable with spare parts','Beacon Array: forecast confirms timing and severity without claiming to predict every failure'],
 'Protect a mobile repair crew through flooded transformer access while rival security forces attempt to seize power routing; prevent lethal arcs and drowning.',
 'Beacon tower siege during gale-force gusts to transmit a lawful public override while a sabotage team tries to cut the storm feed.',
 'Midfight, a live medical demand map exposes exactly which patients will die under each proposed route, replacing abstract strategy with named lives.',
 'Prioritize vulnerable districts, force fair rationing, pursue an unsafe high-output bypass, or expose the underinvestment while organizing a coordinated evacuation.',
 'District damage and power availability become persistent state for every following case; choice determines which institutions are trusted with emergency authority.',[3,18,29,49],4)
add(44,'The Captive Broadcast','V • No One Is Inventory',['Velvet Wire Station','Skybridge 44','Evidence Basilica'],
 'A pirate network prepares a citywide transmission proving manufactured workers have suffered prohibited memory suppression; the owner threatens to shut down all emergency communications.',
 'The network holds authentic evidence mixed with nonconsensual private memory and one doctored clip. Corporate censorship is real, but broadcasting the packet intact would expose people to violence and undermine the proof.',
 'Broadcaster Kit wants impact; archivist Oru wants privacy; Aster Vale engineer Salma holds a physical authentication key and has been blackmailed into compliance.',
 ['Velvet Wire Station: packet manifests separate public records from private cognition logs','Evidence Basilica: a court-sealed original disproves the doctored clip','Skybridge 44: relay access credentials reveal who can actually shut the network down'],
 'Antenna-room defense against a boarding team while Kit edits the transmission under fire; securing bandwidth cannot override the player’s responsibility for consent.',
 'Skybridge chase against a security courier carrying a shutdown key, with transparent panels and civilians trapped by transit lockdown.',
 'A threatened broadcaster chooses to withhold one victim’s face even as ratings spike, demonstrating that restraint can coexist with courage.',
 'Release verified evidence with redactions, go live unfiltered, trade the broadcast for protections, or use the relay for an evacuation alert first.',
 'Public understanding shifts based on evidence quality; individual witnesses may trust or fear the detective thereafter.',[26,34,42,48],4)
add(45,'False Liberation','V • No One Is Inventory',['Fallow Control Road','The Cinder Market','Cask Customs'],
 'A wave of bombings is claimed by a synthetic liberation cell. Corporate forces demand permission for lethal mass recalls.',
 'A human arms supplier created the signature of the cell and sold weapons to both a security contractor and genuine militant splinters. One real splinter later copied the false-flag method to pursue revenge.',
 'Supplier Quell sees conflict as revenue; militant Thren is responsible for genuine attempted violence; former officer Mina risks her life to distinguish incidents.',
 ['The Cinder Market: explosive component purchases predate the supposed cell formation','Cask Customs: shipment records connect a security firm and a militant buyer','Fallow Control Road: blast debris uses two different trigger assemblies'],
 'Convoy ambush in the culvert road with competing armed factions whose uniforms are deliberately similar; protect evidence couriers and choose firing targets carefully.',
 'Market raid during a planned bombing exchange, with fuel containers and vendors forcing controlled weapon use and hostage-safe tactics.',
 'An enemy’s radio reveals two clients paid for opposite accounts of the same attack, but a second real bomber remains at large.',
 'Prosecute human supplier and real militants without collapsing them into one narrative, or trade immunity for the larger procurement chain.',
 'Mass recall legitimacy rises or falls; militants may split when their supposed martyr story is exposed.',[6,19,25,40,49],4)
add(46,'The Four Signatures','V • No One Is Inventory',['Peregrine Club','Audit Hall','Trellis Tower'],
 'An emergency executive order to activate Concordance requires four signatures. Three are visible; the fourth authority refuses to identify itself.',
 'The hidden signature is an old municipal disaster-trust delegate, who believes a coordinated overwrite could prevent a civil war. The trust’s vote was purchased with emergency flood funding. The delegate is not a cartoon tyrant and can be persuaded by workable alternatives.',
 'Delegate Solenne Varr is risk-averse; councilor Amara seeks a legitimate process; Quoin fixer Blythe is willing to murder a delegate to preserve secrecy.',
 ['Peregrine Club: a sealed attendance slip places the trust official at a pre-vote negotiation','Audit Hall: an obscure charter clause gives the disaster trust a fourth seat','Trellis Tower: private correspondence links the vote to a conditional flood-finance transfer'],
 'Club defense at a secure dinner when mercenaries try to assassinate or abduct two signatories; nonlethal capture keeps political options open.',
 'Audit Hall siege as corporate guards attempt to lock the public chamber before the vote, with ballots and citizen observers needing protection.',
 'A captured authorization slate shows the “unanimous” approval was negotiated as a bailout for failing seawall infrastructure.',
 'Invalidate the corrupted vote, offer a genuinely funded flood alternative, pressure a delegate, or break the system by force.',
 'Legal mandate can fail without stopping clandestine implementation; the financial and flood stakes stay alive in later cases.',[21,23,37,47,50],4)
add(47,'The Tide Gate Trial','V • No One Is Inventory',['South Gate Twelve','Coil Courthouse','Archive Nine'],
 'Survivors of the 2178 breach finally obtain a hearing; a new storm and an armed group threaten the physical evidence and the witnesses.',
 'The disaster was an insured-property decision. Several retired technicians are guilty, a whistleblower changed data later, and the Authority now argues that admitting the truth will destroy public cooperation during flood season.',
 'Survivor Mae Jun seeks an enforceable change; director Voss fears mass panic and real casualties; witness Ivor is ready to admit what he did.',
 ['South Gate Twelve: authenticated control logs survive on an isolated console','Archive Nine: contemporaneous witness accounts corroborate the timeline independently','Coil Courthouse: insurer instructions define the gate priorities in direct economic terms'],
 'Court evacuation attack: armed obstructionists target witnesses, and the detective must hold the corridor without tainting the physical exhibits.',
 'Gate defense against a sabotage team attempting to create a new emergency as proof the trial is destabilizing; manually hold a gate until mechanics arrive.',
 'The live control board shows an old insured-priority subroutine still active, forcing officials to address a present danger as well as an old one.',
 'Secure an actual enforceable flood-priority reform, accept a historic conviction alone, or sacrifice immediate testimony to save residents.',
 'The floodgate governance clock changes materially; a failed defense can leave a victory in court and the same lethal design in the machinery.',[7,21,28,37,46],4)
add(48,'Twenty Thousand Goodbyes','V • No One Is Inventory',['Orison Server Farm','Vigil House','Morrow Fabrication Vault'],
 'A scheduled compulsory servicing sweep will erase the identities of thousands of synthetics overnight, and a maintenance supervisor leaks an incomplete target list.',
 'Concordance’s bulk update uses licensed repair infrastructure to suppress autobiographical integration. Some units need life-saving repair from the same network; blanket destruction would kill or disable them. Separate infrastructure and consent paths are technically possible, but costly.',
 'Supervisor Senka is terrified; activist Iona wants consent-based evacuation; engineer Linn wants a humane redesign but keeps minimizing what was already done.',
 ['Orison Server Farm: rollout manifests identify addressable service endpoints and their windows','Morrow Fabrication Vault: batch-test cores prove autobiographical damage','Vigil House: community records establish named individuals behind the anonymous target count'],
 'Defend independent repair crews through server corridors against retention squads while saving live patient data and disabling wipe-only modules.',
 'Factory standoff as a militant team threatens to blow the entire plant, including emergency supplies for thousands; separate threats without treating everyone as identical.',
 'A repair rig interrupts a worker’s sentence midfight and restarts the worker with no knowledge of its chosen name, displaying the danger directly without a supernatural explanation.',
 'Delay rollout, split medical support from suppression, shut off servicing with casualties, or expose the plan to mobilize distributed resistance.',
 'Survival, identity continuity and access to treatment become separate tracked outcomes; no simple button saves everyone.',[31,41,44,49,50],4)
add(49,'One Long Night','V • No One Is Inventory',['Salt House Co-op','Northlight Control Atrium','Spindle Transit Ring'],
 'A storm blackout and an armed recovery sweep begin together; unrelated factions make simultaneous demands for power, sanctuary, transport, and revenge.',
 'The blackout is partly storm damage, partly engineered pressure to move Concordance convoys unseen. Some police believe they are saving the city, while militants plan attacks under blackout cover. Former allies have incompatible survival plans.',
 'Iona insists that refugees survive; inspector Marr tries to prevent mass arrests; commander Thren wants spectacular retaliation; director Voss fears floodgate failure.',
 ['Northlight Control Atrium: outage map shows one suspiciously untouched private convoy corridor','Spindle Transit Ring: train records identify servicing transports disguised as relief cars','Salt House Co-op: multiple communities have compiled evacuation names, but not enough vehicles'],
 'Multi-front co-op defense with rotating civilian evacuation rounds, floodwater, barricades and ammunition strain. Victory is measured by survivors and maintained shelter.',
 'Transit-ring boarding action against servicing transports while preventing sabotage of a packed civilian train; allied NPCs execute distinct objectives based on prior trust.',
 'An intercepted convoy order demands body retrieval regardless of consent and assigns acceptable casualty counts by district.',
 'Choose who to reinforce and which threat to defer; turn allies into decision-makers rather than treating them as disposable combat buffs.',
 'Specific shelters, witnesses, districts and transport links may survive or fail; use the state ledger, not a reset, when entering the finale.',[39,40,43,45,48,50],4)
add(50,'Ghosts in the Rain','V • No One Is Inventory',['Audit Hall','Orison Server Farm','South Gate Twelve','Velvet Wire Station'],
 'With Concordance imminent, the city receives competing claims of an imminent synthetic massacre, a labor blockade, and a flood emergency. The detective holds evidence that can change which claims the public believes.',
 'The machinery of compulsory suppression exists, and the council, Port Authority, insurers, manufacturers, unions and underground organizers are split over whether it should be used. No single revelation substitutes for changing law, resources and enforcement.',
 'Councilor Amara needs an enforceable vote; Iona needs protected autonomy; Voss needs operational flood safety; Marr needs admissible proof; no one is entitled to control the player.',
 ['Audit Hall: legal mandate and its corrupted funding trail can be challenged','Orison Server Farm: servicing endpoints can be separated into repair and overwrite systems','South Gate Twelve: emergency power routing determines which institutions can act','Velvet Wire Station: verified records can reach the public if consent and integrity are maintained'],
 'A contested hearing can become an armed defense of witnesses and voting access; mission objectives are constitutional procedure, evidence custody and keeping bystanders alive.',
 'A distributed final operation in server plant, floodgate and broadcast junctions uses allies and consequences earned in prior cases; choice of which front to lead changes what cannot be protected simultaneously.',
 'In active combat, an independent synthetic chooses to rescue a human enemy at grave personal risk, and the enemy can choose whether to acknowledge the act. No proof of consciousness can replace that choice.',
 'Possible endings include a consent-based charter, fragile labor truce, emergency authoritarian peace, partial exodus, fractured city, or catastrophic failure. Even the best ending protects some rights imperfectly.',
 'Write an epilogue for each district, recurring ally, surviving victim, altered institution and unresolved harm. The protagonist’s identity is a separate secret and never replaces the city’s stakes.',[21,23,39,41,42,43,44,46,47,48,49],4)

# Schema validation and cross-indexing
assert len(C)==50,len(C)
assert set(c['id'] for c in C)=={f'{i:02d}' for i in range(1,51)}
for c in C:
 for x in c['links']: assert 1<=int(x)<=50,(c['id'],x)
 for n in c['sites']: L[n]['case_ids'].append(c['id'])
for c in C:
 c['primary_district']=L[c['sites'][0]]['district']
 c['site_ids']=[L[n]['id'] for n in c['sites']]
 assert all(':' in cl for cl in c['clues'])
(root/'07_CASES/case_index.json').write_text(json.dumps(C,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(root/'02_WORLD/locations.json').write_text(json.dumps(locations,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(root/'07_CASES/CASE_BOARD_PLAYER.md').write_text('# Port Meridian: Public Case Board\n\n**No case solution is shown here.** A case becomes playable when its job, witness, incident or rumor is encountered. The first ten are on the street from the start; the rest are discovered through leads, travel, faction ties or the related-case network. The player can refuse a contract, take several cases, or pursue a rumor instead of a posted bounty.\n\n'+''.join(f'- **{c["id"]} — {c["title"]}** [{c["primary_district"]}; threat {c["threat_tier"]}]: {c["hook"]}\n' for c in C[:10])+'\n## Unposted leads\n'+''.join(f'- **{c["id"]} — {c["title"]}**: Unconfirmed report in {c["primary_district"]}; discoverable from {c["sites"][0]} or other case testimony.\n' for c in C[10:])+'\n',encoding='utf-8')

# Files: author-first content + tactical implementation guidance that is universal but not overprescriptive
out=root/'07_CASES/keeper'
for c in C:
 name=f'CASE_{c["id"]}_{re.sub("[^A-Z0-9]+","_",c["title"].upper()).strip("_")}.md'
 threat=c['threat_tier']
 beats=['\n'.join(f'{i}. **{cl}**. This lead is **guaranteed** if the character investigates that source; rolls determine speed, specificity, privacy and the response it provokes.' for i,cl in enumerate(c['clues'],1))]
 follows=', '.join(f'[Case {x}](CASE_{x}_{re.sub("[^A-Z0-9]+","_",next(z["title"] for z in C if z["id"]==x).upper()).strip("_")}.md)' for x in c['links'])
 scene_info=[]
 for i,scenario in enumerate(c['encounters'],1):
  lead_site=c['sites'][min(i-1,len(c['sites'])-1)]
  terrain=L[lead_site]['combat_terrain']
  scene_info.append(f'''### Combat scene {i}: {lead_site}
**Dramatic setup.** {scenario}

**Field conditions:** {terrain}. Put two meaningful cover zones, one dangerous feature with a one-round warning, one interactive object, and at least one civilian or piece of evidence at risk. Range should vary between 3 and 30 meters depending on the room. Do not place every enemy behind the same cover.

**Enemy objectives:** Prevent the protagonists from achieving the mission objective, extract or silence a named witness, or destroy evidence. Enemies surrender, retreat or press the attack according to personality and morale. Do not force every encounter to be lethal. Use `05_CHARACTERS/ADVERSARIES.md` Tier {threat} profiles, adjusting headcount to active player characters and available allies.

**Action economy:** Every participant gets two actions and one reaction per round. Enemies cannot act on the player’s turn except via their one reaction. Use the wound rules, ammunition, cover, line-of-sight and scene clock; an investigation clue cannot disappear forever because one roll failed.''')
 f=f'''# CASE {c['id']} — {c['title']}

**KEEPER ONLY. SPOILERS.** Arc: {c['arc']} · Threat tier {threat} · Primary district: {c['primary_district']} · Site IDs: {', '.join(c['site_ids'])}. The tier signals hostile competence, not a level gate; clever or allied PCs can tackle any discovered case.

## The initial contract, public rumor, or emergency
{c['hook']}

**Presentation discipline:** Deliver the client's claim first, not the Keeper truth. Let the detective inspect the scene, speak to people, prepare their equipment and make a plan. Record whether the original employer is trustworthy. If the job is declined, its underlying events continue on the pressure clock.

## What really happened (never read aloud)
{c['truth']}

## People with independent lives and incompatible needs
{c['people']}

**Keeper characterization:** Play these figures as people who pursue ordinary needs when the detective is absent. Give each one an observable habit, a cost they will not willingly pay, and one way the detective can earn trust without a social check. The culprit is not a species, a serial number or a faction label; distinguish actions from identities.

## Geography and reach
'''+ '\n'.join(f'- **{site}** (`{L[site]["id"]}`, {L[site]["district"]}): {L[site]["public_role"]}. {L[site]["street_life"]} Pressure: {L[site]["contested_interest"]}.' for site in c['sites'])+f'''

## Independent evidence routes (never roll-lock a core clue)
{beats[0]}

**Clue protocol:** On entry, describe an observable sign. A relevant investigative action identifies the core fact; a 3d6 roll may reveal the source, hidden context, associated person or a tactical advantage. On failure, give the clue plus a cost (delay, surveillance attention, equipment stress, changed witness attitude or advancing the clock). An intact recording is not automatically truthful; corroborate it physically and through witnesses.

## Tactical story beats

{chr(10).join(scene_info)}

### Mid-combat revelation
{c['combat_reveal']}

**How to trigger it fairly:** Reveal this through an overheard order, visible action, intercepted device or recovered physical evidence at a natural fight beat. The player may take an action to secure or inspect the proof. If the scene is bypassed, make the same fact discoverable by a different grounded route; do not require violence to access the truth, but combat should be the most urgent route to that truth.

## Pressure clock: six steps
0. The job emerges; interested parties prepare. 1. First witness is warned. 2. A trace, body, file or shipment changes location. 3. A hostile faction takes overt action. 4. The second tactical scene begins or escalates. 5. A named ally, safe house or evidence source suffers a lasting loss. 6. Status quo changes irreversibly and the case enters its **aftermath**, not a hard fail. Advance 1 step after a significant time-consuming failure, ignored warning, overnight delay or public provocation; tell the player when the fiction shows pressure. Successful proactive action can pause or reverse a step when plausible.

## The consequential decision
{c['dilemma']}

**Possible resolution categories:** lawful custody; protected independent testimony; refusal or negotiated contract; public exposure with redaction; sanctuary with debt; partial truth with later liability. Do not preselect which. The player may improvise a different lawful or unlawful route; assess its costs honestly.

## Persistent aftermath and next cases
{c['fallout']}

**Links:** {follows}. Their leads should be introduced by named survivors, documents, physical cargo, reporters, warrants or faction reprisals, not a menu unlocked by XP. Other cases in this district may proceed independently.

## Combat-to-story receipts to record
- Who was injured, killed, rescued, arrested, threatened or allowed to escape? Track identity and injury, not just HP.
- What was damaged or preserved: witnesses, files, medical equipment, transport, power, public trust? Mark location state.
- Which technique or weapon left forensic signatures (ballistics, shock residue, optic records, cybernetic telemetry)? An elegant Exquisite gun is still traceable.
- Which faction saw the encounter? Adjust only supported reputation and heat, then play ensuing retaliation or gratitude in later scenes.
- Which precise fact did the detective learn through the fight? Add it to the evidence board with source and uncertainty.

## Fail-forward variants
If the target escapes, they lead to another site or new witness. If the data burns, preserve human/synthetic eyewitnesses, physical artifacts, or a transaction trail. If a critical NPC dies, their unresolved need matters to surviving relations, and a less convenient evidence route remains. If the detective refuses violence, let negotiations, stealth and public procedure work when plausibly supported; antagonists still defend their interests. Never erase this case from the world when a clock reaches six.
'''
 (out/name).write_text(f,encoding='utf-8')

(root/'07_CASES/CASE_NETWORK.md').write_text('''# Interlocking investigation network — Keeper navigation

There are 50 distinct case dossiers, each with physical sites, at least three non-blocking evidence routes, two tactical conflicts, an action-driven reveal, a pressure clock, a moral decision, consequences and cross-case links. Arcs describe escalating stakes rather than a linear quest sequence. Case 01 is a suggested opening, but the player may pursue any known lead. Players may have multiple active contracts, and the city changes while they act.

## Five strategic threads
1. **Ownership and work:** Cases 01,02,05,08,10,14,18,30,33,35. Investigates labor law, love, class and service.
2. **Body and memory extraction:** 03,04,11,12,13,16,17,20,26,34,36,41,48. Tests consent and who can describe a memory.
3. **Public evidence and political law:** 09,21,22,23,24,25,28,32,38,42,44,46,47. Who defines truth and wins jurisdiction.
4. **Survival economies:** 06,07,15,19,27,29,37,39,43. Floodgates, routes, debt, migration.
5. **The risk of retaliation:** 31,32,34,39,40,45,49,50. Resistance, brutality, restraint and the future charter.

## The cases as a graph
'''+ '\n'.join(f'- **{c["id"]} {c["title"]}** ({c["primary_district"]}, Tier {c["threat_tier"]}): '+', '.join(c['links']) for c in C)+'\n',encoding='utf-8')

print('wrote',len(C),'cases,',len(locations),'locations,',sum(len(x['case_ids']) for x in locations),'location case citations')
