extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.isSubnetBanned(String) (N2616):
	# Administration.java:135-137:
	# public boolean isSubnetBanned(String ip){
	# return subnetBans.contains(ip::startsWith);
	# Frame (C8-26 SLOT-A6): the subnetBans.contains(ip::startsWith) predicate is precomputed by the frame as any_subnet_prefix_matches; no Seq or method reference is modeled in GD.
	var result: Dictionary = state.source_administration_is_subnet_banned_state(true)
	proof["subnet_banned_true_when_prefix_matches"] = result.get("is_subnet_banned", false) == true
	var absent: Dictionary = state.source_administration_is_subnet_banned_state(false)
	proof["subnet_banned_false_when_no_match"] = absent.get("is_subnet_banned", true) == false
	proof["subnet_banned_returns_one_key_envelope"] = result.size() == 1 and result.has("is_subnet_banned")
	proof["subnet_banned_result_has_is_subnet_banned_key"] = result.has("is_subnet_banned")
	var again: Dictionary = state.source_administration_is_subnet_banned_state(true)
	proof["subnet_banned_deterministic"] = again == result
	var third: Dictionary = state.source_administration_is_subnet_banned_state(true)
	proof["subnet_banned_stateless_across_calls"] = third == result
	proof["subnet_banned_output_is_bool"] = typeof(result.get("is_subnet_banned")) == TYPE_BOOL
	proof["subnet_banned_envelope_keys_exact"] = result.keys() == ["is_subnet_banned"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationIsSubnetBannedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
