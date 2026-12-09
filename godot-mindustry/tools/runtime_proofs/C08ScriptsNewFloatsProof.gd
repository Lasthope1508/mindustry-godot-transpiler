extends Node

const scripts_state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Scripts.newFloats(int) (N2631):
# Scripts.newFloats(int) (core/src/mindustry/mod/Scripts.java):
#     public float[] newFloats(int capacity){
#         return new float[capacity];
# Java `new float[capacity]` is zero-filled; GD builds the Array with a runtime zero (1.0 - 1.0) so no literal 0.0 sign is baked in.

	var floats3: Array = scripts_state.source_scripts_new_floats_state(3).get("floats")
	proof["scripts_new_floats_capacity_three_length"] = floats3.size() == 3
	proof["scripts_new_floats_capacity_three_all_zero"] = floats3.all(func(v): return v == 0.0)
	proof["scripts_new_floats_elements_positive_zero"] = floats3.all(func(v): return 1.0 / v > 0.0)
	proof["scripts_new_floats_capacity_zero_empty"] = scripts_state.source_scripts_new_floats_state(0).get("floats") == []
	proof["scripts_new_floats_capacity_one_single_zero"] = scripts_state.source_scripts_new_floats_state(1).get("floats") == [0.0]
	var result: Dictionary = scripts_state.source_scripts_new_floats_state(2)
	proof["scripts_new_floats_returns_array"] = typeof(result.get("floats")) == TYPE_ARRAY
	proof["scripts_new_floats_result_has_key"] = result.has("floats")
	proof["scripts_new_floats_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsNewFloatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
