extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.findByIP(String) (N2660):
	# Administration.java:446-452:
	# public PlayerInfo findByIP(String ip){
	# for(PlayerInfo info : playerInfo.values()){
	# if(info.ips.contains(ip, false)){
	# return info;
	# }
	# }
	# return null;
	# }
	# Frame (C8-30 SLOT-B9): each player_infos entry carries
	# its ips Array; GD returns the first match, or null in
	# the envelope when absent.
	var infos: Array = [
		{"id": "p1", "ips": ["1.2.3.4", "10.0.0.1"]},
		{"id": "p2", "ips": ["5.6.7.8"]},
		{"id": "p3", "ips": ["1.2.3.4"]},
	]
	var result: Dictionary = state.source_administration_find_by_ip_state(infos, "1.2.3.4")
	proof["find_by_ip_returns_first_match"] = result.get("player_info") == infos[0]
	var absent: Dictionary = state.source_administration_find_by_ip_state(infos, "0.0.0.0")
	proof["find_by_ip_returns_null_when_absent"] = absent.has("player_info") and absent.get("player_info") == null
	proof["find_by_ip_returns_one_key_envelope"] = result.size() == 1 and result.has("player_info")
	proof["find_by_ip_result_has_player_info_key"] = result.has("player_info")
	var again: Dictionary = state.source_administration_find_by_ip_state(infos, "1.2.3.4")
	proof["find_by_ip_deterministic"] = again == result
	var third: Dictionary = state.source_administration_find_by_ip_state(infos, "1.2.3.4")
	proof["find_by_ip_stateless_across_calls"] = third == result
	proof["find_by_ip_envelope_keys_exact"] = result.keys() == ["player_info"]
	var empty: Dictionary = state.source_administration_find_by_ip_state([], "1.2.3.4")
	proof["find_by_ip_empty_input_null"] = empty.has("player_info") and empty.get("player_info") == null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationFindByIPProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
