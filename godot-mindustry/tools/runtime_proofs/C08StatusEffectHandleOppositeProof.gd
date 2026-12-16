extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var opposites: Array = []
	var transitions: Dictionary = {}
	var r: Dictionary = state.source_status_effect_handle_opposite_state("burning", "wet", opposites, transitions, 8.0, 10.0)
	proof["sh_opposites_added"] = r.get("opposites") == ["wet"] and r.get("ops") == [["opposites_add", "wet"], ["trans", "wet"]]
	var r_dup: Dictionary = state.source_status_effect_handle_opposite_state("burning", "wet", r.get("opposites"), r.get("transitions"), 8.0, 10.0)
	proof["sh_no_dup_add"] = r_dup.get("opposites") == ["wet"]
	proof["sh_handler_stored"] = r.get("transitions").has("wet") and r.get("transitions").get("wet").get("kind") == "opposite_transition" and r.get("transitions").get("wet").get("other") == "wet"
	proof["sh_handler_overwrite"] = r_dup.get("transitions").size() == 1
	proof["sh_transition_no_reset"] = r.get("transition_time") == 3.0 and r.get("transition_effect") == "burning" and r.get("transition_reset") == false
	var r_bound: Dictionary = state.source_status_effect_handle_opposite_state("burning", "wet", [], {}, 5.0, 10.0)
	proof["sh_boundary_reset"] = r_bound.get("transition_time") == 10.0 and r_bound.get("transition_effect") == "wet" and r_bound.get("transition_reset") == true
	var r_below: Dictionary = state.source_status_effect_handle_opposite_state("burning", "wet", [], {}, 4.0, 10.0)
	proof["sh_below_reset"] = r_below.get("transition_time") == 10.0 and r_below.get("transition_effect") == "wet"
	var r_zero: Dictionary = state.source_status_effect_handle_opposite_state("burning", "wet", [], {}, 0.0, 0.0)
	proof["sh_zero_time_reset"] = r_zero.get("transition_time") == 0.0 and r_zero.get("transition_effect") == "wet" and r_zero.get("transition_reset") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectHandleOppositeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
