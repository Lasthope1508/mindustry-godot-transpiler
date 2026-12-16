extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var unit: Dictionary = {"name": "dagger", "health": 100}
	var r: Dictionary = state.source_status_effect_on_removed_state(unit)
	var null_r: Dictionary = state.source_status_effect_on_removed_state(null)
	proof["seor_ops_empty"] = r.get("ops") == []
	proof["seor_unit_identity"] = is_same(r.get("unit"), unit)
	proof["seor_null_unit_ok"] = null_r.get("ops") == [] and null_r.get("unit") == null
	proof["seor_unit_untouched"] = unit == {"name": "dagger", "health": 100}
	proof["seor_repeat_empty"] = state.source_status_effect_on_removed_state(unit).get("ops") == []
	proof["seor_no_error_key"] = not r.has("error")
	proof["seor_result_is_dictionary"] = r is Dictionary
	proof["seor_ops_size_zero"] = r.get("ops").size() == 0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectOnRemovedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
