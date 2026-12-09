extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.getSubnetBans() (N2616):
	# Administration.java:121-123:
	# public Seq<String> getSubnetBans(){
	# return subnetBans;
	# Frame (C8-26 SLOT-A6): passthrough alias (the getBy precedent) -- the frame supplies the subnetBans Seq as an Array; the GD function returns it unchanged in the envelope.
	var bans: Array = ["192.168.", "10.0."]
	var result: Dictionary = state.source_administration_get_subnet_bans_state(bans)
	proof["subnet_bans_passthrough_values"] = result.get("subnet_bans", []) == bans
	var empty: Dictionary = state.source_administration_get_subnet_bans_state([])
	proof["subnet_bans_passthrough_empty"] = empty.get("subnet_bans", [1]).is_empty()
	proof["subnet_bans_returns_one_key_envelope"] = result.size() == 1 and result.has("subnet_bans")
	proof["subnet_bans_result_has_subnet_bans_key"] = result.has("subnet_bans")
	var again: Dictionary = state.source_administration_get_subnet_bans_state(bans)
	proof["subnet_bans_deterministic"] = again == result
	var third: Dictionary = state.source_administration_get_subnet_bans_state(bans)
	proof["subnet_bans_stateless_across_calls"] = third == result
	proof["subnet_bans_output_is_array"] = typeof(result.get("subnet_bans")) == TYPE_ARRAY
	proof["subnet_bans_envelope_keys_exact"] = result.keys() == ["subnet_bans"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetSubnetBansProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
