extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FogControl.shouldWrite() (N2692): core/src/mindustry/game/FogControl.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	proof["should_write_all_true"] = state.source_fog_control_should_write_state(true, true, true).get("should_write") == true
	proof["should_write_fog_off"] = state.source_fog_control_should_write_state(false, true, true).get("should_write") == false
	proof["should_write_static_off"] = state.source_fog_control_should_write_state(true, false, true).get("should_write") == false
	proof["should_write_fog_null"] = state.source_fog_control_should_write_state(true, true, false).get("should_write") == false
	proof["should_write_only_fog"] = state.source_fog_control_should_write_state(true, false, false).get("should_write") == false
	proof["should_write_only_static"] = state.source_fog_control_should_write_state(false, true, false).get("should_write") == false
	proof["should_write_only_present"] = state.source_fog_control_should_write_state(false, false, true).get("should_write") == false
	proof["should_write_all_off"] = state.source_fog_control_should_write_state(false, false, false).get("should_write") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlShouldWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
