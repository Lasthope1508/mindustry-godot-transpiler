extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.isJava() (N2620):
	# Mods.java:1293-1295:
	#     public boolean isJava(){
	#         return meta.java || main != null || meta.main != null;
	# Frame (C8-26 SLOT-A10): see the register script DEFERRED for the full frame.
	var java_meta: Dictionary = state.source_loaded_mod_is_java_state(true, false, false)
	proof["is_java_true_via_meta"] = java_meta.get("is_java", false) == true
	var java_main: Dictionary = state.source_loaded_mod_is_java_state(false, true, false)
	proof["is_java_true_via_main"] = java_main.get("is_java", false) == true
	var java_meta_main: Dictionary = state.source_loaded_mod_is_java_state(false, false, true)
	proof["is_java_true_via_meta_main"] = java_meta_main.get("is_java", true) == true
	var not_java: Dictionary = state.source_loaded_mod_is_java_state(false, false, false)
	proof["is_java_false_all_absent"] = not_java.get("is_java", true) == false
	proof["is_java_returns_one_key_envelope"] = java_meta.size() == 1 and java_meta.has("is_java")
	proof["is_java_result_has_is_java_key"] = java_meta.has("is_java")
	var again: Dictionary = state.source_loaded_mod_is_java_state(true, false, false)
	proof["is_java_deterministic"] = again == java_meta
	proof["is_java_distinct_inputs_distinct_outputs"] = not_java.get("is_java") != java_meta.get("is_java")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModIsJavaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
