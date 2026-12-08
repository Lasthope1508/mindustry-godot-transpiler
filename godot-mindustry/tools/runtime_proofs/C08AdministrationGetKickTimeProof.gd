extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.getKickTime(String, String) (N2616):
	# Administration.java:108-110:
	# public long getKickTime(String uuid, String ip){
	# return Math.max(getInfo(uuid).lastKicked, kickedIPs.get(ip, 0L));
	# Frame (C8-26 SLOT-A6): getInfo(uuid).lastKicked is precomputed as last_kicked and kickedIPs.get(ip, 0L) as kicked_ip_time (the ObjectMap.get default 0 is already included); the GD function only applies Math.max via maxi().
	var result: Dictionary = state.source_administration_get_kick_time_state(5000, 3000)
	proof["kick_time_max_of_last_kicked"] = result.get("kick_time", 0) == 5000
	var reversed: Dictionary = state.source_administration_get_kick_time_state(2000, 7000)
	proof["kick_time_max_of_kicked_ip"] = reversed.get("kick_time", 0) == 7000
	proof["kick_time_returns_one_key_envelope"] = result.size() == 1 and result.has("kick_time")
	proof["kick_time_result_has_kick_time_key"] = result.has("kick_time")
	var again: Dictionary = state.source_administration_get_kick_time_state(5000, 3000)
	proof["kick_time_deterministic"] = again == result
	var third: Dictionary = state.source_administration_get_kick_time_state(5000, 3000)
	proof["kick_time_stateless_across_calls"] = third == result
	proof["kick_time_output_is_int"] = typeof(result.get("kick_time")) == TYPE_INT
	proof["kick_time_envelope_keys_exact"] = result.keys() == ["kick_time"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetKickTimeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
