extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isIDBanned(String) (N2616):
	# Administration.java:385-387:
	# public boolean isIDBanned(String uuid){
	# return getCreateInfo(uuid).banned;
	# Frame (C8-26 SLOT-A6): VALUE-FRAME -- getCreateInfo(uuid) has an allocation side-effect (it creates a PlayerInfo when absent); the frame supplies only the banned field VALUE, the allocation is not modeled.
	var result: Dictionary = state.source_administration_is_id_banned_state(true)
	proof["id_banned_true_case"] = result.get("is_id_banned", false) == true
	var absent: Dictionary = state.source_administration_is_id_banned_state(false)
	proof["id_banned_false_case"] = absent.get("is_id_banned", true) == false
	proof["id_banned_returns_one_key_envelope"] = result.size() == 1 and result.has("is_id_banned")
	proof["id_banned_result_has_is_id_banned_key"] = result.has("is_id_banned")
	var again: Dictionary = state.source_administration_is_id_banned_state(true)
	proof["id_banned_deterministic"] = again == result
	var third: Dictionary = state.source_administration_is_id_banned_state(true)
	proof["id_banned_stateless_across_calls"] = third == result
	proof["id_banned_output_is_bool"] = typeof(result.get("is_id_banned")) == TYPE_BOOL
	proof["id_banned_envelope_keys_exact"] = result.keys() == ["is_id_banned"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsIDBannedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
