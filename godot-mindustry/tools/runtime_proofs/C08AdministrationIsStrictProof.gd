extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isStrict() (N2616):
	# Administration.java:198-200:
	# public boolean isStrict(){
	# return Config.strict.bool();
	# Frame (C8-26 SLOT-A6): Config.bool() is a settings read; the frame supplies the already-resolved bool directly -- this slice does NOT wait for the A7 Config port.
	var result: Dictionary = state.source_administration_is_strict_state(true)
	proof["strict_true_case"] = result.get("is_strict", false) == true
	var absent: Dictionary = state.source_administration_is_strict_state(false)
	proof["strict_false_case"] = absent.get("is_strict", true) == false
	proof["strict_returns_one_key_envelope"] = result.size() == 1 and result.has("is_strict")
	proof["strict_result_has_is_strict_key"] = result.has("is_strict")
	var again: Dictionary = state.source_administration_is_strict_state(true)
	proof["strict_deterministic"] = again == result
	var third: Dictionary = state.source_administration_is_strict_state(true)
	proof["strict_stateless_across_calls"] = third == result
	proof["strict_output_is_bool"] = typeof(result.get("is_strict")) == TYPE_BOOL
	proof["strict_envelope_keys_exact"] = result.keys() == ["is_strict"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsStrictProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
