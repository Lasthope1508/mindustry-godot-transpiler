extends Node

const rules_state := preload("res://src/game/SourceRulesRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Rules.TeamRules.get(Team) (N2547):
	# Rules.TeamRules.get(Team) (Rules.java:391-394,
	# inner class TeamRules at Rules.java:388):
	#     public TeamRule get(Team team){
	#         TeamRule out = values[team.id];
	#         return out == null ? (values[team.id] = new TeamRule(team)) : out;
	#     }
	# A lazy get-or-create MUTATOR: an existing entry is
	# returned unchanged and the frame is left alone; an
	# absent entry is created from the 24-field no-arg-ctor
	# defaults (Rules.java:324-372), with the derelict
	# branch of TeamRule(Team) (Rules.java:376-381,
	# protectCores/checkPlacement = false for
	# Team.derelict) applied only on creation, then written
	# into teams[team.id] and returned. The GD model takes
	# the sparse teams frame (the N2098/N2505 open-dict
	# model) plus team_id and team_is_derelict and returns
	# the two-key envelope {"rule": ..., "teams": ...} (the
	# updated frame). The returned rule is the SAME object
	# stored in the frame (Java reference semantics).
	# TWIN-REGISTER (main thread approved 2026-11-30, the
	# N2474 shape): the return line is an exact_expr of
	# N2099 (TeamComp.cheating) and N2107 (PowerGraph.
	# update), both of which quoted it only as dependency
	# evidence and never ported get() as a GD function;
	# N2547 is the owner of source_team_rules_get_state.
	# TRAP (derelict branch): it applies ONLY when
	# creating a rule for a derelict team -- never for an
	# existing entry (even with team_is_derelict true), and
	# never on read (N2546 uses the no-arg ctor, so a
	# derelict team read in keeps protectCores/
	# checkPlacement = true). The proof drives the get
	# with a synthetic sparse teams frame (an existing
	# int-keyed rule, an existing string-keyed rule, an
	# absent derelict team, an absent other team) and pins
	# the envelope, the existing rules returned unchanged,
	# the created rules carrying all 24 defaults, the
	# created rules stored in the frame, the derelict
	# branch on for team 0 and off for other teams, the
	# derelict flag ignored for an existing rule, and the
	# second call returning the same stored rule.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the first
	# zero constant in the file -- this proof uses no 0.0
	# literal at all (int 0/1 compare equal to float 0.0/1.0).
	# NOTE (Godot quirk, proven by a debug script in
	# N2546): Dictionary == is TYPE-STRICT per value --
	# {"a": 1} == {"a": 1.0} is false -- while scalar ==
	# is numeric (1 == 1.0 is true). The expected dicts
	# below use int 0/1 for the float defaults, so the
	# comparisons must be per-field (scalar ==), never a
	# whole-dict ==.

	# A sparse teams frame: team 1 (an existing int-keyed
	# rule with non-default values -- must be returned
	# unchanged), team 3 (an existing string-keyed rule --
	# must be returned unchanged under its string key).
	# Team 0 (derelict) and team 2 are absent.
	var teams: Dictionary = {
		1: {"cheat": true, "unitCostMultiplier": 9.0, "buildSpeedMultiplier": 2.0},
		"3": {"cheat": false, "unitCostMultiplier": 1.0, "buildSpeedMultiplier": 1.5},
	}
	var before: Dictionary = teams.duplicate(true)

	# The result is the two-key envelope {"rule": ...,
	# "teams": ...}.
	var result1: Dictionary = rules_state.source_team_rules_get_state(teams, 1, false)
	proof["get_returns_two_key_envelope"] = (
		result1.size() == 2
		and result1.has("rule")
		and result1.has("teams")
		and result1["rule"] is Dictionary
		and result1["teams"] is Dictionary
	)

	# The derelict flag is ignored for an existing entry:
	# team 1 exists, so get with team_is_derelict = true
	# still returns the same partial rule and the frame
	# stays untouched.
	var result1d: Dictionary = rules_state.source_team_rules_get_state(teams, 1, true)
	proof["get_existing_rule_ignores_derelict_flag"] = (
		result1d["rule"]["cheat"] == true
		and result1d["rule"]["unitCostMultiplier"] == 9.0
		and result1d["rule"]["buildSpeedMultiplier"] == 2.0
		and teams == before
	)

	# Team 0 (derelict, absent) and team 2 (absent) are
	# created; team 3 (string key, existing) is returned.
	var result0: Dictionary = rules_state.source_team_rules_get_state(teams, 0, true)
	var result2: Dictionary = rules_state.source_team_rules_get_state(teams, 2, false)
	var result3: Dictionary = rules_state.source_team_rules_get_state(teams, 3, false)

	# Existing rules are returned unchanged: team 1 keeps
	# its non-default values, team 3 keeps its rule under
	# the string key.
	proof["get_returns_existing_rule_unchanged"] = (
		result1["rule"]["cheat"] == true
		and result1["rule"]["unitCostMultiplier"] == 9.0
		and teams[1]["cheat"] == true
		and result3["rule"]["cheat"] == false
		and result3["rule"]["unitCostMultiplier"] == 1
		and teams.has("3")
		and teams["3"]["cheat"] == false
	)

	# All 24 no-arg-ctor defaults (Rules.java:324-372) are
	# applied to a created rule for a non-derelict team:
	# team 2 arrived with no rule at all, so all 24 fields
	# must be exactly the defaults (int 0/1 compare equal
	# to float 0.0/1.0, so no 0.0 literal is needed here).
	var expected_non_derelict: Dictionary = {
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
	var defaults_match: bool = result2["rule"].size() == 24
	for field in expected_non_derelict.keys():
		defaults_match = defaults_match and result2["rule"].has(field) and result2["rule"][field] == expected_non_derelict[field]
	proof["get_creates_rule_with_defaults"] = defaults_match

	# The created rules are stored in the frame under
	# their int ids: team 0 and team 2 now exist, each
	# holding a full 24-field rule.
	proof["get_writes_created_rule_into_teams"] = (
		teams.has(0)
		and teams.has(2)
		and teams[0].size() == 24
		and teams[2].size() == 24
		and teams[0]["protectCores"] == false
		and teams[2]["protectCores"] == true
	)

	# The derelict branch applies on creation for team 0:
	# protectCores/checkPlacement are false, the other 22
	# fields are the no-arg-ctor defaults.
	var expected_derelict: Dictionary = expected_non_derelict.duplicate(true)
	expected_derelict["protectCores"] = false
	expected_derelict["checkPlacement"] = false
	var derelict_match: bool = result0["rule"].size() == 24
	for field in expected_derelict.keys():
		derelict_match = derelict_match and result0["rule"].has(field) and result0["rule"][field] == expected_derelict[field]
	proof["get_applies_derelict_branch"] = derelict_match

	# No derelict branch for other teams: team 2 keeps
	# protectCores/checkPlacement = true from the no-arg
	# ctor defaults.
	proof["get_no_derelict_branch_for_other_teams"] = (
		result2["rule"]["protectCores"] == true
		and result2["rule"]["checkPlacement"] == true
	)

	# A second get for the same team returns the stored
	# rule, never a fresh one: the frame does not grow,
	# and the returned rule is the SAME object stored in
	# the frame -- mutating it through the result mutates
	# the frame entry (Java reference semantics).
	var size_before_second: int = teams.size()
	var result0b: Dictionary = rules_state.source_team_rules_get_state(teams, 0, true)
	var same_rule: bool = (
		result0b["rule"]["protectCores"] == false
		and result0b["rule"]["rtsMinSquad"] == 4
		and teams.size() == size_before_second
	)
	result0b["rule"]["cheat"] = true
	proof["get_second_call_returns_same_rule"] = same_rule and teams[0]["cheat"] == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07TeamRulesGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
