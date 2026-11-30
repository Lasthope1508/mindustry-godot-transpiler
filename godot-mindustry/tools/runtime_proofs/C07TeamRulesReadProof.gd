extends Node

const rules_state := preload("res://src/game/SourceRulesRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Rules.TeamRules.read(Json, JsonValue) (N2546):
	# Rules.TeamRules.read(Json, JsonValue) (Rules.java:406-410,
	# inner class TeamRules at Rules.java:388):
	#     @Override
	#     public void read(Json json, JsonValue jsonData){
	#         for(JsonValue value : jsonData){
	#             values[Integer.parseInt(value.name)] = json.readValue(TeamRule.class, value);
	#         }
	#     }
	# A conditional mutator (overlay, NO clear first): each data
	# entry overwrites teams[int(key)] wholesale (no per-field
	# merge); keys absent from the data stay untouched. The GD
	# model overlays a data dict {str(team_id): rule_dict} onto
	# the existing sparse teams frame (the N2098/N2505 open-dict
	# model) and returns the one-key envelope {"read": teams} --
	# the same frame object, mutated in place (the N2504
	# SpawnGroup.read precedent). Arc json.readValue is NOT
	# ported -- the rule dicts arrive pre-parsed in the data
	# dict. TRAP (arc readValue): a JSON rule missing a field
	# takes that field from the no-arg ctor TeamRule() field
	# initializers (Rules.java:324-372, 24 fields) -- a rule
	# dict missing keys gets the full defaults; the derelict
	# branch of TeamRule(Team) (Rules.java:376-381) does NOT
	# apply on read -- only get() (N2547) applies it. Key
	# parse is Integer.parseInt(value.name) -- GD int(key).
	# The proof drives the read with a synthetic sparse teams
	# frame and a data dict (a wholesale overwrite, a new
	# team, a derelict team, a string key and an int key) and
	# pins the envelope, the overlay, the wholesale overwrite,
	# the untouched absent teams, all 24 no-arg-ctor defaults,
	# the derelict branch staying off, string-key parsing and
	# in-place mutation.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the first
	# zero constant in the file -- this proof uses no 0.0
	# literal at all (int 0/1 compare equal to float 0.0/1.0).

	# A sparse teams frame: team 1 (a full rule with
	# non-default values -- must be overwritten wholesale),
	# team 0 (derelict), team 3 (string key, absent from the
	# data -- must stay untouched).
	var teams: Dictionary = {
		1: {"cheat": true, "unitCostMultiplier": 9.0, "buildSpeedMultiplier": 2.0},
		0: {"cheat": false, "unitCostMultiplier": 1.0, "buildSpeedMultiplier": 1.5},
		"3": {"cheat": false, "unitCostMultiplier": 1.0, "buildSpeedMultiplier": 1.5},
	}
	# The data dict: team 1 (string key, one field only --
	# wholesale overwrite + defaults), team 2 (int key, a new
	# team), team 0 (string key, derelict -- the branch must
	# NOT apply).
	var data: Dictionary = {
		"1": {"cheat": false},
		2: {"cheat": true, "rtsMinSquad": 7},
		"0": {"cheat": true},
	}
	var before: Dictionary = teams.duplicate(true)
	var data_before: Dictionary = data.duplicate(true)

	# The result is the one-key envelope {"read": ...}.
	var result: Dictionary = rules_state.source_team_rules_read_state(teams, data)
	proof["read_returns_one_key_envelope"] = (
		result.size() == 1
		and result.has("read")
		and result["read"] is Dictionary
	)

	# Every data entry lands in the frame: team 1 (string key
	# in the data), team 2 (int key, new), team 0 (string key).
	proof["read_overlays_data_entries"] = (
		result["read"].has(1)
		and result["read"].has(2)
		and result["read"].has(0)
		and result["read"][2]["cheat"] == true
		and result["read"][2]["rtsMinSquad"] == 7
	)

	# Wholesale overwrite: team 1 had cheat=true,
	# unitCostMultiplier=9.0, buildSpeedMultiplier=2.0; the
	# data only carries cheat=false -- the old multiplier
	# values are GONE (replaced by the no-arg-ctor defaults
	# 1.0), not merged through.
	proof["read_overwrites_whole_rule"] = (
		result["read"][1]["cheat"] == false
		and result["read"][1]["unitCostMultiplier"] == 1
		and result["read"][1]["buildSpeedMultiplier"] == 1
	)

	# Team 3 is absent from the data, so it stays untouched
	# (same key form, same rule dict).
	proof["read_keeps_absent_keys"] = (
		result["read"].has("3")
		and result["read"]["3"] == before["3"]
	)

	# All 24 no-arg-ctor defaults (Rules.java:324-372) are
	# applied to the rule dicts that arrived missing keys:
	# team 1 only carried "cheat", so the other 23 fields
	# must be exactly the defaults (int 0/1 compare equal to
	# float 0.0/1.0, so no 0.0 literal is needed here).
	# NOTE (Godot quirk, proven by a debug script):
	# Dictionary == is TYPE-STRICT per value -- {"a": 1} ==
	# {"a": 1.0} is false -- while scalar == is numeric
	# (1 == 1.0 is true). The expected dict below uses int
	# 0/1 for the float defaults, so the comparison must be
	# per-field (scalar ==), never a whole-dict ==.
	var expected_team_1: Dictionary = {
		"aiCoreSpawn": true,
		"protectCores": true,
		"checkPlacement": true,
		"cheat": false,
		"fillItems": false,
		"infiniteResources": false,
		"prebuildAi": false,
		"buildAi": false,
		"buildAiTier": 1,
		"rtsAi": false,
		"rtsMinSquad": 4,
		"rtsMaxSquad": 50,
		"rtsMinWeight": 1.2,
		"unitFactoryActivationDelay": 0,
		"unitBuildSpeedMultiplier": 1,
		"unitDamageMultiplier": 1,
		"unitCrashDamageMultiplier": 1,
		"unitMineSpeedMultiplier": 1,
		"unitCostMultiplier": 1,
		"unitHealthMultiplier": 1,
		"blockHealthMultiplier": 1,
		"blockDamageMultiplier": 1,
		"buildSpeedMultiplier": 1,
		"extraCoreBuildRadius": 0,
	}
	var defaults_match: bool = result["read"][1].size() == 24
	for field in expected_team_1.keys():
		defaults_match = defaults_match and result["read"][1].has(field) and result["read"][1][field] == expected_team_1[field]
	proof["read_applies_no_arg_ctor_defaults"] = defaults_match

	# The derelict branch does NOT apply on read: team 0
	# (derelict) keeps protectCores/checkPlacement = true
	# from the no-arg ctor, even though TeamRule(Team)
	# would set them false for derelict.
	proof["read_derelict_branch_not_applied"] = (
		result["read"][0]["protectCores"] == true
		and result["read"][0]["checkPlacement"] == true
	)

	# String keys in the data parse to int keys in the
	# frame: the data's "1" and "0" became int 1 and 0, and
	# no string twin of an overlaid id remains.
	proof["read_parses_string_keys"] = (
		result["read"].has(0)
		and result["read"].has(1)
		and result["read"].has(2)
		and not result["read"].has("0")
		and not result["read"].has("1")
	)

	# The input frame itself is mutated in place (the
	# N2504 precedent): the teams dict handed in now holds
	# the overlaid rules, while the data dict is untouched.
	proof["read_mutates_input_in_place"] = (
		teams[1]["cheat"] == false
		and teams[2]["cheat"] == true
		and teams == result["read"]
		and teams != before
		and data == data_before
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07TeamRulesReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
