extends Node

const state := preload("res://src/game/SourceTeamsRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var values: Array = []
	values.resize(256)
	var existing: Dictionary = {"team": "crux", "protect_cores": true}
	values[2] = existing
	var r_exist: Dictionary = state.source_team_rules_lookup_state(2, values, "crux")
	proof["tr_existing_identity"] = is_same(r_exist.get("team_rule"), existing)
	proof["tr_existing_not_created"] = r_exist.get("created") == false and r_exist.get("error") == null
	var r_new: Dictionary = state.source_team_rules_lookup_state(1, values, "sharded")
	proof["tr_lazy_create_null_slot"] = r_new.get("created") == true and r_new.get("team_rule").get("team") == "sharded"
	proof["tr_created_stored"] = is_same(values[1], r_new.get("team_rule"))
	var r_again: Dictionary = state.source_team_rules_lookup_state(1, values, "sharded")
	proof["tr_second_lookup_same"] = r_again.get("created") == false and is_same(r_again.get("team_rule"), r_new.get("team_rule"))
	var r_derelict: Dictionary = state.source_team_rules_lookup_state(0, values, "derelict")
	proof["tr_derelict_flags_false"] = r_derelict.get("team_rule").get("protect_cores") == false and r_derelict.get("team_rule").get("check_placement") == false
	proof["tr_non_derelict_flags_true"] = r_new.get("team_rule").get("protect_cores") == true and r_new.get("team_rule").get("check_placement") == true
	var r_oob: Dictionary = state.source_team_rules_lookup_state(256, values, "ghost")
	var r_neg: Dictionary = state.source_team_rules_lookup_state(-1, values, "ghost")
	proof["tr_out_of_range_error"] = r_oob.get("team_rule") == null and str(r_oob.get("error")).begins_with("ArrayIndexOutOfBoundsException") and str(r_neg.get("error")).begins_with("ArrayIndexOutOfBoundsException")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TeamRulesLookupProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
