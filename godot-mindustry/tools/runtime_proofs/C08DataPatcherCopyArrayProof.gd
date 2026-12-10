extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataPatcher.copyArray(Object) (N2659):
	# DataPatcher.java:815-825:
	# static Object copyArray(Object object){
	# if(object instanceof int[] i) return i.clone();
	# else if(object instanceof long[] i) return i.clone();
	# else if(object instanceof short[] i) return i.clone();
	# else if(object instanceof byte[] i) return i.clone();
	# else if(object instanceof boolean[] i) return i.clone();
	# else if(object instanceof char[] i) return i.clone();
	# else if(object instanceof float[] i) return i.clone();
	# else if(object instanceof double[] i) return i.clone();
	# else return ((Object[])object).clone();
	# }
	# Frame: the array kind arrives precomputed
	# and the values as an Array; every branch
	# clones, so GD duplicates the array.

	var int_values: Array = [1, 2, 3]
	var int_copy: Dictionary = state.source_data_patcher_copy_array_state("int", int_values)
	int_copy["array"].append(99)
	proof["copy_array_int_clone_independent"] = int_copy["array"] == [1, 2, 3, 99] and int_values == [1, 2, 3]
	var object_values: Array = ["a", "b"]
	var object_copy: Dictionary = state.source_data_patcher_copy_array_state("object", object_values)
	object_copy["array"].append("c")
	proof["copy_array_object_clone_independent"] = object_copy["array"] == ["a", "b", "c"] and object_values == ["a", "b"]
	proof["copy_array_empty_unchanged"] = state.source_data_patcher_copy_array_state("short", []).get("array") == []
	proof["copy_array_preserves_values"] = state.source_data_patcher_copy_array_state("float", [1.5, 2.5]).get("array") == [1.5, 2.5]
	proof["copy_array_bool_kind"] = state.source_data_patcher_copy_array_state("boolean", [true, false]).get("array") == [true, false]
	proof["copy_array_double_kind"] = state.source_data_patcher_copy_array_state("double", [0.1, 0.2]).get("array") == [0.1, 0.2]
	var result: Dictionary = state.source_data_patcher_copy_array_state("int", [1, 2, 3])
	proof["copy_array_returns_one_key_envelope"] = result.size() == 1 and result.has("array")
	var again: Dictionary = state.source_data_patcher_copy_array_state("int", [1, 2, 3])
	proof["copy_array_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherCopyArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
