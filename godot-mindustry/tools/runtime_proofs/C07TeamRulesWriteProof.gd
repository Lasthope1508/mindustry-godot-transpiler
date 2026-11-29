extends Node

const rules_state := preload("res://src/game/SourceRulesRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Rules.TeamRules.write(Json) (N2545):
	# Rules.TeamRules.write(Json) (Rules.java:397-403, inner
	# class TeamRules at Rules.java:388):
	#     @Override
	#     public void write(Json json){
	#         for(Team team : Team.all){
	#             if(values[team.id] != null){
	#                 json.writeValue(team.id + "", values[team.id], TeamRule.class);
	#             }
	#         }
	#     }
	# A sparse write: only the non-null TeamRule entries are
	# written, keyed by team id as a string (`team.id + ""`),
	# in Team.all (ascending team id) order. The GD model is
	# a pure state transform on the sparse frame teams dict
	# (the N2098/N2505 open-dict model: a key absent from the
	# frame IS a null entry in the Java values array). The arc
	# serializer json.writeValue is NOT ported -- the rule
	# dicts arrive pre-serialized in the frame and pass
	# through verbatim (deep-duplicated, never aliased). The
	# slice never iterates a fixed 0..255 range: only keys
	# present in the frame are emitted. The proof drives the
	# write with a synthetic sparse teams dict (no live tick,
	# no game state, no Json object): a null entry, int and
	# string keys, scrambled insertion order -- and pins the
	# envelope shape, the null omission, string keys, rule
	# preservation, ascending key order, the empty case,
	# output independence and input immutability.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the first
	# zero constant in the file -- this proof uses no 0.0
	# literal at all.

	# A sparse teams dict: team 2 (string key, inserted
	# first), team 1 (int key), team 5 (null entry -- must be
	# omitted), team 0 (derelict, int key, inserted last).
	# TeamRule fields are the real upstream defaults shape
	# (cheat, unitCostMultiplier, buildSpeedMultiplier).
	var teams: Dictionary = {
		"2": {"cheat": false, "unitCostMultiplier": 2.0, "buildSpeedMultiplier": 1.5},
		1: {"cheat": true, "unitCostMultiplier": 0.5, "buildSpeedMultiplier": 1.5},
		5: null,
		0: {"cheat": false, "unitCostMultiplier": 1.0, "buildSpeedMultiplier": 1.5},
	}
	var before: Dictionary = teams.duplicate(true)

	# The result is the one-key envelope {"write": ...}.
	var result: Dictionary = rules_state.source_team_rules_write_state(teams)
	proof["write_returns_one_key_envelope"] = (
		result.size() == 1
		and result.has("write")
		and result["write"] is Dictionary
	)

	# The null entry (team 5) is omitted; only the three
	# non-null entries are written.
	proof["write_omits_null_entries"] = (
		result["write"].size() == 3
		and not result["write"].has("5")
		and not result["write"].has(5)
	)

	# Keys are team-id strings, even for entries whose frame
	# key was an int (teams 0 and 1) -- `team.id + ""`.
	var write_keys: Array = result["write"].keys()
	proof["write_keys_are_team_id_strings"] = (
		write_keys == ["0", "1", "2"]
		and write_keys.all(func(key): return key is String)
	)

	# Rule dicts are preserved verbatim: the written values
	# deep-equal the frame entries they came from.
	proof["write_preserves_rule_dicts"] = (
		result["write"]["0"] == teams[0]
		and result["write"]["1"] == teams[1]
		and result["write"]["2"] == teams["2"]
	)

	# Keys come out in ascending team-id order even though
	# the frame inserted them scrambled (2, then 1, then 5,
	# then 0) -- Team.all order, not insertion order.
	proof["write_orders_keys_by_team_id"] = (
		result["write"].keys() == ["0", "1", "2"]
	)

	# An empty teams dict writes an empty dict -- and the
	# output is a fresh object: adding a key to it does not
	# add the key to the input.
	var empty_teams: Dictionary = {}
	var empty_write: Dictionary = rules_state.source_team_rules_write_state(empty_teams)["write"]
	empty_write["1"] = {"cheat": true}
	proof["write_empty_teams_writes_empty"] = (
		empty_write == {"1": {"cheat": true}}
		and empty_teams.is_empty()
	)

	# Output values are independent of the input: rewriting
	# a field through the written dict and adding a key to
	# the written dict leaves the input frame untouched
	# (duplicate(true) is recursive).
	var independent: Dictionary = rules_state.source_team_rules_write_state(teams)["write"]
	independent["1"]["cheat"] = false
	independent["2"]["unitCostMultiplier"] = 9.9
	independent["7"] = {"cheat": true}
	proof["write_values_are_independent"] = (
		teams[1]["cheat"] == true
		and teams["2"]["unitCostMultiplier"] == 2.0
		and not teams.has("7")
		and not teams.has(7)
		and independent["1"]["cheat"] == false
		and independent["2"]["unitCostMultiplier"] == 9.9
	)

	# The input itself is never mutated by the call: after
	# every write above, the original teams dict is still
	# deep-equal to the snapshot taken before any call.
	proof["write_input_not_mutated"] = teams == before

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07TeamRulesWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
