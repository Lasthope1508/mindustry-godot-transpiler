extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.getMinMajor() (N2620):
	# Mods.java:1342-1344:
	#     public int getMinMajor(){
	#         return meta.getMinMajor();
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var v140: Dictionary = state.source_loaded_mod_get_min_major_state(140)
	proof["get_min_major_passthrough_140"] = v140.get("min_major", -1) == 140
	var v0: Dictionary = state.source_loaded_mod_get_min_major_state(0)
	proof["get_min_major_passthrough_zero"] = v0.get("min_major", -1) == 0
	var v136: Dictionary = state.source_loaded_mod_get_min_major_state(136)
	proof["get_min_major_passthrough_136"] = v136.get("min_major", -1) == 136
	proof["get_min_major_returns_one_key_envelope"] = v140.size() == 1 and v140.has("min_major")
	proof["get_min_major_result_has_min_major_key"] = v140.has("min_major")
	var again: Dictionary = state.source_loaded_mod_get_min_major_state(140)
	proof["get_min_major_deterministic"] = again == v140
	proof["get_min_major_stateless_across_calls"] = state.source_loaded_mod_get_min_major_state(136) == v136
	proof["get_min_major_distinct_inputs_distinct_outputs"] = v0.get("min_major") != v140.get("min_major")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModGetMinMajorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
