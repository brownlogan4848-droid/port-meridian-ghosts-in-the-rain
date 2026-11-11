# Keeper state-update protocol

At each meaningful scene or session end, append one event:

```yaml
scene_id: 0001
in_world_timestamp: null
pc_location_id: null
case_ids_active: []
player_action_exact: ""
rolls: [] # each {dice:[4,2,5], attribute:2, skill:1, modifiers:-1, total:13, target:14, result:fail}
combat:
  rounds: 0
  participants: [] # {name, actions_each_turn:2, reaction_each_round:1, hp_before, hp_after, ammo_before, ammo_after, wounds}
  objectives_completed: []
  people_rescued_or_harmed: []
  evidence_secured_or_lost: []
world:
  sites_changed: []
  clocks_changed: []
  faction_observers: []
  reputation_changes: []
  legal_consequences: []
new_verified_evidence: [] # {source, custody, what_it_proves, what_it_does_not_prove}
new_disputed_claims: []
open_questions_and_next_pressure: []
```

Never 'heal' a character between scenes without legitimate time and costs, roll silently without logs, mark an unavailable NPC present, revive a destroyed brain core, unlock a case because a level requirement was met, or retcon an origin reveal after the fact. If the player asks for an alternate branch, save the divergence explicitly so the original stays intact.
