extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_status_effect_opposite_state("burning", ["wet", "freezing"])
	proof["so_pair_order"] = r.get("ops") == [["handle_opposite", "burning", "wet"], ["handle_opposite", "wet", "burning"], ["handle_opposite", "burning", "freezing"], ["handle_opposite", "freezing", "burning"]]
	proof["so_empty_varargs"] = state.source_status_effect_opposite_state("burning", []).get("ops") == []
	proof["so_single_pair"] = state.source_status_effect_opposite_state("burning", ["wet"]).get("ops") == [["handle_opposite", "burning", "wet"], ["handle_opposite", "wet", "burning"]]
	var r3: Dictionary = state.source_status_effect_opposite_state("a", ["b", "c", "d"])
	proof["so_three_order"] = r3.get("ops")[0] == ["handle_opposite", "a", "b"] and r3.get("ops")[5] == ["handle_opposite", "d", "a"]
	var r_null: Dictionary = state.source_status_effect_opposite_state("burning", ["wet", null, "freezing"])
	proof["so_null_element_error"] = str(r_null.get("error")).begins_with("NullPointerException") and r_null.get("ops") == [["handle_opposite", "burning", "wet"], ["handle_opposite", "wet", "burning"], ["handle_opposite", "burning", null]]
	proof["so_self_in_list"] = state.source_status_effect_opposite_state("burning", ["burning"]).get("ops") == [["handle_opposite", "burning", "burning"], ["handle_opposite", "burning", "burning"]]
	proof["so_ops_count_2n"] = r3.get("ops").size() == 6
	proof["so_error_null_success"] = r.get("error") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectOppositeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
