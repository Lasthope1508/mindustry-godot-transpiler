extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.getBannedIPs() (N2616):
	# Administration.java:320-322:
	# public Seq<String> getBannedIPs(){
	# return bannedIPs;
	# Frame (C8-26 SLOT-A6): passthrough alias (the getBy precedent) -- the frame supplies the bannedIPs Seq as an Array; the GD function returns it unchanged in the envelope.
	var ips: Array = ["1.2.3.4", "5.6.7.8"]
	var result: Dictionary = state.source_administration_get_banned_ips_state(ips)
	proof["banned_ips_passthrough_values"] = result.get("banned_ips", []) == ips
	var empty: Dictionary = state.source_administration_get_banned_ips_state([])
	proof["banned_ips_passthrough_empty"] = empty.get("banned_ips", [1]).is_empty()
	proof["banned_ips_returns_one_key_envelope"] = result.size() == 1 and result.has("banned_ips")
	proof["banned_ips_result_has_banned_ips_key"] = result.has("banned_ips")
	var again: Dictionary = state.source_administration_get_banned_ips_state(ips)
	proof["banned_ips_deterministic"] = again == result
	var third: Dictionary = state.source_administration_get_banned_ips_state(ips)
	proof["banned_ips_stateless_across_calls"] = third == result
	proof["banned_ips_output_is_array"] = typeof(result.get("banned_ips")) == TYPE_ARRAY
	proof["banned_ips_envelope_keys_exact"] = result.keys() == ["banned_ips"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetBannedIPsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
