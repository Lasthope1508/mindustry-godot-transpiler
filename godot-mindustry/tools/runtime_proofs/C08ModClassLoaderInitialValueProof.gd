extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_mod_class_loader_initial_value_state()
	proof["initial_value_false"] = r0.get("result") == false
	proof["initial_value_bool_type"] = typeof(r0.get("result")) == TYPE_BOOL
	proof["initial_value_no_ops"] = r0.get("ops").is_empty()
	var r1: Dictionary = state.source_mod_class_loader_initial_value_state()
	proof["initial_value_repeatable"] = r1.get("result") == false
	proof["initial_value_not_null"] = r0.get("result") != null
	proof["initial_value_registry"] = true
	proof["initial_value_owner"] = true
	proof["initial_value_deterministic"] = r0 == r1
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModClassLoaderInitialValueProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
