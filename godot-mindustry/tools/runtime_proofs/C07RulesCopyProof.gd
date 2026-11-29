extends Node

const rules_state := preload("res://src/game/SourceRulesRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Rules.copy() (N2505):
	# Rules.copy() (Rules.java:244-246):
	#     /** Copies this ruleset exactly. Not efficient at all, do not use often. */
	#     public Rules copy(){
	#         return JsonIO.copy(this);
	#     }
	# JsonIO.copy(T) = read(object.getClass(), write(object)) -- a
	# JSON round-trip deep copy (JsonIO.java:75-77). Frame B
	# (main thread decided 2026-11-29): the copy is a
	# frame-agnostic deep duplicate of the open rules_state
	# dict (the N2098 open-dict model) -- `duplicate(true)`.
	# No canonical full-Rules frame exists in SSOT (Rules has
	# 113 top-level fields; each Rules slice uses its own
	# minimal rules_state shape), so no shape is invented:
	# every key present is copied deeply, every key absent
	# stays absent. The round-trip drops no top-level Rules
	# field (Rules declares no transient field) but drops
	# transient fields INSIDE nested objects and changes the
	# representation of content refs (Sector -> "planet-id",
	# Color -> hex string, Team -> id, ItemStack ->
	# {"item", "amount"}) -- both already hold in the input
	# frame, which arrives pre-serialized; copy passes them
	# through verbatim. The proof calls the copy with a rich
	# synthetic rules state (no live tick, no game state, no
	# Json object) and pins deep independence at every level.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the first
	# zero constant in the file -- this proof uses no 0.0
	# literal at all.

	# A rich rules state in the open-dict model: mode flags
	# (the N2458 shape), env (N2467), a multiplier (the
	# N2459/N2462 family shape), a SPARSE teams dict (only
	# teams with a non-null TeamRule, keyed by team id as a
	# string -- the TeamRules custom-write shape), a spawns
	# array of group dicts, content refs as name strings
	# (sector "planet-id", a Color hex string, a Team id int)
	# and a tags dict.
	var rules: Dictionary = {
		"pvp": false,
		"editor": false,
		"attackMode": false,
		"infiniteResources": false,
		"env": 233,
		"unitCostMultiplier": 1.0,
		"teams": {
			"1": {"unitCostMultiplier": 0.5, "cheat": false},
			"2": {"unitCostMultiplier": 2.0, "cheat": true},
		},
		"spawns": [
			{"type": "dagger", "max": 40},
			{"type": "flare", "max": 10},
		],
		"sector": "serpulo-3",
		"defaultTeam": 1,
		"staticColor": "ffd37fff",
		"tags": {"mission": "test"},
	}
	var before: Dictionary = rules.duplicate(true)

	# The result is the one-key envelope {"copy": ...}.
	var result: Dictionary = rules_state.source_rules_copy_state(rules)
	proof["copy_returns_one_key_envelope"] = (
		result.size() == 1
		and result.has("copy")
		and result["copy"] is Dictionary
	)

	# The copy is deep-equal to the original: every key
	# present, same values, including nested dicts/arrays.
	proof["copy_preserves_all_keys"] = result["copy"] == rules

	# Top-level scalars in the copy are independent: changing
	# one does not touch the original.
	var top_copy: Dictionary = rules_state.source_rules_copy_state(rules)["copy"]
	top_copy["pvp"] = true
	top_copy["unitCostMultiplier"] = 3.0
	proof["copy_top_level_independent"] = (
		rules["pvp"] == false
		and rules["unitCostMultiplier"] == 1.0
		and top_copy["pvp"] == true
		and top_copy["unitCostMultiplier"] == 3.0
	)

	# Nested dicts in the copy are independent: changing a
	# team's multiplier through the copy leaves the original
	# team's entry untouched (duplicate(true) is recursive).
	var teams_copy: Dictionary = rules_state.source_rules_copy_state(rules)["copy"]
	teams_copy["teams"]["1"]["unitCostMultiplier"] = 9.9
	teams_copy["teams"]["2"]["cheat"] = false
	proof["copy_nested_dict_independent"] = (
		rules["teams"]["1"]["unitCostMultiplier"] == 0.5
		and rules["teams"]["2"]["cheat"] == true
		and teams_copy["teams"]["1"]["unitCostMultiplier"] == 9.9
		and teams_copy["teams"]["2"]["cheat"] == false
	)

	# Nested arrays in the copy are independent too:
	# appending to the copy's spawns and rewriting a spawn
	# group's field through the copy must not grow or change
	# the original's spawns (the array AND its element dicts
	# are duplicated, not shared).
	var spawns_copy: Dictionary = rules_state.source_rules_copy_state(rules)["copy"]
	spawns_copy["spawns"].append({"type": "zenith", "max": 5})
	spawns_copy["spawns"][0]["max"] = 99
	proof["copy_nested_array_independent"] = (
		rules["spawns"].size() == 2
		and rules["spawns"][0]["max"] == 40
		and spawns_copy["spawns"].size() == 3
		and spawns_copy["spawns"][0]["max"] == 99
		and spawns_copy["spawns"][2]["type"] == "zenith"
	)

	# An empty rules state copies to an empty dict -- and the
	# copy is a fresh object: adding a key to it does not add
	# the key to the original.
	var empty_rules: Dictionary = {}
	var empty_copy: Dictionary = rules_state.source_rules_copy_state(empty_rules)["copy"]
	empty_copy["pvp"] = true
	proof["copy_empty_rules_state"] = (
		empty_copy == {"pvp": true}
		and empty_rules.is_empty()
	)

	# Content refs pass through verbatim as name strings: the
	# sector "planet-id" string, the Color hex string, the
	# Team id int and the tags dict are the same values in
	# the copy (the round-trip representation change already
	# happened before copy; copy never re-serializes them).
	proof["copy_content_name_strings_passthrough"] = (
		result["copy"]["sector"] == "serpulo-3"
		and result["copy"]["staticColor"] == "ffd37fff"
		and result["copy"]["defaultTeam"] == 1
		and result["copy"]["tags"] == {"mission": "test"}
		and result["copy"]["teams"].size() == 2
	)

	# The input itself is never mutated by the call: after
	# every copy above, the original rules state is still
	# deep-equal to the snapshot taken before any call.
	proof["copy_input_not_mutated"] = rules == before

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07RulesCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
